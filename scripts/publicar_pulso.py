#!/usr/bin/env python3
"""Escribe el pulso del día en pulso.json para la web, con poda automática.

El mismo texto que el bot manda a Telegram (mensaje_resumen) se guarda en
pulso.json junto a la web. El registro conserva los últimos DIAS días y
borra solo lo más viejo; un pulso por día (el último gana).
Uso: python scripts/publicar_pulso.py [--db data/registro.sqlite] [--salida pulso.json]
"""
import argparse
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

import importlib.util
import sys

_spec = importlib.util.spec_from_file_location(
    "bot_telegram", Path(__file__).resolve().parent / "bot_telegram.py")
_bot = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = _bot
_spec.loader.exec_module(_bot)

DIAS = 30


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--db", default="data/registro.sqlite")
    parser.add_argument("--salida", default="pulso.json")
    args = parser.parse_args()

    hoy = datetime.now(timezone.utc).date()
    entrada = {"fecha": hoy.isoformat(),
               "texto": _bot.mensaje_resumen(Path(args.db))}

    salida = Path(args.salida)
    registro = []
    if salida.exists():
        try:
            registro = json.loads(salida.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            registro = []
    corte = (hoy - timedelta(days=DIAS)).isoformat()
    registro = [e for e in registro
                if isinstance(e, dict) and corte < e.get("fecha", "") != hoy.isoformat()]
    registro.append(entrada)
    registro.sort(key=lambda e: e["fecha"])
    salida.write_text(json.dumps(registro, ensure_ascii=False, indent=1) + "\n",
                      encoding="utf-8")
    print(f"pulso.json: {len(registro)} días guardados (poda a {DIAS} días)")


if __name__ == "__main__":
    main()
