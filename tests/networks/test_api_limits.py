"""Tests de la capa networks: límites, errores y salud mínima de la API."""

import unittest

from chizhevsky_ai.networks.api_server import RATE_LIMIT, create_app

AUTH = {"Authorization": "Bearer token-de-prueba"}


def ok_provider():
    return {"kp_index": 2.0, "data_source": "SIMULADO"}


def broken_provider():
    raise RuntimeError("fuente caída")


class ApiLimitsTest(unittest.TestCase):
    def test_health_no_revela_datos(self):
        client = create_app(token="token-de-prueba", solar_provider=ok_provider).test_client()
        body = client.get("/health").get_json()
        self.assertEqual(set(body), {"status", "service"})

    def test_ruta_desconocida_404(self):
        client = create_app(token="token-de-prueba", solar_provider=ok_provider).test_client()
        response = client.get("/no-existe", headers=AUTH)
        self.assertEqual(response.status_code, 404)

    def test_fuente_caida_502_sin_detalle(self):
        client = create_app(token="token-de-prueba", solar_provider=broken_provider).test_client()
        response = client.get("/api/solar/current", headers=AUTH)
        self.assertEqual(response.status_code, 502)
        self.assertNotIn("fuente caída", response.get_data(as_text=True))

    def test_limite_de_peticiones_429(self):
        client = create_app(token="token-de-prueba", solar_provider=ok_provider).test_client()
        codes = [client.get("/api/status", headers=AUTH).status_code
                 for _ in range(RATE_LIMIT + 1)]
        self.assertEqual(codes[-1], 429)
        self.assertTrue(all(c == 200 for c in codes[:-1]))


if __name__ == "__main__":
    unittest.main()
