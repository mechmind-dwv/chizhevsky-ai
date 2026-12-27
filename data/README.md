# Datos

Aquí vive el registro local reproducible (`registro.sqlite`, no versionado)
creado por `scripts/registrar_fuentes.py`.

Reglas:

- Cada observación guarda fuente, variable, marca temporal, valor, unidad,
  tipo (`real`, `prevision`, `simulado`, `hipotesis`), momento de descarga y
  versión del parser.
- Lo simulado nunca se mezcla con lo real ni dispara alertas.
- Los huecos se detectan y se declaran; no se rellenan en silencio.
- Solo entran datasets con fuente, fecha y licencia conocidas. Nada de
  carpetas vacías para que el dibujo coincida.

Fuentes actuales: NOAA SWPC (Kp), SILSO (número de manchas mensual) y NASA
DONKI (llamaradas, vía CCMC sin clave desde su mudanza de 2026). Aeroionización, campo eléctrico y
ritmos circadianos entrarán solo cuando exista sensor o fuente comprobable.
