# Auditoría POST aprobación v1.1 — EP084

Se cotejó la auditoría independiente de la v1.0 y la resolución de cada hallazgo en la v1.1. Fotogramas autorizados no se modifican. No incluye todavía síntesis ni montaje.

## 1 · El transistor controla corriente

nMOS de enriquecimiento, campo de compuerta y canal de inversión

Definición y canal correctos, pero flecha S→D sin identificación junto a «controla corriente» puede representar corriente convencional al revés. NMOS VDS>0: electrones S→D, ID D→S.

Corriente convencional ID marcada D→S, electrones S→D, con VGS>VTH y región lineal 0<VDS<VGS−VTH en ejemplo de nMOS de enriquecimiento. Guion distingue inversión de conducción neta.

Fuentes: Physics of Semiconductor Devices, 4.ª ed.; TOC público §6.2 Basic Device Characteristics p.334, §6.4 Scaling and Short-Channel Effects p.373; contenido específico contrastado MIT/imec abajo — https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/physics-of-semiconductor-devices-4th-edition-p-9781119429111 | MIT 6.004, §3.1 Annotated Slides, MOSFET: compuerta aislada, fuente/drenador y corriente convencional D→S, nMOS — https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c3/c3s1/

SHA-256 visual: fe20d3e4ee228885b44ff445c7e0a2d83eddecd0a9609e72dd96940d8b2f063c

## 2 · MOSFET planar

MOSFET planar: compuerta sobre superficie; efectos de canal corto

Corte transversal perpendicular al canal muestra Si/dieléctrico/gate superior, esquemático. imec explica degradación canal corto al reducir L.

PASS: preservado byte idéntico.

Fuentes: Physics of Semiconductor Devices, 4.ª ed.; TOC público §6.2 Basic Device Characteristics p.334, §6.4 Scaling and Short-Channel Effects p.373; contenido específico contrastado MIT/imec abajo — https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/physics-of-semiconductor-devices-4th-edition-p-9781119429111 | MIT 6.004, §3.1 Annotated Slides, MOSFET: compuerta aislada, fuente/drenador y corriente convencional D→S, nMOS — https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c3/c3s1/ | imec A view on the logic technology roadmap, FinFETs at the front-end-of-line; estructura 3 caras y canal corto; FEOL/MOL/BEOL — https://www.imec-int.com/en/articles/view-logic-technology-roadmap

SHA-256 visual: 6f4f474b98b31d6551a93c016b57f2de52300e7ce59ccd055901b7824a4b084a

## 3 · FinFET: canal en aleta

FinFET: aleta, control de compuerta por tres caras

Sección muestra dieléctrico entre gate y Si en lateral y superior. Comparación electrostática, no resultado de rendimiento.

PASS: preservado byte idéntico.

Fuentes: imec A view on the logic technology roadmap, FinFETs at the front-end-of-line; estructura 3 caras y canal corto; FEOL/MOL/BEOL — https://www.imec-int.com/en/articles/view-logic-technology-roadmap

SHA-256 visual: d8b408568f2313eaa1eeb41f394a5acd4d0b46489084d229699ba35bfe3271ec

## 4 · GAAFET: rodeá el canal

GAAFET nanosheet: gate rodea cada canal paralelo

Sección muestra 3 hojas rodeadas de aislante y gate; distinción entre nanosheet y FinFET correcta. Ancho efectivo por área depende diseño, no comparación cuantitativa.

PASS: preservado byte idéntico.

Fuentes: imec Entering the nanosheet transistor era, ventaja electrostática gate-all-around y ancho efectivo — https://www.imec-int.com/en/articles/entering-nanosheet-transistor-era-0

SHA-256 visual: 652238c516287398192701db707dafe9702c3819e13662f486b4608c64fd19c4

## 5 · Compará las arquitecturas

Comparación planar/Fin/GAA, una/tres/todo el perímetro

Cortes conceptuales no a escala; control electrostático geométrico, no afirmar velocidad/potencia absolutas.

PASS: preservado byte idéntico.

Fuentes: imec A view on the logic technology roadmap, FinFETs at the front-end-of-line; estructura 3 caras y canal corto; FEOL/MOL/BEOL — https://www.imec-int.com/en/articles/view-logic-technology-roadmap | imec Entering the nanosheet transistor era, ventaja electrostática gate-all-around y ancho efectivo — https://www.imec-int.com/en/articles/entering-nanosheet-transistor-era-0

SHA-256 visual: fcdc04f6d6433ab2bfc0835c81847ec7cf1a9f12f7e4f9bb26d3c11606d9ddca

## 6 · ¿Qué significa el nodo de 2 nm?

Nodo de 2 nm no medida física única; pitch/L gate distintos

Intel distingue nombres actuales de dimensiones históricas, pitch compuerta=centro a centro, longitud gate distinta de canal efectivo. El dibujo rotula L gate, no equipara a nodo.

PASS: preservado byte idéntico.

Fuentes: Intel Tech101 Explaining Common Chip Terms, Wafers Become Dies / Process Nodes and PDKs / Yield and PPA — https://www.intel.com/content/www/us/en/newsroom/tech101/explaining-common-chip-terms.html | imec A view on the logic technology roadmap, FinFETs at the front-end-of-line; estructura 3 caras y canal corto; FEOL/MOL/BEOL — https://www.imec-int.com/en/articles/view-logic-technology-roadmap

SHA-256 visual: dcfa519ea5629c9624eafa5225ba2fa4358f6fd1c41c09a4f11c5282df4fe1fc

## Limitaciones

Datos del fabricante y cálculos nominales; no medición de hardware, fabricación ni proceso propio.
ISO/Gibson/Sze capítulo completo no consultado donde consta sólo resumen o TOC; evidencia primaria y técnica detallada en las referencias.
