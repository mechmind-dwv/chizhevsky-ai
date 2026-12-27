# Mecanismos biológicos — lectura de noosfera-app

Fuente: `mechmind-dwv/noosfera-app`, `docs/SCIENCE.md` y
`docs/DATA_SOURCES.md`, leídos el 28 de diciembre de 2026 a petición de
Benjamín. Este anexo no cambia el preregistro: sitúa qué eslabón contrasta
cada mecanismo y cuál queda fuera.

## Los cuatro mecanismos y su etiqueta en noosfera-app

1. **Luz → ritmo circadiano y hormonal. MECANISMO ESTABLECIDO.**
   ipRGC con melanopsina (~480 nm) → núcleo supraquiasmático → melatonina,
   cortisol, temperatura, sueño/vigilia. En este experimento actúa como
   **confusor a controlar**, no como exposición: la estación (fotoperiodo)
   ya entra por los armónicos estacionales. Si la señal Kp desapareciera al
   controlar estación, era luz disfrazada.
2. **Resonancia Schumann → ondas cerebrales. EVIDENCIA PARCIAL.**
   Cavidad Tierra–ionosfera ~7,83 Hz, solape alfa/theta, coherencia EEG
   reportada (Pobachenko 2006), mecanismo biofísico sin resolver. **Fuera de
   esta forma**: no medimos Schumann; Kp no es su sustituto.
3. **Aero-ionización → sangre y sistema nervioso. HIPÓTESIS ACTIVA.**
   Cadena de Chizhevsky: erupción → tormenta geomagnética → ionización
   atmosférica alterada → aero-iones inhalados → eritrocitos y transmisión
   nerviosa. Es el eslabón que este experimento toca **solo en su primer
   paso medible** (Kp → incidencia con lag). Sin sensor de iones, un
   resultado positivo no demostraría la cadena entera; uno negativo tampoco
   la refutaría entera. Cae o aguanta esta forma, no el mecanismo.
4. **Geomagnetismo → viscosidad sanguínea. HIPÓTESIS ACTIVA.**
   Potencial zeta eritrocitario y agregación; tradición electrohematológica
   que este repo ya trae en su módulo de hematología. Mismo estatuto que el
   3: forma indirecta vía Kp, validación directa pendiente de medición
   sanguínea controlada.

## Índice de Carga Disipativa σ

noosfera-app define σ normalizado = 0,5·(|B−B₀|/25) + 0,3·(Kp/9) +
0,2·rfProxy, con B₀ = 48 μT y rfProxy **simulado**. Por la regla de la casa
—simulado nunca se mezcla con real— σ **no** entra como exposición en este
experimento. Si algún día rfProxy se mide y los pesos se justifican, σ
podrá preregistrarse como exposición propia en otro experimento.

## Sensores del observatorio ciudadano

Magnetómetro del teléfono, luz ambiental, UV, F10.7, DONKI y PPG por cámara
son la capa de medición personal de noosfera-app. Para el mecanismo cercano,
el salto que falta es el mismo en ambos repos: **aeroionización y campo
eléctrico atmosférico medidos**, no inferidos. Cuando exista fuente
verificable, experimento 02.
