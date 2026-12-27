# API autenticada

La API vive en `chizhevsky_ai/networks/api_server.py` y usa Flask, ya presente
en `requirements.txt`. No es FastAPI ni JWT: es autenticación por token,
suficiente y auditable para un servicio personal de un solo operador.

## Arrancar

```bash
export CHIZHEVSKY_API_TOKEN="$(python -c 'import secrets; print(secrets.token_urlsafe(32))')"
python -m chizhevsky_ai.networks.api_server
```

Sin `CHIZHEVSKY_API_TOKEN` la API se niega a arrancar y a servir datos.
Escucha en `127.0.0.1:27780` por defecto; `CHIZHEVSKY_API_HOST` y
`CHIZHEVSKY_API_PORT` lo cambian. Exponerla fuera de localhost exige TLS
delante (proxy inverso) y rotar el token si se filtra.

## Autenticación

Cabecera `Authorization: Bearer <token>` o `X-API-Key: <token>`.
Comparación en tiempo constante y límite de 60 peticiones por minuto e IP.

## Endpoints

| Ruta | Auth | Qué devuelve |
|---|---|---|
| `GET /health` | No | Estado mínimo, sin datos |
| `GET /api/status` | Sí | Estado, marca temporal UTC |
| `GET /api/solar/current` | Sí | Actividad solar con `data_source` real o `SIMULADO` |

```bash
curl -H "Authorization: Bearer $CHIZHEVSKY_API_TOKEN" \
  http://127.0.0.1:27780/api/solar/current
```

Toda respuesta de datos lleva su fuente. Un dato `SIMULADO` se muestra como
simulado y nunca dispara alertas.
