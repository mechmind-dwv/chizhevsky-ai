# Aeroionización y campo eléctrico: fuente comprobable

Investigado el 2026-12-29. Objetivo: medir el mecanismo cercano
(aeroionización / campo eléctrico atmosférico) con fuente verificable,
sin simulación disfrazada de dato.

## Ruta A — Datos abiertos de gradiente de potencial (PG), gratis

**GloCAEM** (Global Coordination of Atmospheric Electricity
Measurements) reúne estaciones de campo eléctrico atmosférico en un
archivo común en CEDA, ficheros de 1 s y 1 min en formato idéntico.
Acceso gratuito con registro en CEDA, licencia CC BY 4.0.

- Archivo: https://data.ceda.ac.uk/badc/glocaem/data
- Estaciones más cercanas: Évora (Alentejo) y Graciosa (Azores).
  No consta estación española.
- Mide gradiente de potencial (V/m), la magnitud clásica del circuito
  eléctrico global; no es conteo de iones.

### Estado verificado el 2026-12-29

- El listado de Évora es público; la descarga exige cuenta CEDA.
- Évora cubre 2015–2019 y Azores hasta 2023: archivo histórico, no
  fuente en vivo. Sirve para contraste retrospectivo preregistrado.
- El instrumento ya sabe registrarlo: `parse_glocaem_pg` en
  `chizhevsky_ai/data_registry.py` y `scripts/registrar_glocaem.py`.

## Ruta B — Contador de iones propio (Gerdien)

Condensador de Gerdien con caudal calibrado: iones positivos y
negativos por separado (aire exterior típico 100–1000 iones/cm³).

- AlphaLab AIC3Pro: ~950 USD, ambas polaridades, ±20 %.
- Estaciones fijas de iones negativos: ~4.200 USD.
- Detectores baratos de consumo: no sirven (rango desde 10⁴, sin
  registro ni calibración).

## Ruta C — Molino de campo casero

Construible en taller (Market Robótic Static); sin calibración contra
referencia, datos relativos.

## Recomendación

1. Ruta A primero: PG histórico en el registro con procedencia.
2. Si hay estructura, preregistrar antes de mirar salud.
3. B/C solo con presupuesto y calibración.

## Lo que no haremos

- Ningún dato simulado presentado como medición.
- Ninguna correlación con salud sin preregistro y controles de
  meteorología local.
