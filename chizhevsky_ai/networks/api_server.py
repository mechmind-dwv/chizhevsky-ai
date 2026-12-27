"""API HTTP autenticada de Chizhevsky AI.

Diseño deliberadamente pequeño y honesto:

- Autenticación por token Bearer o cabecera ``X-API-Key``.
- El token vive solo en la variable de entorno ``CHIZHEVSKY_API_TOKEN``.
- Sin token configurado, la API se niega a servir datos (falla cerrada).
- Comparación en tiempo constante y límite de peticiones por IP.
- Cada respuesta de datos lleva su fuente: real o ``SIMULADO``.
- Escucha en localhost por defecto; exponerla fuera exige TLS delante.
"""

from __future__ import annotations

import hmac
import os
import time
from collections import defaultdict, deque
from datetime import datetime, timezone
from functools import wraps

from flask import Flask, jsonify, request

TOKEN_ENV = "CHIZHEVSKY_API_TOKEN"
RATE_LIMIT = 60
RATE_WINDOW_SECONDS = 60


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _provided_token() -> str:
    auth = request.headers.get("Authorization", "")
    if auth.lower().startswith("bearer "):
        return auth[7:].strip()
    return request.headers.get("X-API-Key", "").strip()


def _default_solar_provider() -> dict:
    from ..galactic_monitoring.galactic_monitor import GalacticMonitor

    return GalacticMonitor().monitor_current_activity()


def create_app(token: str | None = None, solar_provider=None) -> Flask:
    """Crea la app. ``token`` y ``solar_provider`` son inyectables en tests."""
    app = Flask(__name__)
    configured_token = token if token is not None else os.environ.get(TOKEN_ENV, "")
    provider = solar_provider or _default_solar_provider
    hits: dict[str, deque] = defaultdict(deque)

    def rate_limited() -> bool:
        now = time.monotonic()
        bucket = hits[request.remote_addr or "desconocida"]
        while bucket and now - bucket[0] > RATE_WINDOW_SECONDS:
            bucket.popleft()
        if len(bucket) >= RATE_LIMIT:
            return True
        bucket.append(now)
        return False

    def require_auth(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            if rate_limited():
                return jsonify(error="demasiadas peticiones"), 429
            if not configured_token:
                return jsonify(
                    error=f"API sin configurar: define {TOKEN_ENV} en el entorno"
                ), 503
            provided = _provided_token()
            if not provided or not hmac.compare_digest(provided, configured_token):
                return jsonify(error="no autorizado"), 401
            return view(*args, **kwargs)

        return wrapped

    @app.get("/health")
    def health():
        # Público y mínimo: no revela datos ni configuración.
        return jsonify(status="ok", service="chizhevsky-ai-api")

    @app.get("/api/status")
    @require_auth
    def status():
        return jsonify(
            status="ok",
            service="chizhevsky-ai-api",
            timestamp=_utc_now(),
            auth="token",
        )

    @app.get("/api/solar/current")
    @require_auth
    def solar_current():
        try:
            activity = provider()
        except Exception:
            return jsonify(error="fuente solar no disponible"), 502
        return jsonify(
            timestamp=_utc_now(),
            data_source=activity.get("data_source", "DESCONOCIDA"),
            activity=activity,
        )

    @app.errorhandler(404)
    def not_found(_error):
        return jsonify(error="ruta no encontrada"), 404

    return app


def main() -> None:
    if not os.environ.get(TOKEN_ENV):
        raise SystemExit(
            f"Define {TOKEN_ENV} antes de arrancar: la API no sirve datos sin token."
        )
    host = os.environ.get("CHIZHEVSKY_API_HOST", "127.0.0.1")
    port = int(os.environ.get("CHIZHEVSKY_API_PORT", "27780"))
    create_app().run(host=host, port=port, debug=False)


if __name__ == "__main__":
    main()
