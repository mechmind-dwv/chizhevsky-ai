"""Descarga PG de GloCAEM (Évora) desde CEDA con token de acceso.

El token va solo por entorno (CEDA_TOKEN), nunca en código ni en git.
Se genera en la cuenta CEDA y se guarda como secreto CEDA_TOKEN en
GitHub Actions. Uso:
  CEDA_TOKEN=... python scripts/descargar_glocaem.py 2019-01-02 2019-01-31
Descarga a data/glocaem/evora/ y registra en data/registro.sqlite.

Antes de descargar, comprueba el token contra el endpoint oficial de
prueba de CEDA. Así el log separa tres fallos distintos: token o secreto
no aceptado, token válido pero cuenta sin acceso al dataset, y día sin
fichero en el archivo.
"""
import os
import sys
import urllib.error
import urllib.request
from datetime import date, timedelta
from pathlib import Path

# Import directo del módulo: el __init__ del paquete arrastra numpy,
# requests y demás, y el registro no los necesita.
import importlib.util
_ruta = Path(__file__).resolve().parent.parent / "chizhevsky_ai" / "data_registry.py"
_spec = importlib.util.spec_from_file_location("data_registry", _ruta)
_modulo = importlib.util.module_from_spec(_spec)
sys.modules["data_registry"] = _modulo
_spec.loader.exec_module(_modulo)
Registry, parse_glocaem_pg = _modulo.Registry, _modulo.parse_glocaem_pg

BASE = "https://dap.ceda.ac.uk/badc/glocaem/data/evora/1minute"
TOKEN_CHECK = (
    "https://dap.ceda.ac.uk/badc/ARCHIVE_INFO/ACCESS_TEST/"
    "RESTRICTED/TOKEN_CHECK"
)
TOKEN_OK = b"authenticated with CEDA using a token"


def normalizar_token(valor: str) -> str:
    """Quita comillas envolventes y cualquier blanco de un pegado móvil."""
    return "".join(valor.strip().strip("\"'").split())


def _peticion(url: str, token: str) -> urllib.request.Request:
    return urllib.request.Request(
        url, headers={"Authorization": f"Bearer {token}"})


def _es_html(contenido: bytes) -> bool:
    inicio = contenido.lstrip().lower()
    return inicio.startswith(b"<!doctype") or inicio.startswith(b"<html")


def comprobar_token(token: str) -> bool:
    """True si CEDA acepta el token; el log dice el estado sin mostrarlo."""
    try:
        with urllib.request.urlopen(
                _peticion(TOKEN_CHECK, token), timeout=60) as respuesta:
            contenido = respuesta.read(4096)
            estado = respuesta.status
            tipo = respuesta.headers.get_content_type()
    except urllib.error.HTTPError as error:
        print(f"Comprobación CEDA: HTTP {error.code}; "
              "el token o el secreto CEDA_TOKEN no fue aceptado.")
        return False
    except urllib.error.URLError as error:
        print(f"Comprobación CEDA: sin conexión ({error.reason}).")
        return False
    if TOKEN_OK in contenido:
        print(f"Comprobación CEDA: token aceptado (HTTP {estado}).")
        return True
    detalle = "HTML de login" if _es_html(contenido) else f"respuesta {tipo}"
    print(f"Comprobación CEDA: HTTP {estado}, {detalle}; "
          "el token o el secreto CEDA_TOKEN no fue aceptado.")
    return False


def descargar_dia(dia: date, token: str, destino: Path) -> Path | None:
    nombre = f"evora-pg_evora_{dia:%Y%m%d}_1minute.csv"
    url = f"{BASE}/{dia:%Y}/{dia:%m}/{nombre}"
    try:
        with urllib.request.urlopen(
                _peticion(url, token), timeout=60) as respuesta:
            contenido = respuesta.read()
            estado = respuesta.status
            tipo = respuesta.headers.get_content_type()
    except urllib.error.HTTPError as error:
        print(f"{dia}: sin descarga (HTTP {error.code})")
        return None
    except urllib.error.URLError as error:
        print(f"{dia}: sin descarga ({error.reason})")
        return None
    if _es_html(contenido):
        print(f"{dia}: CEDA devolvió login (HTTP {estado}, {tipo}); "
              "token válido pero cuenta sin acceso al dataset, "
              "o acceso aún no aplicado.")
        return None
    destino.mkdir(parents=True, exist_ok=True)
    ruta = destino / nombre
    ruta.write_bytes(contenido)
    print(f"{dia}: descargado {nombre} ({len(contenido)} bytes)")
    return ruta


if __name__ == "__main__":
    token = normalizar_token(os.environ.get("CEDA_TOKEN", ""))
    if not token:
        print("Falta CEDA_TOKEN en el entorno; sin token no se descarga nada.")
        raise SystemExit(2)
    if not comprobar_token(token):
        print("No se intenta descargar: genera un token nuevo en CEDA y "
              "sustituye entero el secreto CEDA_TOKEN, sin espacios.")
        raise SystemExit(3)
    inicio = date.fromisoformat(sys.argv[1])
    fin = date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else inicio
    destino = Path("data/glocaem/evora")
    registry = Registry("data/registro.sqlite")
    dia, total = inicio, 0
    while dia <= fin:
        ruta = descargar_dia(dia, token, destino)
        if ruta:
            obs = parse_glocaem_pg(ruta.read_text(errors="replace"))
            nuevas = registry.add(obs)
            total += nuevas
            print(f"{dia}: {len(obs)} observaciones, {nuevas} nuevas")
        dia += timedelta(days=1)
    print(f"Total nuevas en el registro: {total}")
    if total == 0:
        print("El token fue aceptado pero ningún día descargó: revisa el "
              "acceso de la cuenta al dataset GloCAEM y que el rango "
              "tenga ficheros en el archivo.")
        raise SystemExit(1)
