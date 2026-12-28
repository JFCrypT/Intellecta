# Auditoría POST aprobación v1.1 — EP079

Se cotejó la auditoría independiente de la v1.0 y la resolución de cada hallazgo en la v1.1. Fotogramas autorizados no se modifican. No incluye todavía síntesis ni montaje.

## 1 · De una idea a una pieza

CAD, IA propone código y se valida

Flujo requisitos→código→FreeCAD→validación es correcto. No todo CAD usa restricciones editables; este ejemplo sí usa parámetros en código.

Definición limita relaciones editables al CAD paramétrico; voz distingue CAD general y script paramétrico.

Fuentes: Gibson, Rosen, Stucker y Khorasani, Additive Manufacturing Technologies, 3.ª ed. (2021), cap. 3 pp. 53–76, resumen editorial consultado; libro completo no disponible sin suscripción — https://link.springer.com/chapter/10.1007/978-3-030-56127-7_3 | FreeCAD Documentation, Topological data scripting, Introduction, Geometry/Topology, Boolean operations/Subtraction — https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Topological_data_scripting.md

SHA-256 visual: 2346b0461ef984fd97624e9839929620c672b8b77a605cc06c233cf52f018621

## 2 · Definí los parámetros

Bloque 40×30×10 mm, agujero central pasante D=8

Modelo construido en FreeCAD 1.0 independiente, cilindro centrado y caja 40×30×10; centro vacío y punto exterior al agujero dentro del sólido.

PASS: preservado byte idéntico.

Fuentes: FreeCAD Documentation, Topological data scripting, Introduction, Geometry/Topology, Boolean operations/Subtraction — https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Topological_data_scripting.md | Gibson, Rosen, Stucker y Khorasani, Additive Manufacturing Technologies, 3.ª ed. (2021), cap. 3 pp. 53–76, resumen editorial consultado; libro completo no disponible sin suscripción — https://link.springer.com/chapter/10.1007/978-3-030-56127-7_3

SHA-256 visual: 2e2a30e27ec8c7f46b7b633dcc52e75e107c41166709accd5e03cd302c002fdb

## 3 · Código paramétrico en Python

Part.makeBox/makeCylinder desde consola o macro

Código visual leído completo: import FreeCAD as App, Part; centro Vector(L/2,W/2,0), cilindro de radio D/2 altura H; API ejecutada.

PASS: preservado byte idéntico.

Fuentes: FreeCAD Documentation, Topological data scripting, Introduction, Geometry/Topology, Boolean operations/Subtraction — https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Topological_data_scripting.md

SHA-256 visual: ee2c164a19420c207f12dba3a0bdbfbed10dac1348f63377ead3d552e22ca9f9

## 4 · Restá el cilindro al bloque

Diferencia booleana, V=LWH−π(D/2)²H

FreeCAD y volumen analítico coinciden 11497,345175425633 mm³, forma válida, agujero pasante.

PASS: preservado byte idéntico.

Fuentes: FreeCAD Documentation, Topological data scripting, Introduction, Geometry/Topology, Boolean operations/Subtraction — https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Topological_data_scripting.md

SHA-256 visual: 72f624849f28d1332849c64fb83e5539e10398d76e112b6244527c5c61874a3a

## 5 · Verificá antes de exportar

Validar un sólido y exportar STL

isValid, len(Solids)==1, volumen, Part.show y exportStl ejecutados independientemente en temporal; STL no garantiza imprimibilidad, sin unidad explícita. Solo kernel/modelo, no producción.

PASS: preservado byte idéntico.

Fuentes: FreeCAD Documentation, Topological data scripting, Introduction, Geometry/Topology, Boolean operations/Subtraction — https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Topological_data_scripting.md | Gibson, Rosen, Stucker y Khorasani, Additive Manufacturing Technologies, 3.ª ed. (2021), cap. 3 pp. 53–76, resumen editorial consultado; libro completo no disponible sin suscripción — https://link.springer.com/chapter/10.1007/978-3-030-56127-7_3

SHA-256 visual: b1829c79babccf6cdd9f4e02970c49d835291b639f4d42cd351d70b7081a21be

## 6 · Cambiá una medida y regenerá

Regeneración D=10 mm

Volumen exacto 11214,601836602551 mm³ comprobado. Es código parametrizado y se regenera al reejecutarlo, no árbol paramétrico persistente/actualización automática.

Aplicación y voz explicitan parámetros del script, reejecución y ausencia de objeto paramétrico persistente/autoactualizable.

Fuentes: FreeCAD Documentation, Topological data scripting, Introduction, Geometry/Topology, Boolean operations/Subtraction — https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Topological_data_scripting.md

SHA-256 visual: 48e9c18243da7aed1ba18c4f923865c140c0e9a248f0de7f6319366be09032ee

## Limitaciones

No OrcaSlicer ni impresión física.
ISO/Gibson/Sze capítulo completo no consultado donde consta sólo resumen o TOC; evidencia primaria y técnica detallada en las referencias.
