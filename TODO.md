# TODO — Chizhevsky AI

Lista viva de trabajo. El README conserva la visión; este fichero guarda el
estado comprobado y el siguiente paso de cada pieza.

## Hecho en el arreglo de arranque honesto

- [x] Corregir los imports relativos del integrador.
- [x] Añadir `python-dotenv` a `requirements.txt`.
- [x] Quitar la ruta raíz duplicada del servidor de salud cósmica.
- [x] Etiquetar los datos simulados como `SIMULADO` en monitor, salud y reporte.
- [x] Impedir alertas de Telegram generadas desde datos simulados.
- [x] Añadir pruebas de humo de arranque y etiquetas.
- [x] Documentar arquitectura, roadmap y seguridad sin tocar el README.
- [x] Añadir Dependabot para Python y GitHub Actions.

## Siguiente paso

- [ ] Pegar `.github/workflows/ci.yml` a mano si la app de GitHub no permite
      empujar workflows, y comprobar la primera corrida en verde.
- [x] Limpiar la raíz: entradas vivas en raíz, utilidades en `scripts/`,
      pruebas manuales en `tests/manual/` y variantes/parches duplicados
      retirados del árbol (la historia de Git los conserva).
- [ ] Sustituir las correlaciones históricas precargadas por un dataset con
      fuente, fecha y método, o mantenerlas solo como ejemplo ilustrativo.
- [ ] Separar en el código observación, simulación e hipótesis con tipos o
      campos obligatorios de fuente.
- [ ] Preregistrar cualquier contraste Sol–Campo–Vida antes de mirar los
      datos: ventana, lag, controles y criterio de refutación.
- [ ] Revisar dependencias antiguas y fijar versiones compatibles con la
      versión de Python soportada.
- [x] Retirar del árbol logs y `*.egg-info` versionados y reforzar
      `.gitignore` para logs rotados.
- [ ] Añadir autenticación y límites antes de exponer cualquier servidor
      fuera de localhost.
- [ ] Cotejo de arquitectura hecho en `ARQUITECTURA.md`: la estructura del
      README vive como embrión dentro del paquete `chizhevsky_ai/`; no mover
      a carpetas de raíz. Huecos verdaderos: datos versionados con fuente,
      API con autenticación, P2P, cifrado real, análisis estadístico
      reproducible y suites de tests por capa.
- [x] Sustituir `cosmic_crypto.py` (base64 con clave predecible) por cifrado
      real Fernet (`cryptography`), clave solo por entorno
      `CHIZHEVSKY_CRYPTO_KEY`, fallo en cerrado sin clave y lectura del
      formato antiguo 🌌…🔭 como codificación, no cifrado.
      Tests por capa en `tests/core/` (7 tests).
- [x] Crear `data/` con registro reproducible NOAA/SILSO/DONKI y procedencia
      por observación; la base local no se versiona.
- [x] Panel que distinga observación, previsión, simulación e hipótesis
      leyendo del registro, no de valores sueltos (`scripts/panel_registro.py`).
- [ ] Decidir si FastAPI, P2P, wavelet, Granger y JWT entran en el roadmap
      como construcción nueva o salen de la descripción pública.

## Regla de la casa

Crear para refutar: ningún número se presenta como descubrimiento si nació
simulado, precargado o elegido al azar. Dato real, simulación e hipótesis
viajan siempre etiquetados.

- [x] Fase 3: preregistro del mecanismo cercano 01 escrito antes de mirar (`experiments/mecanismo-cercano-01/PREREGISTRO.md`, 2026-12-28); ejecutar solo con palabra de Benjamín.
