# Auditoría POST aprobación v1.1 — EP083

Se cotejó la auditoría independiente de la v1.0 y la resolución de cada hallazgo en la v1.1. Fotogramas autorizados no se modifican. No incluye todavía síntesis ni montaje.

## 1 · Imprimir a escala nanométrica

Transferencia de patrón a resist, después revelado

Óptica y máscara dibujadas transmisivas/refractivas, apropiadas para DUV; episodio cubre también EUV posterior (reflectiva).

Rótulo DUV por transmisión; guion distingue óptica reflectiva EUV.

Fuentes: ASML Six crucial steps in semiconductor manufacturing, Deposition/Photoresist coating/Lithography/Etch/Ion implantation/Packaging — https://www.asml.com/en/company/stories/2021/semiconductor-manufacturing-process-steps | ASML Lenses & mirrors, Numerical aperture / Immersion lithography / EUV needs mirrors / High NA EUV — https://www.asml.com/en/technology/lithography-principles/lenses-and-mirrors

SHA-256 visual: 69e012cba68db4cb15b232fd523ba5dbe5fcf08a211b5e515d90e27537382682

## 2 · De la máscara al material

Resist positivo: elimina zonas expuestas, graba película abierta

Dos zonas de exposición coinciden con huecos después de revelado y grabado; leyenda de capas y retiro consistente. No se mezclan revelado y grabado.

PASS: preservado byte idéntico.

Fuentes: ASML Six crucial steps in semiconductor manufacturing, Deposition/Photoresist coating/Lithography/Etch/Ion implantation/Packaging — https://www.asml.com/en/company/stories/2021/semiconductor-manufacturing-process-steps

SHA-256 visual: bd289551ee470df5cba67c20608094a9da96fcab5ab2b62d2daddae41bbb4605

## 3 · DUV: ultravioleta profundo

DUV ArF 193 nm, inmersión, NA hasta 1,35

Fuente oficial ArF 193 nm e inmersión en agua NA 1,35; diagrama conceptual, no diseño óptico.

PASS: preservado byte idéntico.

Fuentes: ASML Light & lasers, Lasers and DUV / ArF / EUV — https://www.asml.com/en/technology/lithography-principles/light-and-lasers | ASML Lenses & mirrors, Numerical aperture / Immersion lithography / EUV needs mirrors / High NA EUV — https://www.asml.com/en/technology/lithography-principles/lenses-and-mirrors

SHA-256 visual: 8c0f34de7faa9ed088fbd9b3a36671d0df15542a9b191740e45b5c439478aac9

## 4 · EUV: ultravioleta extremo

EUV 13,5 nm, máscara/espejos reflectivos, vacío, NA 0,33/0,55

Datos nominales exactos y diferencias NXE/EXE verificadas. Ruta conceptual, no trazado de rayos real.

PASS: preservado byte idéntico.

Fuentes: ASML Light & lasers, Lasers and DUV / ArF / EUV — https://www.asml.com/en/technology/lithography-principles/light-and-lasers | ASML Lenses & mirrors, Numerical aperture / Immersion lithography / EUV needs mirrors / High NA EUV — https://www.asml.com/en/technology/lithography-principles/lenses-and-mirrors | ASML EUV lithography systems, EXE systems y NXE systems: 8 nm/0,55 y 13 nm/0,33 nominales — https://www.asml.com/en/products/euv-lithography-systems

SHA-256 visual: 8f9022354ccd21769fea43074c2597486a10e3200a2e0b1d7384bd222fc65160

## 5 · Resolución: criterio de Rayleigh

CD=k₁λ/NA, ejercicio k₁=0,33, DUV47,18 y EUV13,5

Cálculo independiente 47,17777777777778 y 13,5 nm. No comparación universal de procesos ni medición, misma hipótesis ilustrativa.

PASS: preservado byte idéntico.

Fuentes: ASML Rayleigh criterion equation, CD, λ, NA, k1; factor depende del proceso — https://www.asml.com/en/technology/lithography-principles/rayleigh-criterion | ASML Lenses & mirrors, Numerical aperture / Immersion lithography / EUV needs mirrors / High NA EUV — https://www.asml.com/en/technology/lithography-principles/lenses-and-mirrors

SHA-256 visual: 8e0873b86ea23d27aefdb4292b7b7d1ae327d44b722223df4984f0affc84638a

## 6 · Mayor apertura, menor CD

NA mayor reduce CD: 8,1 nm; ASML High-NA declara 8 nm

13,5×0,33/0,55=8,1; ASML EXE anuncia resolución 8 nm, NXE 13 nm, no equivalencia nodo; distinguidos cálculo y especificación.

PASS: preservado byte idéntico.

Fuentes: ASML Rayleigh criterion equation, CD, λ, NA, k1; factor depende del proceso — https://www.asml.com/en/technology/lithography-principles/rayleigh-criterion | ASML EUV lithography systems, EXE systems y NXE systems: 8 nm/0,55 y 13 nm/0,33 nominales — https://www.asml.com/en/products/euv-lithography-systems

SHA-256 visual: 313b48d6c2eea30a24ab8ba5fb1db66016d058d7eec91ac45c1648bb44bffe36

## Limitaciones

Datos del fabricante y cálculos nominales; no medición de hardware, fabricación ni proceso propio.
ISO/Gibson/Sze capítulo completo no consultado donde consta sólo resumen o TOC; evidencia primaria y técnica detallada en las referencias.
