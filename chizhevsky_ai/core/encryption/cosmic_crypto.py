"""
🔒 Cifrado real para Chizhevsky AI.

Sustituye la antigua codificación base64 con clave predecible por Fernet
(AES-128-CBC + HMAC-SHA256) de la biblioteca `cryptography`, ya presente
en requirements.txt.

La clave vive solo en el entorno, en CHIZHEVSKY_CRYPTO_KEY, y debe ser
una clave Fernet válida (32 bytes en base64 urlsafe). Sin clave, o con
una clave inválida, este módulo falla en cerrado: nunca inventa una.

Generar una clave nueva (una sola vez, y guardarla fuera del repo):

    python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"

El formato antiguo 🌌<base64>🔭 no era cifrado, era codificación: se
sigue leyendo con decrypt_legacy() para no perder mensajes viejos, pero
encrypt() ya nunca lo produce.
"""
import base64
import os

from cryptography.fernet import Fernet, InvalidToken

ENV_KEY = "CHIZHEVSKY_CRYPTO_KEY"
LEGACY_PREFIX = "🌌"
LEGACY_SUFFIX = "🔭"


class CosmicCryptoError(RuntimeError):
    """Falta la clave o no es válida: no se cifra nada."""


class CosmicCrypto:
    def __init__(self, key=None):
        raw = key if key is not None else os.environ.get(ENV_KEY)
        if not raw:
            raise CosmicCryptoError(
                f"Falta {ENV_KEY} en el entorno; sin clave no se cifra. "
                "Genera una con Fernet.generate_key() y guárdala fuera del repo."
            )
        if isinstance(raw, str):
            raw = raw.encode()
        try:
            self._fernet = Fernet(raw)
        except (ValueError, TypeError) as exc:
            raise CosmicCryptoError(
                f"{ENV_KEY} no es una clave Fernet válida."
            ) from exc

    @staticmethod
    def generate_key():
        """Clave Fernet nueva, para guardarla en el entorno, nunca en el repo."""
        return Fernet.generate_key().decode()

    def encrypt(self, message):
        """Cifra un texto y devuelve el token Fernet como texto."""
        return self._fernet.encrypt(message.encode()).decode()

    def decrypt(self, token):
        """Descifra un token Fernet. Token manipulado o clave errónea: falla."""
        try:
            return self._fernet.decrypt(token.encode()).decode()
        except InvalidToken as exc:
            raise CosmicCryptoError(
                "Token inválido o clave equivocada: no se devuelve texto."
            ) from exc

    @staticmethod
    def decrypt_legacy(encoded_message):
        """Lee el formato antiguo 🌌<base64>🔭.

        Ojo: eso era codificación base64, no cifrado; cualquiera podía
        leerlo. Solo sirve para recuperar mensajes viejos.
        """
        if encoded_message.startswith(LEGACY_PREFIX) and encoded_message.endswith(
            LEGACY_SUFFIX
        ):
            encoded = encoded_message[len(LEGACY_PREFIX) : -len(LEGACY_SUFFIX)]
            return base64.b64decode(encoded).decode()
        raise CosmicCryptoError("No es un mensaje del formato antiguo 🌌…🔭.")
