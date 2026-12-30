"""Descarga PG de GloCAEM (Évora) desde CEDA con token de acceso.

El token va solo por entorno (CEDA_TOKEN), nunca en código ni en git.
Se genera en la cuenta CEDA y se guarda como secreto CEDA_TOKEN en
GitHub Actions. Uso:
  CEDA_TOKEN=... python scripts/descargar_glocaem.py 2019-01-02 2019-01-31
Descarga a data/glocaem/evora/ y registra en data/registro.sqlite.
"""
import os
import sys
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


def descargar_dia(dia: date, token: str, destino: Path) -> Path | None:
    nombre = f"evora-pg_evora_{dia:%Y%m%d}_1minute.csv"
    url = f"{BASE}/{dia:%Y}/{dia:%m}/{nombre}"
    peticion = urllib.request.Request(
        url, headers={"Authorization": f"Bearer {token}"})
    try:
        with urllib.request.urlopen(peticion, timeout=60) as respuesta:
            contenido = respuesta.read()
    except Exception as error:  # día sin fichero o sin acceso
        print(f"{dia}: sin descarga ({error})")
        return None
    if contenido.lstrip().startswith(b"<!DOCTYPE"):
        print(f"{dia}: CEDA devolvió login, token no válido o sin acceso")
        return None
    destino.mkdir(parents=True, exist_ok=True)
    ruta = destino / nombre
    ruta.write_bytes(contenido)
    return ruta


if __name__ == "__main__":
    import re
    token = re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", os.environ.get("CEDA_TOKEN", "")))
    if not token:
        print("Falta CEDA_TOKEN en el entorno; sin token no se descarga nada.")
        raise SystemExit(2)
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
        print("Ningún día descargó: token caducado, secreto mal pegado "
              "o cuenta sin acceso al dataset GloCAEM en CEDA.")
        raise SystemExit(1)
