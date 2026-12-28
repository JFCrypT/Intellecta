# Auditoría POST aprobación v1.1 — CS031

Se cotejó la auditoría independiente de la v1.0 y la resolución de cada hallazgo en la v1.1. Fotogramas autorizados no se modifican. No incluye todavía síntesis ni montaje.

## 1 · Silicio, dopaje y obleas

σ, dopaje n/p, A oblea 300 mm

Ecuaciones y redondeo correctos. Paso de deriva/temperatura, área ideal vs útil explícitos.

PASS: preservado byte idéntico.

Fuentes: Sze, Li y Ng, Physics of Semiconductor Devices, 4.ª ed., cap. 1 extracto editorial completo; §1.4 y §1.5.2 Resistivity and Hall Effect, fórmula de deriva y conductividad — https://catalogimages.wiley.com/images/db/pdf/9781119429111.excerpt.pdf#page=1 | MIT 6.012, Fonstad, 2009, Lecture 1 diap. 7–13 (dopantes, neutralidad); diap. 18–21 (deriva y conductividad) — https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/a37c73e7fcff4bcb5c5f1177e12d0891_MIT6_012F09_lec01.pdf | Intel Tech101 Explaining Common Chip Terms, Wafers Become Dies / Process Nodes and PDKs / Yield and PPA — https://www.intel.com/content/www/us/en/newsroom/tech101/explaining-common-chip-terms.html

SHA-256 visual: a6fc147b054391ea208f96de7caddcd5524431979c510c753116d8c57d45d109

## 2 · Fabricación por capas

Patrón por capas, metales/vías, yield 90%

Flujo no universal, capa y test/encapsulado; Y se interpreta porcentaje según explicación. 90/100 correcto.

PASS: preservado byte idéntico.

Fuentes: ASML Six crucial steps in semiconductor manufacturing, Deposition/Photoresist coating/Lithography/Etch/Ion implantation/Packaging — https://www.asml.com/en/company/stories/2021/semiconductor-manufacturing-process-steps | ASML How microchips are made, Tiny skyscrapers: capas superpuestas e interconectadas — https://www.asml.com/en/technology/all-about-microchips/how-microchips-are-made | Intel Tech101 Explaining Common Chip Terms, Wafers Become Dies / Process Nodes and PDKs / Yield and PPA — https://www.intel.com/content/www/us/en/newsroom/tech101/explaining-common-chip-terms.html

SHA-256 visual: 28f61843eacbc37c1124224a89fc3a074399d008a760ebfd0f95db0838b19046

## 3 · DUV y EUV: resolución

Rayleigh CD, DUV/EUV/High-NA, nodo distinto

47,18; 13,5; 8,1 nm redondeados correctos; ejercicios no mediciones; fabricante 8 nm nominal separado.

PASS: preservado byte idéntico.

Fuentes: ASML Rayleigh criterion equation, CD, λ, NA, k1; factor depende del proceso — https://www.asml.com/en/technology/lithography-principles/rayleigh-criterion | ASML Lenses & mirrors, Numerical aperture / Immersion lithography / EUV needs mirrors / High NA EUV — https://www.asml.com/en/technology/lithography-principles/lenses-and-mirrors | ASML EUV lithography systems, EXE systems y NXE systems: 8 nm/0,55 y 13 nm/0,33 nominales — https://www.asml.com/en/products/euv-lithography-systems

SHA-256 visual: d5cf7018d32297e0389164dad7a76ba62817fcfb7ea25e9b72ef990f6ffcea6a

## 4 · Arquitecturas MOSFET

Estructuras MOSFET planar, FinFET y GAAFET

Gate superior, tres caras, perímetro con dieléctrico. Nodo generación de proceso. No presenta dirección de corriente ambigua.

PASS: preservado byte idéntico.

Fuentes: Physics of Semiconductor Devices, 4.ª ed.; TOC público §6.2 Basic Device Characteristics p.334, §6.4 Scaling and Short-Channel Effects p.373; contenido específico contrastado MIT/imec abajo — https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/physics-of-semiconductor-devices-4th-edition-p-9781119429111 | imec A view on the logic technology roadmap, FinFETs at the front-end-of-line; estructura 3 caras y canal corto; FEOL/MOL/BEOL — https://www.imec-int.com/en/articles/view-logic-technology-roadmap | imec Entering the nanosheet transistor era, ventaja electrostática gate-all-around y ancho efectivo — https://www.imec-int.com/en/articles/entering-nanosheet-transistor-era-0 | Intel Tech101 Explaining Common Chip Terms, Wafers Become Dies / Process Nodes and PDKs / Yield and PPA — https://www.intel.com/content/www/us/en/newsroom/tech101/explaining-common-chip-terms.html

SHA-256 visual: d0a5abf95abd8144ae28ea9fa6d6763c8c8a53733d37e876caa037833456b13d

## Limitaciones

Datos del fabricante y cálculos nominales; no medición de hardware, fabricación ni proceso propio.
ISO/Gibson/Sze capítulo completo no consultado donde consta sólo resumen o TOC; evidencia primaria y técnica detallada en las referencias.
