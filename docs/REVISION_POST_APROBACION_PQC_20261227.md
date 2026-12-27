# Auditoría técnica independiente posterior a aprobación — PQC v1.1
27/12/2026. Alcance: EP064, EP065, EP066 y CS025 (15 escenas + 4 láminas), versiones aprobadas. **PASS por los cuatro IDs, sin discrepancias materiales que exijan nueva aprobación.** Se inspeccionó fuente, storyboard, guiones, 19 PNG (mosaico 10 revisados y 9 individuales restantes), fórmulas, unidades y manifest. 19/19 SHA exactos. No es validación CAVP/CMVP ni certificación de seguridad, ni QA audiovisual final. No se generó voz ni se publicó.

## Fuentes primarias corroboradas
1. [FIPS 203 final](https://nvlpubs.nist.gov/nistpubs/fips/NIST.FIPS.203.pdf), §§3.1–3.3, 4.3, 6–8; fig.1 p.12, §3.2 pp.13–15, tabla 1 p.15, algs.16–18 pp.32–34 y 19–21 pp.35–38, tablas 2–3 p.39. Consultadas secciones/algoritmos en texto del PDF.
2. [FIPS 204 final](https://nvlpubs.nist.gov/nistpubs/fips/NIST.FIPS.204.pdf), tabla 1 p.15, tabla 2 p.16, §5 pp.17–22 (interfaces externas), §6.2 alg.7 p.25 (compromiso, hash, desafío, respuesta, rechazo, pistas); §6.3/alg.8 pp.25–27 (verificación). Se cotejó además directamente el texto extraído del PDF oficial de alg.7.
3. [FIPS 205 final](https://nvlpubs.nist.gov/nistpubs/fips/NIST.FIPS.205.pdf), §§5–8 (WOTS+, XMSS, hipertree, FORS); §9 pp.34–36 (algs.18–20, estructura de las claves, firma y verificación), §10 (interfaces externas y contexto), §11 tabla 2 p.43. Alg.19 genera R, digest y concatena firmas; alg.20 valida longitud y verifica.
4. [NIST SP 800-227 final, recomendaciones KEM](https://csrc.nist.gov/pubs/sp/800/227/final); FIPS 203 §3.1 y §3.3 remiten a condiciones de establecimiento seguro y uso de KDF aprobada si necesaria. Autenticación y confirmación deben formar parte del protocolo; KEM por sí solo no autentica pares.
5. [Evaluating the security of CRYSTALS-Dilithium, ePrint 2023/1968, pp.3–4, 15–17](https://eprint.iacr.org/2023/1968.pdf): MLWE, MSIS y SelfTargetMSIS se distinguen; las relaciones modulares cortas describen MSIS, no la prueba completa de seguridad. Las piezas dicen «relacionados con», no afirman reducción exclusiva ni seguridad incondicional.
6. [NIST IR 8547, final, octubre 2026](https://csrc.nist.gov/pubs/ir/8547/final), texto del PDF pp.12, 15, 20, 27 de visor (actualizaciones de bibliotecas, protocolos y PKI, priorización por riesgo). [NIST NCCoE FAQ migración](https://pages.nist.gov/nccoe-migration-post-quantum-cryptography/FAQ/) (inventario y agilidad). No se añaden fechas o mandatos federales al contenido.

## EP064 — ML-KEM (PASS)
| Escena | Verificación independiente |
|---|---|
| 01 | KEM no transporta el secreto directamente ni cifra mensajes de aplicación; el receptor genera el par con KeyGen. FIPS 203 §3.1 fig.1 y alg.19 p.35 indican ek público y dk privado. Alias e_k,d_k correctos (no son nombres de API; el estándar usa ek,dk en texto y pseudocódigo). Kyber es origen, no equivalencia bit a bit, cf. apéndice C. |
| 02 | §3.2 y §4.3: LWE son ecuaciones ruidosas y MLWE reemplaza vector de escalares por módulo de polinomios. R_q = Z_q[X]/(X^256+1), q=3329, n=256, k=2/3/4 según tabla 2. t=A s+e es relación algebraica (no implementación NTT). El ejemplo usa 17 y expone s,e deliberadamente, no seguridad. (5*3+1) mod17=16. |
| 03 | §7.2, alg.20 p.37 devuelve explícitamente (K,c), K de 32 B; la fórmula respeta ese orden (la notación de proceso §3.2 ecuación 3.2 muestra orden inverso, pero interfaz normativa alg.20 y alg.17 son (K,c)). Encaps necesita ek verificada y aleatoriedad fresca interna. Solo se transmite el ciphertext en ese paso (la clave encapsulación se distribuyó antes). |
| 04 | §7.3 alg.21 p.38 y §6.3 alg.18 p.34: Decaps(dk,c) no necesita azar nuevo. Correctitud condicionada: K'=K con probabilidad abrumadora; tabla 1 de fallos 2^-138.8, 2^-164.8, 2^-174.8 para 512/768/1024. Guion dice explícitamente la diminuta excepción. Entradas que pasan chequeos de tipo/longitud, pero cuya reencapsulación no coincide, seleccionan valor sustituto J(z||c) sin indicar el rechazo (flag privado); no significa aceptar indistintamente cualquier largo. La narración limita a longitud válida. |
| 05 | FIPS 203 §3.3 p.16 contempla uso directo bajo condiciones o derivación aprobada cuando el protocolo la requiera. Diagrama KDF y AEAD es aplicación de protocolo, no mandato universal del FIPS. AES-GCM es ejemplo, elipsis representa entradas adicionales como nonce y AAD; no receta de implementación. KEM no prueba identidad; autenticar claves/partes según protocolo. |

## EP065 — ML-DSA (PASS)
| Escena | Verificación independiente |
|---|---|
| 01 | Firma no cifra; verifica integridad y autenticidad ligada a clave pública de confianza. FIPS 204 §§5–6: KeyGen, Sign y Verify. p_k, s_k son alias de pk,sk; interfaces reales admiten contexto y variantes determinista/hedged (el esquema omite esos argumentos, no pretende ser API literal). Dilithium es origen (apéndice D), no equivalencia literal. |
| 02 | MSIS busca vector no nulo de norma pequeña que cumpla Az=0 en R_q; MLWE son ecuaciones con ruido. La figura 2D no pretende representar ni resolver MSIS real, que usa módulos de polinomios. ePrint 2023/1968 pp.3–4 distingue también SelfTargetMSIS. Correcto que el guion los describe como problemas relacionados, no reducción completa ni equivalencia. |
| 03 | FIPS 204 alg.7 p.25: μ = H(tr||M',64), tr hash de pk; y=ExpandMask, w=Ay (en implementación NTT), w1=HighBits(w), c_tilde=H(μ||w1Encode(w1),λ/4), c=SampleInBall(c_tilde), z=y+c s1; cotas de z y r0, luego t0 y peso de pistas. Gráfica etiqueta «DESAFÍO (ESQUEMA)» y H(μ,w1) abreviado, omite codificación y longitud de hash sin falsear el proceso. Máscara pseudorrandom, modo determinista/hedged: «aleatorio» se interpreta como vector de enmascaramiento derivado, no exige aleatoriedad física en cada firma ni transmite y. |
| 04 | Alg.8, §6.3 pp.25–27: verifica longitudes, decodifica firma y pistas, deriva matriz y μ, reconstruye w1' con UseHint, recalcula c_tilde', comprueba cotas y desafío; devuelve booleano. Representación 0/1 es didáctica. No recuperación de sk. |
| 05 | Tabla 2 oficial p.16: ML-DSA-44 pk=1312 B, sk=2560 B, firma=2420 B. «Clave privada expandida» correcto: cabe guardar semilla de 32 B (mismo p.16), no es afirmación de tamaño mínimo obligatorio de almacenamiento. Firmware/documentos son aplicaciones válidas con clave certificada/confiable. |

## EP066 — SLH-DSA (PASS)
| Escena | Verificación independiente |
|---|---|
| 01 | FIPS 205 §9: esquema hash stateless derivado de SPHINCS+, SK contiene semillas, PRF y PK, no contador persistente por firma. No se equipara hash con firma; dibujo introduce hash seguido de operación Sign con sk; no es algoritmo de prehash literal (contexto/hash direccionado en §9-10). Firma requiere clave privada. |
| 02 | §§6–7: XMSS usa árbol Merkle en el que las hojas representan claves WOTS+ y nodos hash; R=H(H(L0||L1)||H(L2||L3)) correcto esquema abstracto, explícitamente distingue funciones hash direccionadas de FIPS. Raíz es compromiso criptográfico condicional, no garantiza autenticidad si no se obtiene de una fuente confiable. |
| 03 | §6 XMSS, reconstrucción de raíces: camino de hoja 0 requiere hermanos L1 y N23, orden izquierdo/derecho importa. H(H(L0||L1)||N23) coincide con raíz. La validación implica compararla con raíz conocida; siguiente escena y CS025 dejan explícita necesidad de PK confiable. |
| 04 | §8 FORS firma digest; §7 hipertree de d XMSS y WOTS+ autentica PK_FORS (la clave FORS reconstruida a partir de firma y digest). §9 alg.19 p.35 firma R||SIG_FORS||SIG_HT. R_rand es randomizador, no un secreto adicional; también puede generarse determinísticamente. Alg.20 p.36 valida firma sobre PK_FORS y raíz PK.root (PK incluye PK.seed además de raíz). Diagrama se declara conceptual y no atribuye la raíz completa a un hash plano. |
| 05 | Tabla 2 p.43: SHA2-128s, h=63,d=7,a=12,k=14,n=16; SHA2-128f, h=66,d=22,a=6,k=33,n=16. Ambos pk=32 B; firmas 7856 B y 17088 B, respectivamente. s/f son designaciones de diseño para menor tamaño/mayor rapidez de firma, no benchmarks ni garantía de tiempo universal. |

## CS025 (PASS)
| Lámina | Verificación independiente |
|---|---|
| 01 | FIPS 203/204/205 final y anuncio NIST 13/08/2024 distinguen KEM de firma, retículas vs hash. Notación e_k,d_k,p_k,s_k declarada alias de ek,dk,pk,sk. FIPS205 denota PK,SK en mayúsculas y sus componentes PK.seed/PK.root; la analogía minúscula es didáctica, no nueva variable normativa. «Diseñados para resistir ataques conocidos», no seguridad absoluta. |
| 02 | FIPS203 tabla 3 p.39 coincide los cuatro valores de las tres variantes (512:800/1632/768/32; 768:1184/2400/1088/32; 1024:1568/3168/1568/32 B). No confunde los nombres 512,768,1024 con bits de seguridad ni identifica c como mensaje cifrado de aplicación. |
| 03 | FIPS204 tabla 2 p.16, ML-DSA pk 1312/1952/2592, firmas 2420/3309/4627 B. FIPS205 tabla 2 p.43: pk 32 B, 7856/17088 B para SHA2-128s/f. Sin equiparar categorías por tamaño. |
| 04 | KEM→KDF→AEAD es esquema de protocolo; firma Verify requiere autenticación de PK y protección de SK (no reemplaza cifrado). IR8547 final y NCCoE respaldan inventario, pruebas y migración ágil por riesgo y compatibilidad. Costos tamaño/latencia/memoria/interoperabilidad son criterios, no mediciones. Ningún algoritmo evita canales laterales ni fallos de implementación. |

## Comprobaciones numéricas independientes (Python estándar)
- 19/19 PNG SHA-256 idénticos a manifest v1.1.
- 250 identidades matriciales t-A s ≡ e mod3329 con RNG de semilla 8415; ejemplo escalar 16. No afirma seguridad ni simula la implementación polinómica.
- FIPS 203 algs.19–21: ek=384k+32; dk=768k+96; c=32(du*k+dv); K=32. Sustitución k,du,dv de tabla2 reproduce 800/1632/768/32;1184/2400/1088/32;1568/3168/1568/32.
- FIPS204 algs.6–8, q con 23 bits, d=13; pk=32+32*k*10; sk=32+32+64+32*((l+k)*bitlen(2η)+13k); firma=λ/4+l*32*(1+bitlen(γ1-1))+ω+k. Con (k,l,η,log2γ1,ω,λ): (4,4,2,17,80,128), (6,5,4,19,55,192), (8,7,2,19,75,256) se obtienen pk/sk/firma 1312/2560/2420;1952/4032/3309;2592/4896/4627 B.
- FIPS205 alg20: firma=n*(1+k*(1+a)+h+d*len_WOTS), len_WOTS=35 para n=16 y w=16. s:16*(1+14*13+63+7*35)=7856; f:16*(1+33*7+66+22*35)=17088. PK=2n=32 B.
- Merkle SHA256 independiente, hojas H(bytes(i+17)), i=0,...,3. Raíz 5a3f0bb9681e10d4f784b354604716a002abfb3572b49227a308ac9761d30878; reconstrucción por camino de L0 coincide, inversión de L0 y L1 modifica raíz. Modelo abstracto, no implementación FIPS 205.

**Resultado:** todas las cifras y conceptos del material aprobado son correctos dentro del alcance didáctico. Los detalles adicionales aquí consignados (contexto, codificaciones, rechazo interno, SelfTargetMSIS, dependencia de raíz/PK confiable, KDF condicional) son precisiones de auditoría, pues el contenido ya establece que son diagramas conceptuales y no esquemas de implementación. No se detectó modificación material requerida; puede continuarse producción secuencial respetando QA audiovisual y publicación espejo.
