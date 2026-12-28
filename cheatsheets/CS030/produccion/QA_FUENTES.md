# Auditoría POST aprobación v1.1 — CS030

Se cotejó la auditoría independiente de la v1.0 y la resolución de cada hallazgo en la v1.1. Fotogramas autorizados no se modifican. No incluye todavía síntesis ni montaje.

## 1 · CAD: parámetros y geometría

Dimensiones, resta booleana y validación volumen

Fórmulas, APIs y resultado cotejados con FreeCAD y matemáticas independientes; STL es malla no modelo paramétrico.

PASS: preservado byte idéntico.

Fuentes: FreeCAD Documentation, Topological data scripting, Introduction, Geometry/Topology, Boolean operations/Subtraction — https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Topological_data_scripting.md | Gibson, Rosen, Stucker y Khorasani, Additive Manufacturing Technologies, 3.ª ed. (2021), cap. 3 pp. 53–76, resumen editorial consultado; libro completo no disponible sin suscripción — https://link.springer.com/chapter/10.1007/978-3-030-56127-7_3

SHA-256 visual: cff9a23966128ca3fcb0d55ee2c41fe4d27d0a1f827c1c329e089d67c6948081

## 2 · Slicing: del STL al G-code

Capas uniformes, parámetros iniciales, máquina/filamento/vista previa

50 nominales comprobado, ajustes no universales. Boquilla y ancho distintos. No declara G-code ejecutado.

PASS: preservado byte idéntico.

Fuentes: Mismos autores, cap. 6 Material Extrusion pp. 171–201, resumen editorial consultado — https://link.springer.com/chapter/10.1007/978-3-030-56127-7_6 | OrcaSlicer wiki oficial, Line Width, definición métrica, first layer y line types; Arachne varía ancho — https://github.com/OrcaSlicer/OrcaSlicer/wiki/quality_settings_line_width

SHA-256 visual: 7ff72a913fc71475915898aab9f228420a17b1054f856460ff3a09d4f3fb33eb

## 3 · Holguras y tolerancias

Holgura nominal, Cmin y Cmax, radial nominal

C=0,2; Cmin=0; Cmax=0,4 correctos. Tolerancias especificadas no son mediciones.

Cmin=0 no garantiza ajuste libre; considerar forma, temperatura y rugosidad, sin afirmar mediciones reales.

Fuentes: ISO 286-1:2010 y 286-2:2010, alcance/introducción pública. Conceptos de límites y ajustes; no se emplean clases normalizadas — https://www.iso.org/standard/45975.html | OrcaSlicer wiki oficial, Filament Tolerance Calibration, Handy Models / Orca Tolerance Test — https://github.com/OrcaSlicer/OrcaSlicer/wiki/tolerance_calib

SHA-256 visual: 04237270fc23ac483b4c522f19c9fd88e570f1f0700f73bd3ef22226dd497ad0

## 4 · Medición y calibración

Error hipotético, probeta y bucle compensación/medición

8,0−8,2=-0,2; calibrar y volver a medir, explícito sin impresión realizada.

PASS: preservado byte idéntico.

Fuentes: OrcaSlicer wiki oficial, Filament Tolerance Calibration, Handy Models / Orca Tolerance Test — https://github.com/OrcaSlicer/OrcaSlicer/wiki/tolerance_calib | Gibson, Rosen, Stucker y Khorasani, Additive Manufacturing Technologies, 3.ª ed. (2021), cap. 3 pp. 53–76, resumen editorial consultado; libro completo no disponible sin suscripción — https://link.springer.com/chapter/10.1007/978-3-030-56127-7_3

SHA-256 visual: f9ec3d15226796644fcc78ff036d915f680a166abe107e65dedf7a1c7fbcce59

## Limitaciones

No OrcaSlicer ni impresión física.
ISO/Gibson/Sze capítulo completo no consultado donde consta sólo resumen o TOC; evidencia primaria y técnica detallada en las referencias.
