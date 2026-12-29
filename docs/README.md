# Documentación — Chizhevsky AI

Índice de la documentación comprobada. El README raíz conserva la visión del
proyecto; aquí vive el estado real del instrumento.

- [Arquitectura](../ARQUITECTURA.md): capas, diagramas y entradas verificadas.
- [Roadmap](../ROADMAP.md): fases en orden y fuera de alcance.
- [TODO](../TODO.md): trabajo vivo y siguiente paso.
- [Seguridad](../SECURITY.md): secretos, servidores y reporte responsable.
- [Instalación](INSTALACION.md): guía existente, pendiente de alinear con las
  entradas reales.
- [Referencias](REFERENCIAS.md): cadena de lectura del proyecto, con fuente y
  qué aporta cada pieza.
- [Biografía](BIOGRAFIA.md): vida de Alexander Leonidovich Chizhevsky con
  los hechos comprobados y los errores populares corregidos.

## Estado real en una frase

Arrancan el paquete, el reporte integrador, el servidor mínimo, el servidor
de salud simulado y el monitor NASA/NOAA con caída a simulación etiquetada.
Las correlaciones históricas precargadas son ilustrativas, no evidencia.

## Fuentes y etiquetas

- `NASA_NOAA_REAL`: medición obtenida de NASA DONKI y NOAA SWPC.
- `NOAA_REAL`: medición obtenida de NOAA.
- `SIMULADO`: valor generado localmente para enseñar o probar la interfaz.
- Dataset ilustrativo: valores precargados sin método reproducible todavía.

Ninguna alerta externa debe nacer de un dato `SIMULADO`.
