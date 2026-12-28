# Auditoría POST aprobación v1.1 — EP082

Se cotejó la auditoría independiente de la v1.0 y la resolución de cada hallazgo en la v1.1. Fotogramas autorizados no se modifican. No incluye todavía síntesis ni montaje.

## 1 · ¿Por qué se usa silicio?

Conductividad σ=q(nμn+pμp), deriva opuesta de portadores

Sze §1.5.2 fórmula exacta. Electrones se desplazan contra E, huecos a favor; contribuciones de corriente convencional suman. Voz limita campo bajo, q magnitud positiva.

PASS: preservado byte idéntico.

Fuentes: Sze, Li y Ng, Physics of Semiconductor Devices, 4.ª ed., cap. 1 extracto editorial completo; §1.4 y §1.5.2 Resistivity and Hall Effect, fórmula de deriva y conductividad — https://catalogimages.wiley.com/images/db/pdf/9781119429111.excerpt.pdf#page=1 | MIT 6.012, Fonstad, 2009, Lecture 1 diap. 7–13 (dopantes, neutralidad); diap. 18–21 (deriva y conductividad) — https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/a37c73e7fcff4bcb5c5f1177e12d0891_MIT6_012F09_lec01.pdf

SHA-256 visual: 2ce7c8802d5ace2b51c9dfc0d0600ca23e59063b187be319c02260ebed600e02

## 2 · Dopaje: tipos n y p

Fósforo donador/boro aceptor; mayoritarios n/p y neutralidad

MIT diap.7–13 y Sze §1.4: donadores positivos ionizados / electrones; aceptores negativos / huecos. Neutralidad en región homogénea, no se niegan zonas de carga espacial.

PASS: preservado byte idéntico.

Fuentes: Sze, Li y Ng, Physics of Semiconductor Devices, 4.ª ed., cap. 1 extracto editorial completo; §1.4 y §1.5.2 Resistivity and Hall Effect, fórmula de deriva y conductividad — https://catalogimages.wiley.com/images/db/pdf/9781119429111.excerpt.pdf#page=1 | MIT 6.012, Fonstad, 2009, Lecture 1 diap. 7–13 (dopantes, neutralidad); diap. 18–21 (deriva y conductividad) — https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/a37c73e7fcff4bcb5c5f1177e12d0891_MIT6_012F09_lec01.pdf

SHA-256 visual: 97e54466aa884f07f46809dcdce9304988cfe30b1914b9c4ec6469e9ed2f20e2

## 3 · Del cristal a la oblea

Oblea monocristalina de D=300 mm, área π150²≈70686 mm²

Área independiente 70685,83470577035 mm², redondeo correcto; Intel 300 mm en lógica contemporánea. Definición universal de oblea no debe excluir sustratos policristalinos u otros.

Definición y voz acotan oblea monocristalina a CMOS de silicio típico, sin universalizar.

Fuentes: Intel Tech101 Explaining Common Chip Terms, Wafers Become Dies / Process Nodes and PDKs / Yield and PPA — https://www.intel.com/content/www/us/en/newsroom/tech101/explaining-common-chip-terms.html | ASML Six crucial steps in semiconductor manufacturing, Deposition/Photoresist coating/Lithography/Etch/Ion implantation/Packaging — https://www.asml.com/en/company/stories/2021/semiconductor-manufacturing-process-steps

SHA-256 visual: afdb6e78f8a060fa59e9d725d19e5a0f65306c3f7642d2119d9b70ff61e50a51

## 4 · Construí patrones por capas

Películas, fotoresist/litografía, grabado/implantación y repetición

Secuencia simplificada correcta, alternativas y muchos pasos explícitos. No receta universal ni proceso fabricado.

PASS: preservado byte idéntico.

Fuentes: ASML Six crucial steps in semiconductor manufacturing, Deposition/Photoresist coating/Lithography/Etch/Ion implantation/Packaging — https://www.asml.com/en/company/stories/2021/semiconductor-manufacturing-process-steps | ASML How microchips are made, Tiny skyscrapers: capas superpuestas e interconectadas — https://www.asml.com/en/technology/all-about-microchips/how-microchips-are-made

SHA-256 visual: 523e36d0f862051d157fc6fec6a13dfa4f562b4375d47e7a11e4946b53ce5f01

## 5 · Conectá los transistores

Niveles metálicos, aislantes y vías conectan dispositivos

Diagrama BEOL muestra vías conectando metales; bloques inferiores no son transistores/contactos detallados. Guion dice reconocerlos, más de lo que el dibujo muestra.

Panel rotulado corte BEOL simplificado; contactos a dispositivos no detallados, narración coherente.

Fuentes: ASML How microchips are made, Tiny skyscrapers: capas superpuestas e interconectadas — https://www.asml.com/en/technology/all-about-microchips/how-microchips-are-made | imec A view on the logic technology roadmap, FinFETs at the front-end-of-line; estructura 3 caras y canal corto; FEOL/MOL/BEOL — https://www.imec-int.com/en/articles/view-logic-technology-roadmap | Intel Tech101 Explaining Common Chip Terms, Wafers Become Dies / Process Nodes and PDKs / Yield and PPA — https://www.intel.com/content/www/us/en/newsroom/tech101/explaining-common-chip-terms.html

SHA-256 visual: b62ef093b134de38c0118bb50a63a05342696eb5e4d1e106405a62cc38f777a0

## 6 · De la oblea al encapsulado

Test, separación, encapsulado, rendimiento Y=90/100×100%

90/100=90 %, denominador definido por etapa; cuadrícula visual 10×10 y 10 amber; valor hipotético, no benchmark fab.

PASS: preservado byte idéntico.

Fuentes: Intel Tech101 Explaining Common Chip Terms, Wafers Become Dies / Process Nodes and PDKs / Yield and PPA — https://www.intel.com/content/www/us/en/newsroom/tech101/explaining-common-chip-terms.html | ASML Six crucial steps in semiconductor manufacturing, Deposition/Photoresist coating/Lithography/Etch/Ion implantation/Packaging — https://www.asml.com/en/company/stories/2021/semiconductor-manufacturing-process-steps

SHA-256 visual: dc47ecfa1469504da3419b5ee471b588364607c7336ccd7145521bdb6eb89c4e

## Limitaciones

Datos del fabricante y cálculos nominales; no medición de hardware, fabricación ni proceso propio.
ISO/Gibson/Sze capítulo completo no consultado donde consta sólo resumen o TOC; evidencia primaria y técnica detallada en las referencias.
