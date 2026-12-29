# Aeroionización y campo eléctrico: fuente comprobable

Investigado el 2026-12-29. Objetivo: medir el mecanismo cercano
(aeroionización / campo eléctrico atmosférico) con fuente verificable,
sin simulación disfrazada de dato.

## Ruta A — Datos abiertos de gradiente de potencial (PG), gratis

**GloCAEM** (Global Coordination of Atmospheric Electricity
Measurements) reúne estaciones de campo eléctrico atmosférico de todo
el mundo en un archivo común en CEDA, con ficheros de 1 s y 1 min en
formato idéntico y datos meteorológicos asociados. Acceso gratuito con
registro en CEDA, licencia CC BY 4.0.

- Archivo: https://data.ceda.ac.uk/badc/glocaem/data
- Estaciones más cercanas a España: Évora (Alentejo, Portugal) y
  Graciosa (Azores). No consta estación española en la red.
- Qué mide: gradiente de potencial (V/m), la magnitud clásica del
  circuito eléctrico global; no es conteo de iones, pero es la variable
  con la que la literatura de electricidad atmosférica trabaja y la que
  Chizhevsky habría reconocido.

Ventaja: datos reales ya, sin comprar nada. Límite: ninguna estación
está en Chipiona; el PG local depende mucho de la meteorología local.

## Ruta B — Contador de iones propio (Gerdien)

El instrumento serio es el condensador de Gerdien con ventilador de
caudal calibrado, que mide iones positivos y negativos por separado
(iones/cm³; el aire exterior típico da 100–1000).

- AlphaLab AIC3Pro: ~950 USD, ambas polaridades, resolución 10
  iones/cc, precisión declarada ±20 %. Salida analógica para registrar.
- Estaciones fijas de iones negativos (p. ej. Tianwei TW-FZ4):
  ~4.200 USD, pensadas para monitorización continua.
- Los detectores baratos de «iones negativos» para productos de
  consumo no sirven: rango que empieza en 10⁴ iones/cm³, sin registro
  de datos y sin calibración; miden el reclamo, no el aire.

Ventaja: mide en Chipiona, el aire que respiras. Límite: coste y
calibración; ±20 % obliga a pensar en variaciones relativas, no en
valores absolutos.

## Ruta C — Molino de campo (field mill) casero

Un molino de campo mide el PG local y es construible con taller
(Market Robótic Static podría fabricarlo): motor, palas, electrodo y
electrómetro. Es el instrumento que usan las estaciones GloCAEM
(p. ej. Boltek EFM-100). Sin calibración contra una referencia, sus
datos son relativos; con ella, comparables.

## Recomendación

1. Empezar por la Ruta A: registrar PG de Évora/Azores en el registro
   Sol–Campo–Vida con procedencia, igual que NOAA/SILSO/DONKI.
2. Si el PG muestra estructura que merezca contraste, preregistrar la
   forma antes de mirar resultados de salud.
3. La Ruta B/C solo con presupuesto y calibración; nunca un detector
   de consumo como fuente.

## Lo que no haremos

- Ningún dato de aeroionización simulado presentado como medición.
- Ninguna correlación con salud sin preregistro y controles de
  meteorología local (viento, humedad, aerosoles mueven el PG).
