# Preregistro — Gripe 02

**Fecha de preregistro:** 29 de diciembre de 2026, antes de mirar datos
nuevos.
**Estado:** preregistrado, sin ejecutar.
**Regla de la casa:** crear para refutar. Si cae, se publica que cayó.

## Origen honesto de esta forma

En el mecanismo cercano 01 la gripe era resultado **secundario** declarado
y salió una pista: Kp semanal → incidencia de gripe a la semana siguiente,
coeficiente ≈ +0,200 (≈ +22 % por punto de Kp), p corregida 0,192. Esa
pista **no rescató** el principal caído y nació mirando la misma muestra,
así que no puede confirmarse en esa muestra. Este experimento la
preregistra como forma propia sobre **datos frescos**.

## 1. Pregunta

> ¿La actividad geomagnética (Kp medio semanal) se asocia, con retardo de
> una semana, a la incidencia semanal de gripe en España, una vez
> controladas la estación y la tendencia, en temporadas no usadas para
> generar la pista?

## 2. Hipótesis con signo

- **H1:** mayor Kp medio en la semana *w−1* se asocia a **mayor**
  incidencia de gripe en la semana *w* (coeficiente positivo), tras
  controles.
- **H0:** no hay asociación, o es negativa, o desaparece con los controles.
- Lag principal único: **1 semana**. Sin lags secundarios que rescaten:
  cualquier otro lag es generar otra hipótesis.

## 3. Datos (solo con procedencia)

- **Exposición:** Kp planetario, archivo GFZ Potsdam para el histórico y
  registro Sol–Campo–Vida de este repo para la serie viva; media semanal.
- **Resultado principal:** incidencia semanal de gripe por 100.000
  habitantes, sistema SiVIRA (ISCIII, España).
- **Covariables:** semana del año (armónicos anuales y semestrales),
  tendencia temporal. Temperatura AEMET solo si es accesible con
  procedencia; si no, se declara su ausencia.
- **Aeroionización y campo eléctrico:** fuera de esta forma hasta que
  exista sensor o fuente verificable.

## 4. Diseño

- **Muestra de confirmación:** temporada 2026-27 en adelante, datos que
  no existían al generar la pista. La muestra 2022-23 a 2025-26 queda
  como origen de la pista y **no** cuenta como confirmación.
- **Modelo:** regresión de la incidencia de gripe (log) sobre Kp medio
  semanal con lag 1, armónicos estacionales y tendencia; errores robustos
  a autocorrelación (Newey–West o equivalente declarado en el script).
- **Controles de misma época:** permutación por bloques de temporada —
  Kp de una temporada contra gripe de otra con la misma estación—.
- **Multiplicidad:** un solo contraste principal, α = 0,05, sin corrección
  que esconda ni rescate.

## 5. Criterio de caída (escrito antes de mirar)

La forma **cae** si ocurre cualquiera de estas:

1. El coeficiente del lag 1 es ≤ 0, o su p ≥ 0,05 en la muestra de
   confirmación.
2. La señal aparece igual o más fuerte en los controles permutados
   (es estación, no campo).
3. El efecto confirmado es menor que la mitad del de la pista
   (coeficiente < +0,100), aunque sea significativo: la pista era
   exageración de muestra pequeña.

Si cae, se publica el resultado negativo en este directorio con el mismo
detalle. Cae esta forma —Kp semanal → gripe a la semana siguiente en
España—, no la intuición ni el mecanismo cercano, que sigue sin
aeroionización medida.

## 6. Cuándo se ejecuta

Al cerrar la temporada 2026-27 con semanas SiVIRA completas, o antes solo
si Benjamín lo ordena declarando la muestra parcial como limitación.
