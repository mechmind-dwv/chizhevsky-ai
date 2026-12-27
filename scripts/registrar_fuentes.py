#!/usr/bin/env python3
"""Descarga fuentes reales y las registra con procedencia.

Uso: python scripts/registrar_fuentes.py [--db data/registro.sqlite]
NASA DONKI solo se consulta si NASA_API_KEY está en el entorno.
"""
import argparse
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

# Cargar el registro sin ejecutar chizhevsky_ai/__init__.py: el script solo
# necesita requests, no todo el paquete ni sus dependencias.
import importlib.util
import sys

_spec = importlib.util.spec_from_file_location(
    "data_registry",
    Path(__file__).resolve().parents[1] / "chizhevsky_ai" / "data_registry.py",
)
_registry = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = _registry
_spec.loader.exec_module(_registry)
Registry = _registry.Registry
manifest = _registry.manifest
parse_nasa_donki_flares = _registry.parse_nasa_donki_flares
parse_noaa_kp = _registry.parse_noaa_kp
parse_silso_monthly = _registry.parse_silso_monthly


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--db", default="data/registro.sqlite")
    args = parser.parse_args()
    retrieved = datetime.now(timezone.utc).isoformat()
    registry = Registry(args.db)
    total = 0
    for source in manifest()["sources"]:
        if source.get("requires_key") and not os.environ.get(source["requires_key"]):
            print(f"{source['id']}: omitida, falta {source['requires_key']}")
            continue
        url = source["url"]
        params = {}
        if source["id"] == "NASA_DONKI":
            # DONKI se mudó a CCMC en 2026: sin clave, con ventana de 30 días.
            end = datetime.now(timezone.utc).date()
            params = {
                "startDate": (end - timedelta(days=30)).isoformat(),
                "endDate": end.isoformat(),
            }
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        if source["id"] == "NOAA_SWPC":
            observations = parse_noaa_kp(response.json(), retrieved)
        elif source["id"] == "SILSO":
            observations = parse_silso_monthly(response.text, retrieved)
        else:
            observations = parse_nasa_donki_flares(response.json(), retrieved)
        added = registry.add(observations)
        total += added
        print(f"{source['id']}: {len(observations)} leídas, {added} nuevas")
    registry.close()
    print(f"Registro: {args.db} · nuevas totales: {total}")


if __name__ == "__main__":
    main()
