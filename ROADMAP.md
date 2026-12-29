# Roadmap — Chizhevsky AI

## Fase 0. Arranque honesto

Objetivo: que lo que dice arrancar, arranque, y que cada dato declare su
fuente.

- Imports y dependencias corregidos.
- Servidor mínimo, servidor de salud y monitor verificados en sandbox.
- Datos simulados etiquetados; sin alertas desde simulación.
- Pruebas de humo, Dependabot y CI de solo lectura.

## Fase 1. Una sola casa

Objetivo: separar lo vivo de la arqueología de taller sin borrar intención.

- Elegir entrada principal única.
- Archivar o retirar variantes duplicadas según su valor.
- Limpiar logs, `egg-info` y copias de seguridad versionadas.
- Dejar estructura, instalación y puertos reales documentados en `docs/`.

## Fase 2. Instrumento Sol–Campo–Vida

Objetivo: medir antes de interpretar.

- [x] Fuentes reales con marca temporal: NOAA Kp, NASA DONKI y SILSO.
- [x] Registro local reproducible con fuente, versión y huecos de datos
      (`chizhevsky_ai/data_registry.py`, `scripts/registrar_fuentes.py`).
- Aeroionización, campo eléctrico y ritmos circadianos solo cuando exista
  sensor o fuente comprobable.
- [x] Panel que distinga observación, previsión, simulación e hipótesis
      (`scripts/panel_registro.py`, puerto 27781).

## Fase 3. Contraste preregistrado

Objetivo: crear para refutar.

- Hipótesis escrita antes de mirar el resultado.
- Ventana, lag, controles de misma época y criterio de caída definidos.
- Datos fuera de muestra y publicación también del resultado negativo.
- Ninguna correlación precargada cuenta como evidencia.

## Fase 4. Servicios

Objetivo: exponer solo lo que ya sea fiable.

- [x] API con autenticación, límites y registro seguro.
- [x] Bot de Telegram con comandos reales y fuente en cada respuesta
      (`--resumen` en Actions; escucha interactiva /pulso /kp /sol
      /registro /ayuda solo para el chat autorizado, proceso vivo).
- Despliegue reproducible y copias de seguridad probadas.

## Fuera de alcance hasta decidirlo

FastAPI, red P2P, análisis wavelet, causalidad de Granger, JWT y
digitalización de obras completas no están implementados. Entran solo con
diseño, pruebas y responsable de mantenimiento.

- [x] Fase 3: preregistro del mecanismo cercano 01 escrito antes de mirar (`experiments/mecanismo-cercano-01/PREREGISTRO.md`, 2026-12-28); ejecutar solo con palabra de Benjamín.
- [x] Fase 3: mecanismo cercano 01 ejecutado 2026-12-28 — la forma CAE (lag 1: coef +0,018, p Bonferroni 1,0; permutación p=0,667). Ver `experiments/mecanismo-cercano-01/RESULTADOS.md`. Fuera de muestra 2026-27 pendiente, sin rescatar la forma.
- [x] Fase 3: gripe 02 preregistrada 2026-12-29 sobre datos frescos (temporada 2026-27 en adelante); la pista secundaria del 01 como forma propia. Ver `experiments/gripe-02/PREREGISTRO.md`. Ejecutar al cierre de la temporada o antes solo con palabra de Benjamín y limitación declarada.
- [x] Fase 4: cifrado real Fernet con clave solo por entorno (2026-12-29) y tests por capa core/networks/analysis.
- [x] Fase 4: web pública en GitHub Pages (2026-12-29), verificada en vivo: https://mechmind-dwv.github.io/chizhevsky-ai/
- [x] Fase 1: README profesional y veraz (2026-12-29), sin promesas no construidas.

## Siguiente afinación (a elegir por Benjamín)

- Escucha interactiva del bot en proceso siempre encendido (Termux descartado).
- Sensor o fuente comprobable de aeroionización / campo eléctrico.
- Decidir FastAPI, P2P, wavelet, Granger, JWT: entran con diseño y tests, o salen del mapa.
- Revocar/rotar credenciales expuestas en el historial y decidir si purgarlo.
