"""Pruebas de humo: arranque honesto y etiquetas de simulación."""

import unittest

import cosmic_health_server
import sistema_corregido
import sistema_minimo_funcional
from chizhevsky_ai.integrator_chizhevsky import ChizhevskyIntegrator


class SmokeTest(unittest.TestCase):
    def test_integrator_imports(self):
        self.assertIsNotNone(ChizhevskyIntegrator)

    def test_minimal_server_endpoints(self):
        client = sistema_minimo_funcional.app.test_client()
        self.assertEqual(client.get("/").status_code, 200)
        self.assertEqual(client.get("/api/status").status_code, 200)

    def test_health_metrics_are_labelled_simulated(self):
        client = cosmic_health_server.app.test_client()
        response = client.get("/cosmic-api/health-status")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["data_source"], "SIMULADO")

    def test_simulated_solar_data_is_labelled(self):
        system = sistema_corregido.SistemaChizhevskyCorregido.__new__(
            sistema_corregido.SistemaChizhevskyCorregido
        )
        self.assertEqual(system.simulate_data()["fuente"], "SIMULADO")

    def test_telegram_without_configuration_does_not_send(self):
        system = sistema_corregido.SistemaChizhevskyCorregido.__new__(
            sistema_corregido.SistemaChizhevskyCorregido
        )
        system.TELEGRAM_TOKEN = None
        system.CHAT_ID = None
        self.assertFalse(system.send_telegram_message("prueba"))


if __name__ == "__main__":
    unittest.main()
