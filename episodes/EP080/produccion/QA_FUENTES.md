# Auditoría POST aprobación v1.1 — EP080

Se cotejó la auditoría independiente de la v1.0 y la resolución de cada hallazgo en la v1.1. Fotogramas autorizados no se modifican. No incluye todavía síntesis ni montaje.

## 1 · ¿Cómo entiende una pieza la impresora?

Slicer convierte malla a capas, G-code dependiente del perfil

Proceso AM por aporte de material; aquí FFF/MEX y firmware compatible. Esquema didáctico, no salida real OrcaSlicer.

PASS: preservado byte idéntico.

Fuentes: Gibson, Rosen, Stucker y Khorasani, Additive Manufacturing Technologies, 3.ª ed. (2021), cap. 3 pp. 53–76, resumen editorial consultado; libro completo no disponible sin suscripción — https://link.springer.com/chapter/10.1007/978-3-030-56127-7_3 | Mismos autores, cap. 6 Material Extrusion pp. 171–201, resumen editorial consultado — https://link.springer.com/chapter/10.1007/978-3-030-56127-7_6 | ISO/ASTM 52900:2021, resumen público sobre fabricación aditiva; no se consultó norma completa — https://www.iso.org/standard/74514.html | OrcaSlicer wiki oficial, Line Width, definición métrica, first layer y line types; Arachne varía ancho — https://github.com/OrcaSlicer/OrcaSlicer/wiki/quality_settings_line_width

SHA-256 visual: b9de1c98d53f61e95b65afc277e27f0165cd85af3add667af51406e0c51a93b5

## 2 · Importá y orientá la malla

Orientación, soporte, acabado, resistencia entre capas; base 40×30

Orificio vertical pasante en bloque ideal no tiene techo horizontal que puentear. No se promete soporte cero ni resultado de impresión.

PASS: preservado byte idéntico.

Fuentes: Mismos autores, cap. 6 Material Extrusion pp. 171–201, resumen editorial consultado — https://link.springer.com/chapter/10.1007/978-3-030-56127-7_6 | Prusa Knowledge Base, Modeling with 3D printing in mind, orientación y geometría — https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135

SHA-256 visual: 49cac50fde017b53363b6d083bb92c8f2f38d4336f3cf0ff195e67f1253243ab

## 3 · Elegí altura de capa

N=H/h=10/0,2=50 capas nominales

Decimal: 50 exacto bajo hipótesis uniforme incluida primera capa; voz menciona primeras/adaptativas. Diagrama ilustra 10 capas no 50.

PASS: preservado byte idéntico.

Fuentes: Mismos autores, cap. 6 Material Extrusion pp. 171–201, resumen editorial consultado — https://link.springer.com/chapter/10.1007/978-3-030-56127-7_6 | OrcaSlicer wiki oficial, Line Width, definición métrica, first layer y line types; Arachne varía ancho — https://github.com/OrcaSlicer/OrcaSlicer/wiki/quality_settings_line_width

SHA-256 visual: 0535b9e837fab3ff11347160490c388d2371464f0415fd46da5d574340b32a42

## 4 · Paredes y relleno

Boquilla 0,4, línea 0,45 mm, 3 paredes, relleno 20 %

Ancho 112,5 % de boquilla, plausible como ejemplo; tres perímetros interior/exterior visibles, relleno no cruza agujero. No es receta ni trayectoria calculada.

PASS: preservado byte idéntico.

Fuentes: Mismos autores, cap. 6 Material Extrusion pp. 171–201, resumen editorial consultado — https://link.springer.com/chapter/10.1007/978-3-030-56127-7_6 | OrcaSlicer wiki oficial, Line Width, definición métrica, first layer y line types; Arachne varía ancho — https://github.com/OrcaSlicer/OrcaSlicer/wiki/quality_settings_line_width

SHA-256 visual: 61657f1ba7aedfc1e0ff51fc9fc48ae955c59d2943447c7356c019245919116c

## 5 · Revisá la vista previa

Revisar trayectorias, huecos, soportes y métricas del perfil

Dibujo identificado como esquema; no se ejecutó slicer, no declara tiempos o cantidades reales.

PASS: preservado byte idéntico.

Fuentes: Gibson, Rosen, Stucker y Khorasani, Additive Manufacturing Technologies, 3.ª ed. (2021), cap. 3 pp. 53–76, resumen editorial consultado; libro completo no disponible sin suscripción — https://link.springer.com/chapter/10.1007/978-3-030-56127-7_3 | OrcaSlicer wiki oficial, Line Width, definición métrica, first layer y line types; Arachne varía ancho — https://github.com/OrcaSlicer/OrcaSlicer/wiki/quality_settings_line_width

SHA-256 visual: 7e04bc890ba385abbe7370811423a2e97623b79acbeea8b692dc3bc3a2c8f92a

## 6 · Exportá instrucciones de fabricación

G21 mm; G90 XYZ abs; M83 E relativo; G1 lineal/extrusión

Sintaxis coherente para Marlin: primera posición (10,10,0,2), luego X30 Y10 E0,70, avance 900. No es archivo listo: temperatura/homing/calibración omitidos deliberadamente.

PASS: preservado byte idéntico.

Fuentes: Marlin, G0-G1 Linear Move, Description/Notes; G21, G90 y M83 referencias enlazadas — https://marlinfw.org/docs/gcode/G000-G001.html

SHA-256 visual: 20fbcc7529aaa3f1648794d09cf7a1dcc717e571fdbb1aa58ae4733cfcc61940

## Limitaciones

No OrcaSlicer ni impresión física.
ISO/Gibson/Sze capítulo completo no consultado donde consta sólo resumen o TOC; evidencia primaria y técnica detallada en las referencias.
