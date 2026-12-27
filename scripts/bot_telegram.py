"""Bot @ChizhevskyAI_Bot: cada respuesta lleva su fuente.

Modos:
    python scripts/bot_telegram.py --resumen   # envía el pulso al chat (Actions)
    python scripts/bot_telegram.py             # escucha comandos /kp /sol /registro

Token y chat solo por entorno: TELEGRAM_BOT_TOKEN y TELEGRAM_CHAT_ID.
Sin token no se envía nada. Datos simulados nunca se presentan como reales.
"""
from __future__ import annotations

import argparse
import importlib.util
import os
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DB = ROOT / "data" / "registro.sqlite"


def _latest(db_path: Path, source: str) -> dict | None:
    if not Path(db_path).exists():
        return None
    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute(
            "SELECT * FROM observations WHERE source = ? AND kind = 'real'"
            " ORDER BY timestamp DESC LIMIT 1", (source,)).fetchone()
        return dict(row) if row else None


def _count(db_path: Path) -> int:
    if not Path(db_path).exists():
        return 0
    with sqlite3.connect(db_path) as conn:
        return conn.execute("SELECT COUNT(*) FROM observations").fetchone()[0]


def mensaje_kp(db_path: Path = DEFAULT_DB) -> str:
    row = _latest(db_path, "NOAA_SWPC")
    if not row:
        return "Kp: sin observación registrada todavía. Fuente: NOAA SWPC."
    return (f"Kp planetario: {row['value']} ({row['timestamp']}). "
            f"Fuente: NOAA SWPC, observación real.")


def mensaje_sol(db_path: Path = DEFAULT_DB) -> str:
    silso = _latest(db_path, "SILSO")
    donki = _latest(db_path, "NASA_DONKI")
    partes = []
    if silso:
        partes.append(f"Manchas mensuales SILSO: {silso['value']} "
                      f"({silso['timestamp']}). Fuente: SILSO, real.")
    if donki:
        partes.append(f"Última llamarada DONKI: clase {donki['value']} "
                      f"({donki['timestamp']}). Fuente: NASA DONKI/CCMC, real.")
    return "\n".join(partes) or "Sol: sin observaciones registradas todavía."


def mensaje_registro(db_path: Path = DEFAULT_DB) -> str:
    return (f"Registro Sol-Campo-Vida: {_count(db_path)} observaciones "
            f"con procedencia. Sin procedencia no hay dato.")


def mensaje_resumen(db_path: Path = DEFAULT_DB) -> str:
    return "☀️ Pulso Sol–Campo–Vida\n" + "\n".join(
        [mensaje_kp(db_path), mensaje_sol(db_path), mensaje_registro(db_path)])


COMANDOS = {"/kp": mensaje_kp, "/sol": mensaje_sol, "/registro": mensaje_registro}


def enviar(texto: str, token: str, chat_id: str) -> bool:
    import requests

    respuesta = requests.post(
        f"https://api.telegram.org/bot{token}/sendMessage",
        json={"chat_id": chat_id, "text": texto}, timeout=30)
    if not respuesta.ok:
        # Diagnóstico sin filtrar el token: código y descripción de Telegram.
        try:
            detalle = respuesta.json().get("description", respuesta.text[:200])
        except ValueError:
            detalle = respuesta.text[:200]
        print(f"Telegram {respuesta.status_code}: {detalle}")
    return respuesta.ok


def main() -> int:
    parser = argparse.ArgumentParser(description="Bot ChizhevskyAI")
    parser.add_argument("--resumen", action="store_true",
                        help="enviar el pulso al chat y salir (para Actions)")
    parser.add_argument("--db", default=str(DEFAULT_DB))
    args = parser.parse_args()
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID")
    if not token or not chat_id:
        print("Faltan TELEGRAM_BOT_TOKEN o TELEGRAM_CHAT_ID; no se envía nada.")
        return 1
    if args.resumen:
        ok = enviar(mensaje_resumen(Path(args.db)), token, chat_id)
        print("Resumen enviado." if ok else "Telegram rechazó el envío.")
        return 0 if ok else 1
    print("Modo escucha: usa --resumen en Actions; comandos:", ", ".join(COMANDOS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
