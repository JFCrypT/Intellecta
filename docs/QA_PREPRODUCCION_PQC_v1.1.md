# Ciclo de criptografía poscuántica v1.1 — preproducción
19 imágenes (15 escenas de tres videos y cuatro fichas), pendiente aprobación visual. No audio ni publicaciones.
## Fuentes primarias comprobadas
- NIST FIPS 203 (2024), https://csrc.nist.gov/pubs/fips/203/final; texto https://nvlpubs.nist.gov/nistpubs/fips/NIST.FIPS.203.pdf, §§4, 5, 6, 7; tablas 2 y 3, p.39: Module-LWE, módulo q=3329 y anillo de grado 256, interfaz KeyGen/Encaps/Decaps, rechazo implícito, tamaños de las tres variantes.
- NIST FIPS 204 (2024), https://csrc.nist.gov/pubs/fips/204/final; texto https://nvlpubs.nist.gov/nistpubs/fips/NIST.FIPS.204.pdf, tabla 2 p.16, algoritmos ML-DSA.Sign_internal y Verify_internal: compromiso w=Ay, parte alta w1, desafío derivado del hash de μ y w1, respuesta z=y+c s1, rechazo, pistas y verificación. Module-SIS se ilustra con una relación modular corta, no se reproduce la implementación.
- NIST FIPS 205 (2024), https://csrc.nist.gov/pubs/fips/205/final; texto https://nvlpubs.nist.gov/nistpubs/fips/NIST.FIPS.205.pdf, §§6–10, tabla 2: FORS, WOTS+, XMSS e hipertree. Variantes SHA2-128s (32 B pk, 7856 B firma), SHA2-128f (32 B pk, 17088 B firma). El árbol Merkle de cuatro hojas es conceptual; no sustituye funciones hash direccionadas del estándar.
- NIST https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved/ y https://csrc.nist.gov/glossary/term/key_encapsulation_mechanism: diferencia establecimiento de clave y firma. No se afirma seguridad absoluta ni se equiparan categorías de seguridad por tamaños.
- NIST IR 8547 (octubre 2026), https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf: migración a estándares poscuánticos.
## QA
- Identidad modular t=A s+e para 500 matrices/vectores enteros de ejemplo. No es prueba de seguridad ni implementación del anillo real.
- Ejemplo escalar t=(5*3+1) mod17=16. explícitamente no seguro.
- Árbol SHA256 con cuatro hojas, reconstrucción exacta de raíz por camino y cambio de hoja produce raíz distinta.
- Comparación de tamaños de pk/dk/c/secreto/firma con tablas oficiales. Valores en bytes, no bits.
- 15/15 escenas con cambios de contenido verificables; 4/4 placas con ajuste de texto validado. Mosaico inspeccionado. Se corrigieron tamaño del ejemplo de retícula, notación de desafío y glifo faltante de concatenación.
- La seguridad criptográfica es condicional, requiere aleatoriedad, implementación correcta, autenticación y protección de claves. No se implementaron FIPS ni se efectuaron benchmarks.

## Revisión v1.1
- Solicitada por José: notación de clave con k como subíndice (e_k, d_k, p_k, s_k). Los FIPS utilizan identificadores ek, dk, pk, sk; aquí son alias didácticos, no identificadores nuevos de los estándares. Fórmulas/diagramas usan subíndices LaTeX reales, texto usa guion bajo. K_sesion, PK_FORS, PK_root ya tenían subíndices y permanecen sin modificar. CS025 #1 aclara la correspondencia.
- 10 placas cambiadas: EP064 1,3,4; EP065 1,4; EP066 1; CS025 1–4. 9/19 imágenes pixel/sha idénticas a v1.0: EP064 2,5; EP065 2,3,5; EP066 2,3,4,5. No se cambiaron cifras, guiones de voz, conceptos o resto del contenido. Revisión visual de las diez correcciones sin solapamiento. QA numérica idéntica y manifest de SHA de las 19 imágenes.
