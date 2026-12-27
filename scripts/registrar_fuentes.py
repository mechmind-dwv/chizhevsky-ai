#!/usr/bin/env python3
"""Descarga fuentes reales y las registra con procedencia.

Uso: python scripts/registrar_fuentes.py [--db data/registro.sqlite]
NASA DONKI solo se consulta si NASA_API_KEY está en el entorno.
"""
import argparse
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from chizhevsky_ai.data_registry import (  # noqa: E402
    Registry, manifest, parse_nasa_donki_flares, parse_noaa_kp, parse_silso_monthly,
)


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
            params = {"api_key": os.environ["NASA_API_KEY"]}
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
