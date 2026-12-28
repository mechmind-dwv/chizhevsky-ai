#!/usr/bin/env python3
"""Mecanismo cercano 01 — contraste preregistrado (ver PREREGISTRO.md).

Descarga datos reales con procedencia y ejecuta exactamente el diseño
preregistrado el 2026-12-28:
  log(incidencia IRA semanal) ~ Kp medio semanal (lag 0/1/2, principal 1)
  + armónicos anual y semestral + tendencia + indicador pandémico,
  errores Newey-West, Bonferroni x3, permutación por bloques de temporada.

Fuentes:
- Kp histórico GFZ Potsdam:
  https://kp.gfz.de/app/files/Kp_ap_Ap_SN_F107_since_1932.txt
- SiVIRA ISCIII, tablas del informe semana 39/2026 (última de la temporada
  2025-26; la temporada 2026-27 es fuera de muestra y NO se usa):
  https://docsivira.isciii.es/excel/tablas_informe_SiVIRA_202639.xlsx
  La hoja de IRA viene por CCAA sin fila nacional: la tasa nacional se
  reconstruye como media ponderada por población (pesos INE aprox. 2024,
  abajo). Validación: semana 39/2026 reconstruida 478,0 vs oficial 478,2.
- Temperatura AEMET: no accesible sin clave API en esta ejecución; ausencia
  declarada como limitación, como prevé el preregistro.

Limitación declarada: SiVIRA empieza en la temporada 2022-23, no 2020-21
como suponía el preregistro. Muestra de ajuste: 2022-23 a 2025-26.
Indicador pandémico = temporada 2022-23 (primera SiVIRA; emergencia COVID
vigente hasta mayo de 2023).

Uso: python contraste.py  (escribe resultados.json junto al script)
"""
import io
import itertools
import json
import math
import zipfile
from datetime import date, datetime, timezone
from pathlib import Path
import xml.etree.ElementTree as ET

import numpy as np
import requests
from scipy import stats

KP_URL = "https://kp.gfz.de/app/files/Kp_ap_Ap_SN_F107_since_1932.txt"
SIVIRA_URL = "https://docsivira.isciii.es/excel/tablas_informe_SiVIRA_202639.xlsx"
# Población por CCAA (millones, INE ECP aprox. 2024), orden de código SiVIRA
# 1..19: Andalucía, Aragón, Asturias, Baleares, Canarias, Cantabria,
# Castilla y León, Castilla-La Mancha, Cataluña, Comunitat Valenciana,
# Extremadura, Galicia, Madrid, Murcia, Navarra, País Vasco, La Rioja,
# Ceuta, Melilla.
POBLACION_CCAA = [8.63, 1.35, 1.01, 1.23, 2.24, 0.59, 2.39, 2.09, 8.01,
                  5.32, 1.05, 2.71, 7.00, 1.57, 0.68, 2.23, 0.32, 0.083, 0.086]
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
M = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def descargar(url):
    r = requests.get(url, timeout=120)
    r.raise_for_status()
    return r.content


def kp_semanal():
    """Kp GFZ 3-horario -> media semanal ISO y horas con Kp>=5 por semana."""
    texto = descargar(KP_URL).decode("utf-8", "replace")
    semanas = {}
    for linea in texto.splitlines():
        if not linea or linea.startswith("#"):
            continue
        p = linea.split()
        if len(p) < 15:
            continue
        try:
            anio, mes, dia = int(p[0]), int(p[1]), int(p[2])
            kps = [float(x) for x in p[7:15]]
        except ValueError:
            continue
        if anio < 2022:
            continue
        iso = date(anio, mes, dia).isocalendar()
        clave = (iso[0], iso[1])
        s = semanas.setdefault(clave, [0.0, 0, 0])
        for kp in kps:
            if kp < 0:  # -1 = sin dato en GFZ
                continue
            s[0] += kp
            s[1] += 1
            if kp >= 5:
                s[2] += 3  # cada valor Kp cubre 3 horas
    return {k: (v[0] / v[1], v[2]) for k, v in semanas.items() if v[1]}


def hojas_xlsx(contenido):
    z = zipfile.ZipFile(io.BytesIO(contenido))
    ss = ["".join(t.text or "" for t in si.iter(M + "t"))
          for si in ET.fromstring(z.read("xl/sharedStrings.xml"))]
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    nombres = [s.get("name") for s in wb.iter(M + "sheet")]
    hojas = {}
    for i, nombre in enumerate(nombres, 1):
        filas = []
        for row in ET.fromstring(z.read(f"xl/worksheets/sheet{i}.xml")).iter(M + "row"):
            vals = []
            for c in row:
                v = c.find("m:v", NS)
                if v is None:
                    vals.append(None)
                elif c.get("t") == "s":
                    vals.append(ss[int(v.text)])
                else:
                    try:
                        vals.append(float(v.text))
                    except ValueError:
                        vals.append(None)  # p. ej. #NUM!
            filas.append(vals)
        hojas[nombre] = filas
    return hojas


def series_sivira():
    hojas = hojas_xlsx(descargar(SIVIRA_URL))
    # IRA nacional reconstruida: media ponderada por población de CCAA.
    por_semana = {}
    for tasa, tempo, ccaa, ano_semana in hojas["tasa_iras_pond_tempo_iras"][1:]:
        if tasa is None:
            continue
        por_semana.setdefault(str(ano_semana), []).append(
            (tasa, POBLACION_CCAA[int(ccaa) - 1], tempo))
    ira = {}
    for ano_semana, vals in por_semana.items():
        ira[ano_semana] = {
            "tasa": sum(t * p for t, p, _ in vals) / sum(p for _, p, _ in vals),
            "tempo": vals[0][2], "n_ccaa": len(vals)}
    # Gripe secundaria: proxy nacional oficial (tasa_gripe_mod_fest).
    gripe = {}
    for fila in hojas["tasa_gripe_tempo_iras"][1:]:
        gripe[str(fila[3])] = {"tasa": fila[9], "tempo": fila[2]}
    return ira, gripe


def ols_newey_west(X, y):
    n, k = X.shape
    XtX_inv = np.linalg.inv(X.T @ X)
    beta = XtX_inv @ X.T @ y
    resid = y - X @ beta
    L = int(math.floor(4 * (n / 100) ** (2 / 9)))  # regla NW habitual
    S = np.zeros((k, k))
    for t in range(n):
        S += np.outer(X[t] * resid[t], X[t] * resid[t])
    for lag in range(1, L + 1):
        w = 1 - lag / (L + 1)
        for t in range(lag, n):
            a = X[t] * resid[t]
            b = X[t - lag] * resid[t - lag]
            S += w * (np.outer(a, b) + np.outer(b, a))
    cov = XtX_inv @ S @ XtX_inv
    se = np.sqrt(np.diag(cov))
    return beta, se, L


def diseno(semanas, kp_por_semana, lag):
    """semanas: lista ordenada de dicts con ano_semana, tempo, tasa.
    kp_por_semana: dict ano_semana -> Kp medio. Devuelve X, y, usadas."""
    claves = [s["ano_semana"] for s in semanas]
    X, y, usadas = [], [], []
    for i, s in enumerate(semanas):
        j = i - lag
        if j < 0 or claves[j] not in kp_por_semana or s["tasa"] is None or s["tasa"] <= 0:
            continue
        semana_anio = int(s["ano_semana"][4:])
        ang = 2 * math.pi * semana_anio / 52.1775
        X.append([1.0, kp_por_semana[claves[j]],
                  math.sin(ang), math.cos(ang),
                  math.sin(2 * ang), math.cos(2 * ang),
                  i / 52.1775,  # tendencia en años
                  1.0 if s["tempo"] == "2022-2023" else 0.0])
        y.append(math.log(s["tasa"]))
        usadas.append(s["ano_semana"])
    return np.array(X), np.array(y), usadas


def contraste_lag(semanas, kp_por_semana, lag):
    X, y, usadas = diseno(semanas, kp_por_semana, lag)
    beta, se, L = ols_newey_west(X, y)
    t = beta[1] / se[1]
    p = 2 * stats.t.sf(abs(t), df=len(y) - X.shape[1])
    ic = (beta[1] - 1.96 * se[1], beta[1] + 1.96 * se[1])
    return {"lag": lag, "coef": float(beta[1]), "se_newey_west": float(se[1]),
            "ic95": [float(ic[0]), float(ic[1])], "t": float(t),
            "p_cruda": float(p), "p_bonferroni_x3": float(min(1.0, 3 * p)),
            "n_semanas": int(len(y)), "nw_lags": L,
            "efecto_pct_por_unidad_kp": float(100 * (math.exp(beta[1]) - 1))}


def main():
    kp = kp_semanal()
    ira, gripe = series_sivira()
    semanas = [{"ano_semana": k, **v} for k, v in sorted(ira.items())]
    kp_por_semana = {f"{a}{s:02d}": v[0] for (a, s), v in kp.items()}
    horas_kp5 = {f"{a}{s:02d}": v[1] for (a, s), v in kp.items()}

    principal = {lag: contraste_lag(semanas, kp_por_semana, lag)
                 for lag in (0, 1, 2)}

    # Permutación por bloques de temporada (misma época): el Kp de cada
    # temporada se sustituye por el de otra, alineado por posición en la
    # temporada (semana 40..39). 4 temporadas -> 24 permutaciones.
    temporadas = sorted({s["tempo"] for s in semanas})
    pos = {}
    for s in semanas:
        pos.setdefault(s["tempo"], []).append(s["ano_semana"])
    coefs_perm = []
    for perm in itertools.permutations(temporadas):
        if perm == tuple(temporadas):
            continue
        kp_perm = dict(kp_por_semana)
        for destino, origen in zip(temporadas, perm):
            for clave_dest, clave_orig in zip(pos[destino], pos[origen]):
                if clave_orig in kp_por_semana:
                    kp_perm[clave_dest] = kp_por_semana[clave_orig]
        coefs_perm.append(contraste_lag(semanas, kp_perm, 1)["coef"])
    coef_obs = principal[1]["coef"]
    p_perm = (1 + sum(abs(c) >= abs(coef_obs) for c in coefs_perm)) / (1 + len(coefs_perm))

    semanas_gripe = [{"ano_semana": k, **v} for k, v in sorted(gripe.items())]
    secundaria = {lag: contraste_lag(semanas_gripe, kp_por_semana, lag)
                  for lag in (0, 1, 2)}

    criterio1_cae = coef_obs <= 0 or principal[1]["p_bonferroni_x3"] >= 0.05
    criterio2_cae = p_perm >= 0.05
    resultado = {
        "experimento": "mecanismo-cercano-01",
        "ejecutado_utc": datetime.now(timezone.utc).isoformat(),
        "fuentes": {
            "kp": {"url": KP_URL, "descripcion": "Kp planetario 3-horario GFZ Potsdam, media semanal ISO"},
            "ira": {"url": SIVIRA_URL,
                    "descripcion": "SiVIRA ISCIII tablas informe 39/2026, hoja tasa_iras_pond_tempo_iras; nacional reconstruida ponderando CCAA por población INE aprox. 2024 (validación sem.39/2026: 478,0 vs oficial 478,2)"},
            "gripe": {"url": SIVIRA_URL,
                      "descripcion": "SiVIRA hoja tasa_gripe_tempo_iras, columna tasa_gripe_mod_fest (proxy nacional oficial)"},
            "temperatura_aemet": "ausente: sin clave API accesible; limitación declarada en preregistro",
        },
        "muestra": {
            "temporadas": temporadas,
            "n_semanas_ira": len(semanas),
            "rango": [semanas[0]["ano_semana"], semanas[-1]["ano_semana"]],
            "nota": "SiVIRA empieza 2022-23, no 2020-21 como suponía el preregistro; 2026-27 fuera de muestra, sin usar",
            "semanas_con_menos_ccaa": {s["ano_semana"]: s["n_ccaa"]
                                       for s in semanas if s["n_ccaa"] < 19},
        },
        "modelo": "log(tasa) ~ Kp medio semanal lag + sin/cos anual + sin/cos semestral + tendencia + indicador 2022-23; OLS, errores Newey-West",
        "ira_principal": {str(k): v for k, v in principal.items()},
        "permutacion_misma_epoca": {
            "n_permutaciones": len(coefs_perm),
            "coef_observado_lag1": coef_obs,
            "coefs_permutados": [float(c) for c in coefs_perm],
            "p_permutacion_bilateral": float(p_perm),
            "nota": "4 temporadas -> 23 permutaciones no identidad; granularidad gruesa declarada",
        },
        "gripe_secundaria": {str(k): v for k, v in secundaria.items()},
        "horas_kp_ge5_resumen": {
            "media_semanal": float(np.mean([horas_kp5[s["ano_semana"]]
                                            for s in semanas
                                            if s["ano_semana"] in horas_kp5])),
        },
        "veredicto": {
            "criterio1_coef_y_p": "CAE" if criterio1_cae else "aguanta",
            "criterio2_permutacion": "CAE" if criterio2_cae else "aguanta",
            "criterio3_fuera_de_muestra": "pendiente: temporada 2026-27 aún no completa",
            "forma": "CAE" if (criterio1_cae or criterio2_cae) else "aguanta en ajuste, pendiente fuera de muestra",
        },
    }
    salida = Path(__file__).with_name("resultados.json")
    salida.write_text(json.dumps(resultado, indent=2, ensure_ascii=False))
    print(json.dumps(resultado["ira_principal"], indent=2))
    print("p permutación:", p_perm)
    print(json.dumps(resultado["veredicto"], indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
