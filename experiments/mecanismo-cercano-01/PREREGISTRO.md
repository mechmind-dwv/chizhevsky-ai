# Preregistro — Mecanismo cercano 01

**Fecha de preregistro:** 28 de diciembre de 2026, antes de mirar la relación
entre exposición y resultado.
**Estado:** preregistrado, sin ejecutar.
**Regla de la casa:** crear para refutar. Si cae, se publica que cayó.

## 1. Pregunta

El mecanismo cercano de Benjamín no es «mínimo y máximo solar»: es lo
biológico y próximo —ritmos circadianos, aeroionización, la piel como
interfaz—. Este experimento contrasta su primer eslabón medible hoy:

> ¿La actividad geomagnética horaria (Kp) se asocia, con un retardo corto y
> declarado, a la incidencia semanal de infección respiratoria aguda (IRA)
> en España, una vez controladas la estación y la tendencia?

Plantilla de Chizhevsky (cap. III): de sus tres preguntas —activación del
agente, resistencia del huésped, simultaneidad— esta forma contrasta la
**resistencia del huésped**: el campo perturbaría al organismo (circadiano /
aeroionización) y la incidencia subiría después, no a la vez.

## 2. Hipótesis con signo

- **H1 (forma a contrastar):** mayor Kp medio en la semana *w−1* se asocia a
  **mayor** incidencia IRA en la semana *w* (coeficiente positivo), tras
  controles.
- **H0:** no hay asociación, o es negativa, o desaparece con los controles.
- Lag principal declarado: **1 semana**. Lags secundarios declarados: 0 y 2
  semanas. Ningún otro lag cuenta como confirmación; explorar otros es
  generar la siguiente hipótesis, no validar esta.

## 3. Datos (solo con procedencia)

- **Exposición:** Kp planetario de NOAA SWPC, agregado a media semanal y a
  horas con Kp ≥ 5 por semana. Histórico: archivo GFZ Potsdam (Kp 1932–hoy),
  misma escala. El registro Sol–Campo–Vida de este repo aporta la serie viva
  desde diciembre de 2026.
- **Resultado:** incidencia semanal IRA por 100.000 habitantes, sistema
  SiVIRA (ISCIII, España). Serie histórica disponible desde la temporada
  2020-21; la gripe (incidencia y positividad) como resultado secundario
  declarado.
- **Covariables de control:** semana del año (estacionalidad, armónicos
  anuales y semestrales), tendencia temporal, temperatura media semanal
  España (AEMET) si la serie es accesible con procedencia; si no, se declara
  su ausencia como limitación, no se sustituye por datos sin fuente.
- **Aeroionización y campo eléctrico atmosférico:** sin sensor ni fuente
  verificable todavía; quedan fuera de esta forma. Entran cuando exista
  fuente, como experimento 02, no como covariable improvisada.

## 4. Diseño

- **Muestra de ajuste:** temporadas 2020-21 a 2025-26 (semanas SiVIRA
  completas). Las temporadas de pandemia se marcan con indicador propio;
  no se borran en silencio.
- **Fuera de muestra:** temporada 2026-27 en adelante, datos que aún no
  existen al preregistrar. La forma solo se considera viva si el signo y la
  magnitud aguantan fuera de muestra.
- **Modelo:** regresión de la incidencia (log) sobre Kp medio semanal con
  lag, armónicos estacionales, tendencia e indicador pandémico; errores
  robustos a autocorrelación (Newey–West o equivalente declarado en el
  script).
- **Controles de misma época:** permutación por bloques de temporada —
  Kp de una temporada contra IRA de otra temporada con la misma estación—
  para comprobar que la señal no es solo «invierno con invierno».
- **Corrección por multiplicidad:** Bonferroni sobre los 3 lags declarados
  (α = 0,05/3). El resultado secundario (gripe) no rescata un principal nulo.

## 5. Criterio de caída (escrito antes de mirar)

La forma **cae** si ocurre cualquiera de estas:

1. El coeficiente del lag principal es ≤ 0, o su p corregida ≥ 0,05 en la
   muestra de ajuste.
2. La señal aparece igual o más fuerte en los controles de misma época
   permutados (es estación, no campo).
3. Fuera de muestra (2026-27) el signo se invierte o el efecto se reduce a
   menos de la mitad del estimado en ajuste.

Si cae, se publica el resultado negativo en este mismo directorio con el
mismo detalle que si hubiera aguantado. Cae la forma, no la intuición: el
mecanismo (circadiano/aeroionización) seguiría sin definir y pediría otra
forma, con su propio preregistro.

## 6. Qué no cuenta como evidencia

- Correlaciones precargadas o escritas a mano de versiones anteriores.
- Datos simulados mezclados con reales (el registro los etiqueta y aquí se
  excluyen).
- Lags, ventanas o subgrupos elegidos después de ver el resultado.
- «Se ve en el gráfico» sin el contraste declarado.

## 7. Entregables al ejecutar

- Script reproducible en este directorio, con versiones de datos y fecha de
  descarga.
- `RESULTADOS.md` con estimación, intervalos, controles permutados y
  veredicto según el criterio del apartado 5, salga lo que salga.
- Actualización de `ROADMAP.md` Fase 3 con el veredicto.

## 8. Firmas de intención

- Benjamín Cabeza Durán (MechMind): mecanismo cercano, crear para refutar.
- Chiqui: preregistro escrito antes de mirar, sin ejecutar hasta su palabra.
