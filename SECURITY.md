# Seguridad — Chizhevsky AI

## Reporte responsable

Si encuentras una vulnerabilidad, no la publiques con datos sensibles ni
secretos. Abre un aviso privado de seguridad en GitHub si está disponible o
contacta con el mantenedor por el canal indicado en el README.

## Secretos

- Las claves NASA, tokens de Telegram y cualquier credencial viven en `.env`
  local o en el gestor de secretos del despliegue.
- Nunca se versionan `.env`, tokens, bases de datos personales ni logs con
  datos sensibles.
- Si un secreto aparece en el historial, se rota o revoca primero; purgar el
  historial es una decisión aparte.

## Servidores

- La API de `chizhevsky_ai/networks/api_server.py` exige token
  (`CHIZHEVSKY_API_TOKEN`), falla cerrada sin él y limita peticiones por IP.
  Escucha en localhost por defecto; fuera de localhost exige TLS delante.
- Los demás servidores Flask son de desarrollo sin autenticación: solo
  localhost hasta añadir autenticación y un servidor de producción.
- Las métricas de salud cósmica son simuladas y no deben usarse para
  decisiones clínicas ni hospitalarias.

## Alertas

- Solo un dato real etiquetado puede disparar una alerta externa.
- Un dato `SIMULADO` se registra y se muestra como simulado, sin Telegram.
- Sin token o chat configurados, el sistema no intenta enviar mensajes.

## Dependencias y CI

- Dependabot vigila Python y GitHub Actions con actualizaciones agrupadas.
- CI corre con permiso de solo lectura sobre el contenido.
- Ningún workflow debe recibir secretos para ejecutar las pruebas de humo.
