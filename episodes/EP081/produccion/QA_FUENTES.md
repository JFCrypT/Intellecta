# Auditoría POST aprobación v1.1 — EP081

Se cotejó la auditoría independiente de la v1.0 y la resolución de cada hallazgo en la v1.1. Fotogramas autorizados no se modifican. No incluye todavía síntesis ni montaje.

## 1 · Nominal no significa medido

Error dimensional e=Dmed−Dnom

Signo correcto, esquema de calibre y aviso de no medición. Variaciones dependen del proceso.

PASS: preservado byte idéntico.

Fuentes: ISO 286-1:2010 y 286-2:2010, alcance/introducción pública. Conceptos de límites y ajustes; no se emplean clases normalizadas — https://www.iso.org/standard/45975.html | OrcaSlicer wiki oficial, Filament Tolerance Calibration, Handy Models / Orca Tolerance Test — https://github.com/OrcaSlicer/OrcaSlicer/wiki/tolerance_calib

SHA-256 visual: 8270366fd99292390c961253ea8656f91e74fed5e71a8e8024a22cc18d905315

## 2 · Diseñá la holgura

Holgura diametral 8,2−8,0=0,2; radial nominal 0,1

C exacta Decimal 0,2 mm; C/2=0,1 mm solo concéntricos, idealmente cilíndricos. Es holgura de diseño, no tolerancia.

PASS: preservado byte idéntico.

Fuentes: ISO 286-1:2010 y 286-2:2010, alcance/introducción pública. Conceptos de límites y ajustes; no se emplean clases normalizadas — https://www.iso.org/standard/45975.html | OrcaSlicer wiki oficial, Filament Tolerance Calibration, Handy Models / Orca Tolerance Test — https://github.com/OrcaSlicer/OrcaSlicer/wiki/tolerance_calib

SHA-256 visual: 830e1b855c1bdd1af09159092be1bbbd86e87dce4228c98f818f20087407bdd7

## 3 · Considerá la variación

Límites ±0,1; holgura mínima 0, máxima 0,4

Extremos exactos: agujero 8,1–8,3; eje 7,9–8,1; cuatro combinaciones 0,2,0,0,4,0,2 mm. Cmin=0 es contacto nominal en peor caso, no garantiza unión deslizante ni forma/posición.

Cmin=0 explícitamente no garantiza ajuste deslizante; guion explica contacto nominal extremo.

Fuentes: ISO 286-1:2010 y 286-2:2010, alcance/introducción pública. Conceptos de límites y ajustes; no se emplean clases normalizadas — https://www.iso.org/standard/45975.html

SHA-256 visual: 843687d9ad2ae2cddfb8033453cfc03e4888fe17db3cd175b75e94e4833057b6

## 4 · Probá una placa de calibración

Probeta propuesta 8,0/8,2/8,4/8,6 mm para eje 8

Método de probar y medir agujeros y eje apoyado por documentación; cuatro valores son propuesta propia, no el modelo hexagonal oficial ni prueba física.

PASS: preservado byte idéntico.

Fuentes: OrcaSlicer wiki oficial, Filament Tolerance Calibration, Handy Models / Orca Tolerance Test — https://github.com/OrcaSlicer/OrcaSlicer/wiki/tolerance_calib

SHA-256 visual: 960d65f3d30c629730b64fe9ec2e3aea799cb9946e087a5a81efe1a25e04de51

## 5 · Corregí con mediciones reales

Error hipotético 8,0−8,2=−0,2, calibrar compensación XY

Decimal −0,2 exacto; documentación diferencia compensación agujero y contorno, se debe reimprimir/medir. Guion menciona compensación de agujero.

PASS: preservado byte idéntico.

Fuentes: OrcaSlicer wiki oficial, Filament Tolerance Calibration, Handy Models / Orca Tolerance Test — https://github.com/OrcaSlicer/OrcaSlicer/wiki/tolerance_calib

SHA-256 visual: bcddc8ffe5265bee3fb14f1249f4e8adef93138965e66a9ad25a3cf2911268df

## 6 · Cerrá el ciclo de ingeniería

CAD → fabricar → medir → ajustar, no tolerancia universal

Proceso iterativo y dependencia filamento/máquina correctos. Ninguna fabricación, medición o tolerancia real prometida.

PASS: preservado byte idéntico.

Fuentes: Gibson, Rosen, Stucker y Khorasani, Additive Manufacturing Technologies, 3.ª ed. (2021), cap. 3 pp. 53–76, resumen editorial consultado; libro completo no disponible sin suscripción — https://link.springer.com/chapter/10.1007/978-3-030-56127-7_3 | OrcaSlicer wiki oficial, Filament Tolerance Calibration, Handy Models / Orca Tolerance Test — https://github.com/OrcaSlicer/OrcaSlicer/wiki/tolerance_calib

SHA-256 visual: 77cce5536a4e87bb1cc7008c67c3d5bfd3ff651cb0b332ff61116cdf520842cf

## Limitaciones

No OrcaSlicer ni impresión física.
ISO/Gibson/Sze capítulo completo no consultado donde consta sólo resumen o TOC; evidencia primaria y técnica detallada en las referencias.
