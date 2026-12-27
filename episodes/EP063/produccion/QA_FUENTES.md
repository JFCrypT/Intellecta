# EP063: Cuántica y criptografía — v1.0 (preproducción)
Estado: propuesta pendiente de aprobación visual, sin audio ni publicación.

## Fuentes primarias cotejadas
- P. Shor, *Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer*, SIAM J. Comput. 26(5), 1997. https://doi.org/10.1137/S0097539795293172 y https://arxiv.org/abs/quant-ph/9508027. Factorización y logaritmo discreto en tiempo polinómico en longitud de entrada; reducción a periodicidad.
- L. Grover, *A fast quantum mechanical algorithm for database search*, STOC 1996. https://arxiv.org/abs/quant-ph/9605043. O(sqrt(N)) consultas para búsqueda no estructurada; no equivalencia entre consultas y segundos.
- NIST, *Transition to Post-Quantum Cryptography Standards*, IR 8547 (2026), https://csrc.nist.gov/News/2026/transition-to-pqc-standards-nist-ir-8547 . RSA/DH/ECC vulnerables ante computador cuántico criptográficamente relevante. No se afirma fecha, capacidad concreta de dispositivo ni ruptura actual.
- NIST, [FAQ PQC](https://csrc.nist.gov/Projects/post-quantum-cryptography/faqs): sobre Grover y criptografía simétrica, mitigantes prácticos. NIST, [On the practical cost of Grover for AES key recovery](https://csrc.nist.gov/csrc/media/events/2024/fifth-pqc-standardization-conference/documents/papers/on-practical-cost-of-grover.pdf): costo de consulta ideal no contabiliza sobrecostos.
- NIST, [Aprobación FIPS 203/204/205](https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved): establecimiento de claves ML-KEM, firmas ML-DSA y SLH-DSA.

## QA
7 fotogramas 1080x1920, plantilla Intellecta, contacto inspeccionado. Sin logos externos. Ejemplos pequeños: 35=5×7, 2^x mod 7 = 1,2,4,1,2,4; período mínimo 3. Pruebas de exponentes de consultas 2^128=(2^64)^2 y 2^256=(2^128)^2. La gráfica es una escala de exponentes, no de tiempo. Elliptic curve Q=aG es multiplicación escalar; DLP no equivale a factorización. Fórmulas y afirmaciones son originales y didácticas; no ataque operativo, no medición de hardware. Fuente del renderer y manifiesto SHA acompañan la propuesta. Sin síntesis de voz ni producción final.
