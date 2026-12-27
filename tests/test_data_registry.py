import tempfile
import unittest
from datetime import timedelta
from pathlib import Path

from chizhevsky_ai.data_registry import (
    Observation, Registry, parse_nasa_donki_flares, parse_noaa_kp, parse_silso_monthly,
)


class ParserTests(unittest.TestCase):
    def test_noaa_kp(self):
        payload = [["time_tag", "Kp"], ["2026-12-27 00:00:00", "2.33"]]
        obs = parse_noaa_kp(payload, "2026-12-27T01:00:00Z")
        self.assertEqual(len(obs), 1)
        self.assertEqual(obs[0].source, "NOAA_SWPC")
        self.assertAlmostEqual(obs[0].value, 2.33)
        self.assertEqual(obs[0].kind, "real")

    def test_silso(self):
        text = "2026;11;2026.875;120.5;10.0;20;1\n2026;12;2026.958;-1.0;0;0;0\n"
        obs = parse_silso_monthly(text)
        self.assertEqual(len(obs), 1)
        self.assertEqual(obs[0].timestamp, "2026-11-01T00:00:00Z")

    def test_donki(self):
        obs = parse_nasa_donki_flares([{"peakTime": "2026-12-27T10:00Z", "classType": "M1.0"}])
        self.assertEqual(len(obs), 1)
        self.assertEqual(obs[0].variable, "solar_flare_event")

    def test_tipo_invalido(self):
        with self.assertRaises(ValueError):
            Observation("X", "y", "2026-01-01T00:00:00Z", 1.0, "u", kind="inventado")


class RegistryTests(unittest.TestCase):
    def test_registro_deduplica_y_detecta_huecos(self):
        with tempfile.TemporaryDirectory() as tmp:
            registry = Registry(Path(tmp) / "r.sqlite")
            obs = [
                Observation("NOAA_SWPC", "kp_index", "2026-12-27T00:00:00Z", 2.0, "Kp"),
                Observation("NOAA_SWPC", "kp_index", "2026-12-27T03:00:00Z", 3.0, "Kp"),
                Observation("NOAA_SWPC", "kp_index", "2026-12-27T12:00:00Z", 4.0, "Kp"),
            ]
            self.assertEqual(registry.add(obs), 3)
            self.assertEqual(registry.add(obs), 0)
            gaps = registry.gaps("NOAA_SWPC", "kp_index", timedelta(hours=3))
            self.assertEqual(len(gaps), 1)
            registry.close()


if __name__ == "__main__":
    unittest.main()
