import importlib.util
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "panel_registro", ROOT / "scripts" / "panel_registro.py")
panel = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = panel
spec.loader.exec_module(panel)


class PanelTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = Path(self.tmp.name) / "registro.sqlite"
        with sqlite3.connect(self.db) as conn:
            conn.execute(
                "CREATE TABLE observations (source TEXT, variable TEXT,"
                " timestamp TEXT, value REAL, unit TEXT, kind TEXT,"
                " retrieved_at TEXT, parser_version TEXT)")
            conn.executemany(
                "INSERT INTO observations VALUES (?,?,?,?,?,?,?,?)",
                [
                    ("NOAA_SWPC", "kp", "2026-12-27T21:00:00Z", 2.0, "Kp",
                     "real", "2026-12-27T22:00:00Z", "1"),
                    ("SIM", "kp", "2026-12-27T21:00:00Z", 5.4, "Kp",
                     "simulado", "2026-12-27T22:00:00Z", "1"),
                ])
        self.client = panel.create_app(self.db).test_client()

    def tearDown(self):
        self.tmp.cleanup()

    def test_resumen_separa_tipos(self):
        data = self.client.get("/api/resumen").get_json()
        self.assertEqual(data["total"], 2)
        self.assertEqual(data["por_tipo"]["real"], 1)
        self.assertEqual(data["por_tipo"]["simulado"], 1)

    def test_filtro_por_tipo_no_mezcla(self):
        rows = self.client.get("/api/observaciones?tipo=real").get_json()
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["value"], 2.0)

    def test_tipo_invalido(self):
        self.assertEqual(
            self.client.get("/api/observaciones?tipo=magia").status_code, 400)

    def test_panel_html(self):
        html = self.client.get("/").get_data(as_text=True)
        self.assertIn("Observación real", html)
        self.assertIn("Simulación", html)


if __name__ == "__main__":
    unittest.main()
