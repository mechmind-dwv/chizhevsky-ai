# 🔭 chizhevsky-ai — Observatorio Sol–Campo–Vida

![Estado](https://img.shields.io/badge/Estado-ACTIVO-00C2A8)
![Licencia](https://img.shields.io/badge/Licencia-GPL--3.0-07111F)
![Python](https://img.shields.io/badge/Python-3.11+-FFB000)
![Web](https://img.shields.io/badge/Web-mechmind--dwv.github.io%2Fchizhevsky--ai-00C2A8)

> «Todo sujeto pasivo está influenciado por las energías circundantes.»

**chizhevsky-ai** es un instrumento abierto de heliobiología inspirado en
Alexander Leonidovich Chizhevsky (1897–1964): mide el acoplamiento
Sol–Campo–Vida con datos reales, cada cifra con su fuente, su hora y su
etiqueta, y pone sus hipótesis a prueba con criterios escritos **antes**
de mirar los datos nuevos.

🌐 **Web pública:** https://mechmind-dwv.github.io/chizhevsky-ai/

## La regla de la casa

**Crear para refutar.** No compramos ideologías, las construimos — y las
ponemos a prueba. Cada experimento se preregistra con su criterio de
caída; si la forma cae, se publica que cayó. Correlación no es
causalidad. Los datos se etiquetan siempre como **real**, **previsión**,
**simulación** o **hipótesis**, y nunca se mezclan.

## Qué mide hoy

| Fuente | Magnitud | Cadencia |
|---|---|---|
| NOAA SWPC | Índice Kp geomagnético | Diaria, con procedencia |
| SILSO | Número de manchas solares | Diaria |
| NASA DONKI / CCMC | Llamaradas solares (clase y hora) | Diaria |

Un workflow de GitHub Actions registra las tres fuentes cada día en una
base SQLite con procedencia completa, genera el panel y envía el pulso
diario por Telegram (**@ChizhevskyAI_Bot**).

## Piezas del instrumento

- **Registro de datos** — `chizhevsky_ai/data_registry.py` y
  `scripts/registrar_fuentes.py`: observaciones con fuente, instante y
  tipo (real / previsión / simulado / hipótesis), sin duplicados.
- **Panel** — `scripts/panel_registro.py` (puerto 27781): resumen y
  observaciones por tipo, con exportación a HTML estático.
- **API autenticada** — `chizhevsky_ai/networks/api_server.py`
  (puerto 27780): token por entorno (`CHIZHEVSKY_API_TOKEN`),
  fail-closed, límite de velocidad. Ver [`docs/API.md`](docs/API.md).
- **Bot de Telegram** — `scripts/bot_telegram.py`: pulso diario y
  comandos `/pulso`, `/kp`, `/sol`, `/registro`, `/ayuda`, solo para el
  chat autorizado.
- **Cifrado real** — Fernet con clave solo por entorno
  (`CHIZHEVSKY_CRYPTO_KEY`), fail-closed sin clave.

## Experimentos

- **Mecanismo cercano 01** — ejecutado y **caído en esa forma**: el Kp
  semanal no predijo la IRA nacional de la semana siguiente según los
  criterios preregistrados. La gripe quedó como pista secundaria, sin
  rescatar el resultado principal.
  Ver [`experiments/mecanismo-cercano-01/`](experiments/mecanismo-cercano-01/).
- **Gripe 02** — **preregistrada** sobre datos frescos (temporada
  2026-27 en adelante): la pista de la gripe como forma propia, con
  criterio de caída escrito antes de mirar.
  Ver [`experiments/gripe-02/PREREGISTRO.md`](experiments/gripe-02/PREREGISTRO.md).

## Cadena de referencias

Hipócrates, *Aires, aguas y lugares* → *Compendium de epidemia* de
París (1348) → Chizhevsky, *Epidemias y perturbaciones
electromagnéticas del medio externo* (1938) → Hope-Simpson → Churilov
(2017) → Zigel, *La culpa es del Sol* (1972).

- [`docs/REFERENCIAS.md`](docs/REFERENCIAS.md) — la cadena, con fuentes.
- [`docs/BIOGRAFIA.md`](docs/BIOGRAFIA.md) — biografía corregida de
  Chizhevsky.

## Puesta en marcha

```bash
git clone https://github.com/mechmind-dwv/chizhevsky-ai.git
cd chizhevsky-ai
pip install -r requirements.txt

# Registrar las fuentes de hoy (NOAA, SILSO, DONKI)
python scripts/registrar_fuentes.py

# Panel local en http://localhost:27781
python scripts/panel_registro.py

# API autenticada en http://localhost:27780 (requiere token)
CHIZHEVSKY_API_TOKEN=tu-token python -m chizhevsky_ai.networks.api_server
```

Los secretos van siempre por variables de entorno o GitHub Secrets,
nunca en el código. Ver [`docs/INSTALACION.md`](docs/INSTALACION.md) y
[`SECURITY.md`](SECURITY.md).

## Estado y hoja de ruta

Lo construido, lo que falta y lo que está fuera de alcance hasta
decidirlo con diseño y tests están en [`TODO.md`](TODO.md),
[`ROADMAP.md`](ROADMAP.md) y [`ARQUITECTURA.md`](ARQUITECTURA.md).
Las correlaciones históricas precargadas son ilustrativas, no evidencia.

## Contribuir

Fork, rama, cambio pequeño y pull request con su porqué. Las ideas se
preregistran antes de contrastarlas. Ver
[`CONTRIBUTING.md`](CONTRIBUTING.md) y
[`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).

## Licencia

GPL-3.0. Comparto sin propiedad, para que la gente aprenda: el código,
el registro y los resultados —también los negativos— están abiertos
para quien quiera comprobarlos o refutarlos.

**Nosotros somos el Sol 🌞**
