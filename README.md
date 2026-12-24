# Cimentación desde parcela — extensión para IngeTrazo

Genera en [IngeTrazo](https://ingetrazo.com) la cimentación de zapatas
aisladas y vigas de atado o centradoras a partir del contorno de una parcela,
con su armado, mediciones y plano DXF.

**Versión actual: 0.11.1** (constante `VERSION` en `cimentacion_parcela.py`;
se guarda también en cada cimentación creada).

## Contenido del modelo

- **Ejes** numerados (1, 2, 3… en X; A, B, C… en Y), paralelos o
  perpendiculares al lado de parcela elegido, con número de ejes, separación
  al lindero o luces escritas una a una.
- **Zapatas** en cada cruce de ejes dentro de la parcela; las de medianera y
  esquina se desplazan hacia dentro (zapata excéntrica) manteniendo el pilar
  en el eje.
- **Vigas** de atado o centradoras entre zapatas consecutivas del eje,
  centradas o desplazadas, siempre dentro de la parcela.
- **Armado** de zapatas (parrillas inferior y superior, recubrimiento,
  patillas) y de vigas (barras superiores, inferiores y de piel, cercos,
  anclajes y patillas). Ninguna barra sale de la parcela menos el
  recubrimiento.
- **Anclaje y solapes** por el método simplificado de EHE-08 art. 69.5;
  solapes en barras de más de 12 m; despuntes en las mediciones.
- **Placas de anclaje** por tipos (PA-1, PA-2…): medidas, espesor, pernos,
  patilla, resalto y mortero.
- **Cuadro de armado** con notación de planos (EHE-08 / Código Estructural),
  zapatas tipo agrupadas, **despiece** de barras y **mediciones** (hormigón,
  encofrado, excavación, acero por diámetro y cuantía), copiables a Excel o
  CSV.
- **Plano DXF** de planta con parcela, ejes, zapatas, pilares, placas, vigas,
  cotas, rótulos y cuadros.
- **Rótulos y cotas** de IngeTrazo; las distancias entre ejes se cambian
  también editando el texto de una cota.

Cambios en **tiempo real**: el modelo se redibuja al momento y los cambios
seguidos (menos de 4 s entre uno y otro) cuentan como un solo paso de
deshacer. La rueda del ratón no modifica los valores del panel.

## Instalación

1. En IngeTrazo: **Extensiones ▸ Abrir carpeta de complementos**
   (Windows: `%APPDATA%\ingetrazo\plugins\`).
2. Copie `cimentacion_parcela.py` en esa carpeta **con ese nombre** y
   reinicie IngeTrazo.
3. Órdenes en **Extensiones ▸ Cimentación**.

## Historial de versiones

- **0.11.1** — Autoría a nombre de Donas Ingenieros (30 de noviembre de 2026).
- **0.11.0** — Se quitan la red de saneamiento (CTE DB HS 5) y la comprobación
  y dimensionado de zapatas por carga (axil, tensión admisible, «Dimensionar
  elegidas»). Se mantienen ejes, zapatas, vigas, armado con anclaje y solapes
  según EHE-08, placas de anclaje, zapatas tipo, despiece, cuadros, cotas,
  rótulos, mediciones y plano DXF (30 de noviembre de 2026).
- **0.10.0** — Versión incorporada al repositorio (30 de noviembre de 2026).
  Las versiones anteriores no tienen historial registrado.

A partir de esta versión, cada modificación incrementa el número de versión
y añade aquí su descripción.

El modelo es geométrico y de predimensionado: no sustituye al cálculo
estructural de la cimentación (CTE DB SE-C, EHE-08 / Código Estructural).

## Licencia

GPL-3.0-or-later. © 2026 Donas Ingenieros.
