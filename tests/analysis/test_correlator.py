"""Tests de la capa analysis: matemática conocida y base temporal.

Las correlaciones históricas precargadas son ejemplo ilustrativo, no
evidencia (ver TODO.md); estos tests fijan el comportamiento del código,
no la verdad de esos números.
"""

import tempfile
import unittest
from pathlib import Path

from chizhevsky_ai.historical_analysis.chizhevsky_correlator import (
    ChizhevskyCorrelator,
)


class CorrelatorTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        db = str(Path(self.tmp.name) / "historical.db")
        self.correlator = ChizhevskyCorrelator(db_path=db)

    def tearDown(self):
        self.tmp.cleanup()

    def test_correlacion_perfecta(self):
        value = self.correlator.calculate_correlation([1, 2, 3], [2, 4, 6])
        self.assertAlmostEqual(value, 1.0)

    def test_correlacion_inversa_es_fuerza_positiva(self):
        value = self.correlator.calculate_correlation([1, 2, 3], [6, 4, 2])
        self.assertAlmostEqual(value, 1.0)

    def test_sin_datos_precargados_al_arrancar(self):
        self.assertEqual(self.correlator.get_historical_correlations(), [])

    def test_carga_precargada_queda_en_su_base(self):
        self.correlator.load_chizhevsky_data()
        rows = self.correlator.get_historical_correlations()
        self.assertGreater(len(rows), 0)
        for row in rows:
            self.assertIn("cycle", row)
            self.assertIn("correlation", row)


if __name__ == "__main__":
    unittest.main()
