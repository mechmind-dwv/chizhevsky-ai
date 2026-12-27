"""Panel del registro Sol-Campo-Vida.

Lee data/registro.sqlite y muestra las observaciones separadas por tipo:
observación real, previsión, simulación e hipótesis nunca se mezclan.
Solo necesita Flask; no carga el paquete entero.

Uso:
    python scripts/registrar_fuentes.py
    python scripts/panel_registro.py          # http://127.0.0.1:27781
"""
from __future__ import annotations

import os
import sqlite3
from pathlib import Path

from flask import Flask, jsonify, request

KINDS = ("real", "prevision", "simulado", "hipotesis")
LABELS = {
    "real": "Observación real",
    "prevision": "Previsión",
    "simulado": "Simulación",
    "hipotesis": "Hipótesis",
}
DEFAULT_DB = Path(__file__).resolve().parents[1] / "data" / "registro.sqlite"


def _rows(db_path: Path, kind: str | None = None, source: str | None = None,
          limit: int = 200) -> list[dict]:
    if not Path(db_path).exists():
        return []
    query = "SELECT * FROM observations WHERE 1=1"
    params: list = []
    if kind:
        query += " AND kind = ?"
        params.append(kind)
    if source:
        query += " AND source = ?"
        params.append(source)
    query += " ORDER BY timestamp DESC LIMIT ?"
    params.append(limit)
    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(row) for row in conn.execute(query, params)]


def summary(db_path: Path) -> dict:
    rows = _rows(db_path, limit=100000)
    by_kind = {kind: 0 for kind in KINDS}
    by_source: dict[str, int] = {}
    latest: dict[str, dict] = {}
    for row in rows:
        by_kind[row["kind"]] = by_kind.get(row["kind"], 0) + 1
        by_source[row["source"]] = by_source.get(row["source"], 0) + 1
        key = f"{row['source']}/{row['variable']}"
        if key not in latest:
            latest[key] = row
    return {
        "total": len(rows),
        "por_tipo": by_kind,
        "por_fuente": by_source,
        "ultimas": latest,
        "regla": "sin procedencia no hay dato; simulado nunca se mezcla con real",
    }


def create_app(db_path: Path | str = DEFAULT_DB) -> Flask:
    db_path = Path(db_path)
    app = Flask(__name__)

    @app.get("/api/resumen")
    def api_resumen():
        return jsonify(summary(db_path))

    @app.get("/api/observaciones")
    def api_observaciones():
        kind = request.args.get("tipo")
        if kind and kind not in KINDS:
            return jsonify(error=f"tipo no válido; usa uno de {KINDS}"), 400
        return jsonify(_rows(db_path, kind=kind,
                             source=request.args.get("fuente"),
                             limit=min(int(request.args.get("limite", 200)), 1000)))

    @app.get("/")
    def index():
        data = summary(db_path)
        sections = []
        for kind in KINDS:
            rows = _rows(db_path, kind=kind, limit=15)
            items = "".join(
                f"<li><code>{r['timestamp']}</code> {r['source']} · "
                f"{r['variable']} = <strong>{r['value']}</strong> {r['unit']}</li>"
                for r in rows
            ) or "<li><em>sin datos de este tipo</em></li>"
            sections.append(
                f"<section class='{kind}'><h2>{LABELS[kind]} "
                f"({data['por_tipo'].get(kind, 0)})</h2><ul>{items}</ul></section>"
            )
        return f"""<!doctype html><html lang="es"><head><meta charset="utf-8">
<title>Panel Sol-Campo-Vida</title><style>
body{{font-family:system-ui,sans-serif;max-width:60rem;margin:2rem auto;padding:0 1rem}}
section{{border-left:.4rem solid #888;padding:.5rem 1rem;margin:1rem 0}}
.real{{border-color:#1a7f37}}.prevision{{border-color:#0969da}}
.simulado{{border-color:#bf8700}}.hipotesis{{border-color:#8250df}}
</style></head><body><h1>Panel Sol–Campo–Vida</h1>
<p>{data['total']} observaciones · {data['regla']}.</p>
{''.join(sections)}</body></html>"""

    return app


def export_html(db_path: Path | str, out_path: Path | str) -> Path:
    """Panel estático para artefacto de Actions o GitHub Pages."""
    client = create_app(db_path).test_client()
    html = client.get("/").get_data(as_text=True)
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return out


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Panel del registro")
    parser.add_argument("--db", default=os.environ.get(
        "CHIZHEVSKY_REGISTRO_DB", str(DEFAULT_DB)))
    parser.add_argument("--export-html", metavar="RUTA",
                        help="escribir panel estático y salir")
    args = parser.parse_args()
    if args.export_html:
        print(export_html(args.db, args.export_html))
        return
    host = os.environ.get("CHIZHEVSKY_PANEL_HOST", "127.0.0.1")
    port = int(os.environ.get("CHIZHEVSKY_PANEL_PORT", "27781"))
    create_app(args.db).run(
        host=host, port=port)


if __name__ == "__main__":
    main()
