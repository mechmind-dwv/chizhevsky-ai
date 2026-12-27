# Contribuir a Chizhevsky AI

Gracias por querer construir aquí. Este proyecto sigue una regla sencilla:
**creamos para aprender y refutar teorías; no compramos ideologías, las
construimos**.

## Antes de empezar

1. Lee `ARQUITECTURA.md`, `TODO.md` y `docs/README.md`.
2. Busca si ya existe un issue parecido.
3. Para cambios grandes, abre primero un issue y explica la intención.
4. Trabaja en una rama propia y abre un pull request pequeño y revisable.
5. No fusiones tu propio pull request sin revisión del mantenedor.

## Reglas del repositorio

### Honestidad de datos

- Todo dato lleva su fuente y su etiqueta: **real**, **simulado** o
  **hipótesis**.
- Nunca presentes datos simulados, estimados o escritos a mano como
  mediciones reales.
- Una correlación no es causalidad. Si afirmas una relación, aporta datos,
  método, controles y forma de refutarla.
- Los resultados negativos también se documentan: refutar una forma concreta
  es construir conocimiento.
- Las métricas de salud del proyecto son experimentales o simuladas y no
  deben usarse para decisiones clínicas.

### Seguridad

- Nunca subas tokens, claves API, contraseñas, `.env`, bases de datos
  personales ni logs con datos sensibles.
- Las credenciales viven en variables de entorno o en el gestor de secretos
  del despliegue.
- Si un secreto aparece en un commit, avisa al mantenedor y rótalo o revócalo:
  borrarlo del árbol no basta porque queda en el historial.
- Solo un dato real etiquetado puede disparar alertas externas. Un dato
  `SIMULADO` nunca envía mensajes por Telegram.

### Código y estructura

- Python con estilo PEP 8 y nombres claros.
- La raíz se mantiene limpia: entradas vivas y documentación principal.
  Utilidades en `scripts/`, pruebas manuales en `tests/manual/` y pruebas
  automáticas en `tests/`.
- No añadas variantes duplicadas tipo `*_fixed`, `*_backup` o parches
  temporales: corrige la pieza viva o explica por qué nace una nueva.
- No borres trabajo con intención sin inventario y aprobación. Lo corrupto,
  duplicado o generado sí puede salir, explicando la evidencia.
- Actualiza la documentación cuando cambie el comportamiento o una ruta.
- El README raíz solo cambia con aprobación expresa del mantenedor.

### Pruebas

Antes de abrir el pull request:

```bash
python -m unittest discover -s tests -v
```

Si añades comportamiento nuevo, añade o actualiza una prueba automática cuando
sea razonable. Las pruebas que levantan servidores, llaman a APIs externas o
dependen de red van en `tests/manual/` y se documenta cómo ejecutarlas.

### Commits y pull requests

- Commits pequeños y descriptivos, preferiblemente con prefijo convencional:
  `fix:`, `feat:`, `docs:`, `chore:`, `test:` o `security:`.
- Un pull request, un propósito. Si crece demasiado, divídelo.
- Describe qué cambia, por qué, cómo se verificó y qué queda pendiente.
- Marca en la plantilla si el cambio usa datos reales, simulados o hipótesis.
- La CI debe estar en verde antes de pedir fusión.

## Proponer una hipótesis o experimento

Incluye:

1. La afirmación exacta que se quiere contrastar.
2. La fuente y el periodo de los datos.
3. La definición previa de variables, retardos y criterios de refutación.
4. Controles y posibles artefactos.
5. Qué resultado haría caer la forma propuesta.

Definir los criterios antes de mirar los resultados protege el experimento de
nuestras propias ganas de tener razón.

## Licencia

Al contribuir aceptas que tu aportación se publique bajo la licencia del
repositorio, indicada en `LICENSE`.
