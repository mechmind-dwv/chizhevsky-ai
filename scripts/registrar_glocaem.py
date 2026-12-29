"""Registra PG de GloCAEM (Évora) desde ficheros BADC-CSV descargados.

La descarga desde CEDA exige cuenta registrada gratuita:
https://data.ceda.ac.uk/badc/glocaem/data/evora/1minute/
Uso: python scripts/registrar_glocaem.py fichero1.csv [fichero2.csv ...]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chizhevsky_ai.data_registry import Registry, parse_glocaem_pg

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        raise SystemExit(2)
    registry = Registry("data/registro.sqlite")
    total = 0
    for name in sys.argv[1:]:
        obs = parse_glocaem_pg(Path(name).read_text(errors="replace"))
        added = registry.add(obs)
        total += added
        print(f"{name}: {len(obs)} observaciones, {added} nuevas")
    print(f"Total nuevas: {total}")
