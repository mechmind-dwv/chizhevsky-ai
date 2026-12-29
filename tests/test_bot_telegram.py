import importlib.util
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "bot_telegram", ROOT / "scripts" / "bot_telegram.py")
bot = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = bot
spec.loader.exec_module(bot)


class BotTests(unittest.TestCase):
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
                    ("NOAA_SWPC", "kp", "2026-12-27T22:00:00Z", 9.9, "Kp",
                     "simulado", "2026-12-27T22:00:00Z", "1"),
                ])

    def tearDown(self):
        self.tmp.cleanup()

    def test_kp_lleva_fuente_y_no_usa_simulado(self):
        mensaje = bot.mensaje_kp(self.db)
        self.assertIn("2.0", mensaje)
        self.assertIn("NOAA SWPC", mensaje)
        self.assertNotIn("9.9", mensaje)

    def test_resumen(self):
        self.assertIn("Pulso Sol", bot.mensaje_resumen(self.db))

    def test_comandos(self):
        self.assertIn("NOAA SWPC", bot.responder_comando("/kp", self.db))
        self.assertIn("Pulso Sol",
                      bot.responder_comando("/pulso@ChizhevskyAI_Bot", self.db))
        self.assertIn("/kp", bot.responder_comando("/ayuda", self.db))
        self.assertIsNone(bot.responder_comando("hola", self.db))
        self.assertIsNone(bot.responder_comando("/inventado", self.db))

    def test_solo_chat_autorizado(self):
        enviados = []
        updates = [
            {"update_id": 10, "message": {"chat": {"id": 111}, "text": "/kp"}},
            {"update_id": 11, "message": {"chat": {"id": 999}, "text": "/kp"}},
            {"update_id": 12, "message": {"chat": {"id": 111}, "text": "hola"}},
        ]
        offset = bot.procesar_updates(
            updates, "token", "111", self.db,
            enviar_fn=lambda texto, token, chat: enviados.append((texto, chat)))
        self.assertEqual(offset, 13)
        self.assertEqual(len(enviados), 1)
        self.assertIn("NOAA SWPC", enviados[0][0])


if __name__ == "__main__":
    unittest.main()
