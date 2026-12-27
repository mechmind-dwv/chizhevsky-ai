import unittest

from chizhevsky_ai.networks.api_server import create_app


def fake_provider():
    return {"kp_index": 2.0, "data_source": "SIMULADO"}


class ApiAuthTests(unittest.TestCase):
    def setUp(self):
        self.client = create_app(token="token-de-prueba", solar_provider=fake_provider).test_client()

    def test_health_es_publico_y_minimo(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "ok")

    def test_sin_token_no_hay_datos(self):
        self.assertEqual(self.client.get("/api/status").status_code, 401)
        self.assertEqual(self.client.get("/api/solar/current").status_code, 401)

    def test_token_incorrecto_rechazado(self):
        response = self.client.get(
            "/api/status", headers={"Authorization": "Bearer incorrecto"}
        )
        self.assertEqual(response.status_code, 401)

    def test_bearer_correcto(self):
        response = self.client.get(
            "/api/status", headers={"Authorization": "Bearer token-de-prueba"}
        )
        self.assertEqual(response.status_code, 200)

    def test_api_key_correcta_y_fuente_etiquetada(self):
        response = self.client.get(
            "/api/solar/current", headers={"X-API-Key": "token-de-prueba"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["data_source"], "SIMULADO")

    def test_sin_token_configurado_falla_cerrada(self):
        client = create_app(token="", solar_provider=fake_provider).test_client()
        response = client.get(
            "/api/status", headers={"Authorization": "Bearer lo-que-sea"}
        )
        self.assertEqual(response.status_code, 503)


if __name__ == "__main__":
    unittest.main()
