"""Tests por capa: core/encryption.

El cifrado real (Fernet) sustituye al base64 con clave predecible.
Sin clave en el entorno no se cifra nada: falla en cerrado.
"""
import base64
import os
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from chizhevsky_ai.core.encryption.cosmic_crypto import (  # noqa: E402
    ENV_KEY,
    CosmicCrypto,
    CosmicCryptoError,
)


class TestCosmicCrypto(unittest.TestCase):
    def setUp(self):
        self.key = CosmicCrypto.generate_key()
        self.crypto = CosmicCrypto(key=self.key)

    def test_ida_y_vuelta(self):
        mensaje = "Alexander Chizhevsky 🌞"
        self.assertEqual(self.crypto.decrypt(self.crypto.encrypt(mensaje)), mensaje)

    def test_cada_cifrado_es_distinto(self):
        mensaje = "mismo mensaje"
        self.assertNotEqual(
            self.crypto.encrypt(mensaje), self.crypto.encrypt(mensaje)
        )

    def test_clave_equivocada_falla(self):
        token = self.crypto.encrypt("secreto")
        otro = CosmicCrypto(key=CosmicCrypto.generate_key())
        with self.assertRaises(CosmicCryptoError):
            otro.decrypt(token)

    def test_token_manipulado_falla(self):
        token = self.crypto.encrypt("secreto")
        manipulado = token[:-4] + ("AAAA" if not token.endswith("AAAA") else "BBBB")
        with self.assertRaises(CosmicCryptoError):
            self.crypto.decrypt(manipulado)

    def test_sin_clave_no_cifra(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(CosmicCryptoError):
                CosmicCrypto()

    def test_clave_por_entorno(self):
        with mock.patch.dict(os.environ, {ENV_KEY: self.key}):
            crypto = CosmicCrypto()
            self.assertEqual(crypto.decrypt(crypto.encrypt("hola")), "hola")

    def test_formato_antiguo_solo_se_lee(self):
        antiguo = "🌌" + base64.b64encode("mensaje viejo".encode()).decode() + "🔭"
        self.assertEqual(CosmicCrypto.decrypt_legacy(antiguo), "mensaje viejo")
        # Y encrypt() ya nunca produce ese formato.
        self.assertFalse(self.crypto.encrypt("mensaje viejo").startswith("🌌"))


if __name__ == "__main__":
    unittest.main()
