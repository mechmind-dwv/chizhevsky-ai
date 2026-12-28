# Resultados — Mecanismo cercano 01

Ejecutado el 28 de diciembre de 2026 con autorización de Benjamín, según
`PREREGISTRO.md` (sellado antes de mirar). Script: `contraste.py`.
Números completos: `resultados.json`.

## Veredicto

**La forma cae.** Por el criterio 1 y por el criterio 2 del apartado 5.
Cae esta forma —Kp semanal → IRA a la semana siguiente, con estos
controles—, no la intuición ni el mecanismo (circadiano/aeroionización),
que sigue sin definir y sin medir directamente.

## Números (IRA principal, log incidencia)

| Lag | Coef. por unidad Kp | IC95 | p cruda | p Bonferroni ×3 | n |
|---|---|---|---|---|---|
| 0 | +0,0182 | [−0,0210, +0,0575] | 0,363 | 1,000 | 208 |
| **1 (principal)** | **+0,0178** | **[−0,0193, +0,0549]** | **0,348** | **1,000** | **207** |
| 2 | +0,0072 | [−0,0253, +0,0398] | 0,663 | 1,000 | 206 |

Errores Newey–West (4 lags). El signo es el preregistrado (positivo,
≈ +1,8 % de incidencia por unidad de Kp), pero el intervalo cruza el cero
con holgura: indistinguible de nada.

**Permutación misma época** (Kp de otra temporada, misma estación; 23
permutaciones no identidad de 4 temporadas): coeficientes permutados entre
−0,032 y +0,060; p de permutación bilateral = **0,667**. La señal observada
es del tamaño que produce el azar estacional. Criterio 2: cae.

**Criterio 3 (fuera de muestra 2026-27):** pendiente; la temporada no está
completa y no se ha usado. Como la forma ya cayó en ajuste, el fuera de
muestra no puede rescatarla; solo podría confirmar la caída.

## Secundario: gripe (proxy oficial SiVIRA)

Lag 1: coef. +0,200 (≈ +22 % por unidad Kp), IC95 [−0,010, +0,411],
p cruda 0,064, p Bonferroni 0,192. Lags 0 y 2 parecidos. Como manda el
preregistro, el secundario **no rescata** un principal nulo. Queda como
pista para una hipótesis futura con su propio preregistro, no como
evidencia de esta.

## Datos y procedencia

- **Kp:** GFZ Potsdam, `Kp_ap_Ap_SN_F107_since_1932.txt`
  (https://kp.gfz.de/app/files/Kp_ap_Ap_SN_F107_since_1932.txt), media
  semanal ISO. Media de horas con Kp ≥ 5: 6,1 h/semana en la muestra.
- **IRA:** SiVIRA ISCIII, tablas del informe 39/2026
  (https://docsivira.isciii.es/excel/tablas_informe_SiVIRA_202639.xlsx),
  hoja `tasa_iras_pond_tempo_iras`. Sin fila nacional: reconstruida
  ponderando CCAA por población INE aprox. 2024. Validación semana
  39/2026: 478,0 reconstruida vs 478,2 oficial.
- **Gripe:** misma fuente, hoja `tasa_gripe_tempo_iras`,
  `tasa_gripe_mod_fest`.
- **Temperatura AEMET:** ausente (sin clave API accesible); limitación
  prevista en el preregistro.

## Limitaciones declaradas

1. SiVIRA empieza en **2022-23**, no 2020-21 como suponía el preregistro:
   4 temporadas, 208 semanas (202240–202639), no 6.
2. Indicador pandémico = temporada 2022-23 (primera SiVIRA; emergencia
   COVID hasta mayo de 2023). No hay temporadas prepandémicas SiVIRA.
3. La mayoría de semanas traen 18 de 19 CCAA (17 en dos semanas de 2023);
   la ponderación usa las presentes, sin rellenar huecos.
4. Permutación con solo 4 temporadas: 23 permutaciones, granularidad
   gruesa. Aun así, p = 0,667 no deja duda de dirección.
5. Sin temperatura ni aeroionización/campo eléctrico medidos: el eslabón
   biológico del mecanismo no se ha tocado, solo su primer paso (Kp).

## Lectura honesta

Crear para refutar, funcionando: la idea en esta forma no aguantó el
contraste que ella misma firmó. La siguiente afinación, si Benjamín la
quiere, no es mover el lag hasta que salga: es medir el eslabón cercano
(aeroionización/campo eléctrico, experimento 02) o preregistrar la pista
de gripe como forma propia. Ninguna de las dos está ejecutada.
