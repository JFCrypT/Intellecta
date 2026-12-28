# Auditoría independiente previa a aprobación — ciclos 07 y 09
Observados los 38 PNG v1.0 mediante montajes de todos los IDs, lectura de textos y verificación de fórmulas/código/guiones. Hashes y bytes 38/38 iguales a manifiestos originales. No se editó ningún original.
**DICTAMEN: requiere correcciones previas.** {'PASS': 22, 'MATIZ': 10, 'CORRECCION_MATERIAL': 6}

## Evidencia por fotograma/placa

### EP088 / 01 — MATIZ
- Afirmación y elemento visual: RAG recupera evidencia antes de generar, sin reentrenar para añadir documentos.
- Fuente: Lewis et al. (NeurIPS 2020), Fig. 1, §2, §2.1: https://arxiv.org/pdf/2005.11401#page=2
- Evidencia: Lewis Fig.1 y §§2–2.1: recuperación no paramétrica condiciona generación; variantes token/sequence. No toda información recuperada acredita verdad. Pregunta de ejemplo confunde límite térmico con alarma en escena 2.
- Propuesta: Definición: «RAG recupera información externa para condicionar la generación de una respuesta». Pregunta: «¿Cuál es el umbral de alarma térmica?». Conservar aplicación de actualización de índice sin reentrenamiento.
- Archivo: EP088_v1.0_01.png; SHA256 80a7cbe90bb1c940a6c2d01559f7bc25d88946e7e1b6810d6b600c81d7c1eefd.

### EP088 / 02 — MATIZ
- Afirmación y elemento visual: Chunk, ventana L=100, solapamiento O=20, paso s=L−O=80; tres fragmentos.
- Fuente: Lewis et al. (NeurIPS 2020), Fig. 1, §2, §2.1: https://arxiv.org/pdf/2005.11401#page=2; Karpukhin et al. (EMNLP 2020), §3 (dual encoder, Eq.1, MIPS): https://arxiv.org/pdf/2004.04906
- Evidencia: Ventanas de tokens con solapamiento constante: paso 80 calculado. Es solo estrategia de fragmentación ilustrativa (DPR divide documentos en pasajes). D1 en PNG dice límite de alarma 35 °C; no equivale a límite físico absoluto.
- Propuesta: Mantener fórmula; cambiar D1 a «Umbral de alarma térmica: 35 °C» y propagar terminología a todas las menciones. Identificar L y O enteros con 0≤O<L, ya en CS033.
- Archivo: EP088_v1.0_02.png; SHA256 5c3ab8e771d1f9827730ec91729266e1be53e70e4073d1211d7c150a5350741c.

### EP088 / 03 — PASS
- Afirmación y elemento visual: e=fθ(x)∈R^d; encoder y vectores [2,1,0], [1,0,2], [0,0,1] manuales.
- Fuente: Karpukhin et al. (EMNLP 2020), §3 (dual encoder, Eq.1, MIPS): https://arxiv.org/pdf/2004.04906; Lewis et al. (NeurIPS 2020), Fig. 1, §2, §2.1: https://arxiv.org/pdf/2005.11401#page=2
- Evidencia: DPR §3 aplica encoders de consulta/pasaje; ilustración correcta y declara manual. Dimensión 3. No hay medida de encoder real.
- Propuesta: Terminología opcional: etiqueta D1 «alarma térmica» para coherencia del caso.
- Archivo: EP088_v1.0_03.png; SHA256 1459ee6d32b2f64a282c7e4c02b46b7ea4e2b0364fc250dd2071641a022bfc80.

### EP088 / 04 — PASS
- Afirmación y elemento visual: E∈R^(N×d) filas de fragmentos, metadatos e índice; N=d=3.
- Fuente: Karpukhin et al. (EMNLP 2020), §3 (dual encoder, Eq.1, MIPS): https://arxiv.org/pdf/2004.04906; Lewis et al. (NeurIPS 2020), Fig. 1, §2, §2.1: https://arxiv.org/pdf/2005.11401#page=2
- Evidencia: Forma 3×3 comprobada, ID y origen útiles para recuperar contexto. La búsqueda aproximada no garantiza recuperar exactamente el top-k.
- Propuesta: Sin cambios imprescindibles.
- Archivo: EP088_v1.0_04.png; SHA256 aa3c139f47608fab6da8785a30dffb7836cd033c5abf6f62353ac957a15170a8.

### EP088 / 05 — MATIZ
- Afirmación y elemento visual: Código NumPy construye 3×3; encoder real requiere igual dimensión.
- Fuente: Karpukhin et al. (EMNLP 2020), §3 (dual encoder, Eq.1, MIPS): https://arxiv.org/pdf/2004.04906; Lewis et al. (NeurIPS 2020), Fig. 1, §2, §2.1: https://arxiv.org/pdf/2005.11401#page=2
- Evidencia: Ejecuté el código visible exactamente; E.shape==(3,3). Misma dimensión no garantiza comparabilidad semántica; DPR usa dos encoders entrenados conjuntamente.
- Propuesta: Aplicación: «Consulta y documentos deben compartir un espacio vectorial compatible (dimensión y representación comparables)». Voz: «El encoder puede ser distinto para consultas y documentos si ambos producen representaciones compatibles».
- Archivo: EP088_v1.0_05.png; SHA256 3e845a00df8e50d788f51aa6f409928d881a8f67c6af790fa7d06a0f21c92ce2.

### EP089 / 01 — PASS
- Afirmación y elemento visual: q=(1,1,0), similitud por fragmento en mismo espacio; datos manuales.
- Fuente: Manning, Raghavan, Schütze, Introduction to Information Retrieval (CUP 2008), §6.3.1–6.3.2 Eq.6.10: https://nlp.stanford.edu/IR-book/pdf/06vect.pdf#page=14; Karpukhin et al. (EMNLP 2020), §3 (dual encoder, Eq.1, MIPS): https://arxiv.org/pdf/2004.04906
- Evidencia: Vectores no nulos de dimensión 3. Definición correcta; se declara ejemplo sintético.
- Propuesta: Unificar etiqueta «umbral de alarma térmica» al aplicar correcciones del caso.
- Archivo: EP089_v1.0_01.png; SHA256 43c23cd89ff574411938d10d840f0c97207d51d59633ff669f889f6beb3eb121.

### EP089 / 02 — CORRECCION_MATERIAL
- Afirmación y elemento visual: Texto «Mide el ángulo entre dos vectores no nulos» y fórmula cos(q,e).
- Fuente: Manning, Raghavan, Schütze, Introduction to Information Retrieval (CUP 2008), §6.3.1–6.3.2 Eq.6.10: https://nlp.stanford.edu/IR-book/pdf/06vect.pdf#page=14
- Evidencia: La similitud es coseno del ángulo, no el ángulo: para q=(1,1,0) y D1=(2,1,0), dot=3; normas √2 y √5; cos≈0,948683, ángulo≈18,435°.
- Propuesta: Definición EXACTA: «Mide el coseno del ángulo entre dos vectores no nulos». Fórmula, números y gráfico se conservan; opcional escribir sim(q,e)=cos θ.
- Archivo: EP089_v1.0_02.png; SHA256 b056126dde1608b3def08cab6b941ed7a3a67c16a240a03305947d816bc644b3.

### EP089 / 03 — PASS
- Afirmación y elemento visual: Top-k por puntuaciones, D1≈0,949, D2≈0,316, D3=0; rango coseno −1…1.
- Fuente: Manning, Raghavan, Schütze, Introduction to Information Retrieval (CUP 2008), §6.3.1–6.3.2 Eq.6.10: https://nlp.stanford.edu/IR-book/pdf/06vect.pdf#page=14; Manning, Raghavan, Schütze, IIR, §8.3–8.4: https://nlp.stanford.edu/IR-book/pdf/08eval.pdf#page=5
- Evidencia: Cálculo escalar independiente confirma los tres valores y ranking D1>D2>D3; top2 D1,D2. 300 comparaciones aleatorias contra numpy. La relevancia no se garantiza.
- Propuesta: Unificar etiqueta D1 con alarma térmica.
- Archivo: EP089_v1.0_03.png; SHA256 799028f07a4a85cb214679ac541e650067294f2142d97f67af6b323ba743aee9.

### EP089 / 04 — PASS
- Afirmación y elemento visual: Normalizar filas y q; s=Ê q̂ y argsort descendente.
- Fuente: Manning, Raghavan, Schütze, Introduction to Information Retrieval (CUP 2008), §6.3.1–6.3.2 Eq.6.10: https://nlp.stanford.edu/IR-book/pdf/06vect.pdf#page=14
- Evidencia: Ejecuté código visible EP088/5 y EP089/4; top=[0,1]. Normas no nulas indicadas; prueba de referencia rechaza vector cero. No benchmark ANN.
- Propuesta: Sin cambios imprescindibles.
- Archivo: EP089_v1.0_04.png; SHA256 f2e09247356d3d92f902742d60a6eccaef05c66be5a323f597263a81bad0039a.

### EP089 / 05 — PASS
- Afirmación y elemento visual: R@k=|T_k∩R|/|R|; R={D1}, T₂={D1,D2}.
- Fuente: Manning, Raghavan, Schütze, IIR, §8.3–8.4: https://nlp.stanford.edu/IR-book/pdf/08eval.pdf#page=5
- Evidencia: Cálculo de conjuntos independiente: recall@2=1, precision@2=.5. |R|=1, k=2; válido para juicio binario de este caso.
- Propuesta: Sin cambios imprescindibles.
- Archivo: EP089_v1.0_05.png; SHA256 b670c39a30224ea27db2fb00cda54e6fb58554c7b7911c3b35b8b0b53c0c7b44.

### EP090 / 01 — MATIZ
- Afirmación y elemento visual: Agente coordina recuperación y respuesta; demo determinista sin LLM/API.
- Fuente: Lewis et al. (NeurIPS 2020), Fig. 1, §2, §2.1: https://arxiv.org/pdf/2005.11401#page=2; Yao et al. (ICLR 2023), §2: https://arxiv.org/pdf/2210.03629
- Evidencia: Arquitectura conceptual válida, código posterior simula decisión, no recuperación semántica o generación. D1 debe acreditar exactamente la pregunta.
- Propuesta: Pregunta: «¿Cuál es el umbral de alarma térmica?»; visual D1 «Umbral de alarma térmica: 35 °C».
- Archivo: EP090_v1.0_01.png; SHA256 5c2bfd414119560a57d1424f2980127554882ad2c337ae62aebed05e7738348b.

### EP090 / 02 — CORRECCION_MATERIAL
- Afirmación y elemento visual: Respuesta afirma límite térmico y cita D1, pero EP088/2 D1 dice límite de alarma; cita no garantiza respaldo.
- Fuente: Lewis et al. (NeurIPS 2020), Fig. 1, §2, §2.1: https://arxiv.org/pdf/2005.11401#page=2; Gao et al. (EMNLP 2023), ALCE, abstract and evaluation: https://arxiv.org/abs/2305.14627
- Evidencia: El objetivo es verificabilidad literal: umbral de alarma no acredita límite de operación o daño. La definición implica soporte automático; voz luego advierte correctamente.
- Propuesta: Definición: «Una cita identifica la fuente que debe respaldar una afirmación». Evidencia D1 y afirmación: «El umbral de alarma térmica es 35 °C». Cita [D1]. Hacer coherentes EP088–090.
- Archivo: EP090_v1.0_02.png; SHA256 b112c12b0d87a267a5d1ece1cfbbb94657ac86f2ff06e26a6159af546b116873.

### EP090 / 03 — PASS
- Afirmación y elemento visual: Abstención ante evidencia insuficiente, presión no en D1–D3.
- Fuente: Lewis et al. (NeurIPS 2020), Fig. 1, §2, §2.1: https://arxiv.org/pdf/2005.11401#page=2; Gao et al. (EMNLP 2023), ALCE, abstract and evaluation: https://arxiv.org/abs/2305.14627
- Evidencia: El corpus ilustrado no incluye presión. La abstención del ejemplo es por ausencia de datos en tabla, no por un umbral coseno calibrado; voz lo distingue.
- Propuesta: Sin cambios imprescindibles.
- Archivo: EP090_v1.0_03.png; SHA256 db5522ae3b712afcf362bcc14b577d2b15f203136da8c02b611693b7e0c03abc.

### EP090 / 04 — MATIZ
- Afirmación y elemento visual: Código diccionario facts simula verificación del campo pedido.
- Fuente: Lewis et al. (NeurIPS 2020), Fig. 1, §2, §2.1: https://arxiv.org/pdf/2005.11401#page=2; Yao et al. (ICLR 2023), §2: https://arxiv.org/pdf/2210.03629
- Evidencia: Ejecuté exactamente el código con 3 consultas; 35°C [D1], 2s [D2], abstención. El diccionario está escrito a mano; no consulta realmente el corpus ni contiene D3 (ante bomba se abstiene pese a existir D3). No es RAG completo.
- Propuesta: Definición: «Una tabla de hechos de ejemplo simula la política de respuesta». Incluir D3, p.ej. facts["bomba"]=("12 V","D3"), o decir en voz «subconjunto de hechos de D1 y D2». Ideal: clave «alarma térmica» para D1, no «temperatura» ambigua.
- Archivo: EP090_v1.0_04.png; SHA256 21e72ac0a9f3f2861d7e882c930241fb1caae15691a742bba893ab5594d83d95.

### EP090 / 05 — PASS
- Afirmación y elemento visual: A=N_correctas/N_casos; 2 respuestas con respaldo, 1 abstención correcta.
- Fuente: Gao et al. (EMNLP 2023), ALCE, abstract and evaluation: https://arxiv.org/abs/2305.14627; Manning, Raghavan, Schütze, IIR, §8.3–8.4: https://nlp.stanford.edu/IR-book/pdf/08eval.pdf#page=5
- Evidencia: Evaluación binaria sintética: 3/3; tests locales, no inferencia. Se aclara que no es benchmark y se distinguen dimensiones.
- Propuesta: Tras unificar terminología, cambiar primera tarjeta a «Alarma térmica». No extrapolar.
- Archivo: EP090_v1.0_05.png; SHA256 e517c32b4da4ef2c51ba7ea59c54ba021277f5481f7599cc41a65a3c0fdd4378.

### CS033 / 01 — PASS
- Afirmación y elemento visual: s=L−O, 0≤O<L, embedding compatible y matriz índice, metadata; no reentrenamiento.
- Fuente: Karpukhin et al. (EMNLP 2020), §3 (dual encoder, Eq.1, MIPS): https://arxiv.org/pdf/2004.04906; Lewis et al. (NeurIPS 2020), Fig. 1, §2, §2.1: https://arxiv.org/pdf/2005.11401#page=2
- Evidencia: Fórmulas y cláusula de comparabilidad correctas; condición L/O ya indicada.
- Propuesta: Sin cambios imprescindibles.
- Archivo: CS033_v1.0_01.png; SHA256 002433400f4a0db04d73a2b316601ce477bf591eb2e2ad01c764b7fcf6110ba0.

### CS033 / 02 — PASS
- Afirmación y elemento visual: Coseno en vectores no nulos; top-k exacto vs aproximado; 3/√10≈0,949.
- Fuente: Manning, Raghavan, Schütze, Introduction to Information Retrieval (CUP 2008), §6.3.1–6.3.2 Eq.6.10: https://nlp.stanford.edu/IR-book/pdf/06vect.pdf#page=14
- Evidencia: Cálculo independiente y rango correctos. Cercanía no implica relevancia factual.
- Propuesta: Sin cambios imprescindibles.
- Archivo: CS033_v1.0_02.png; SHA256 e12fa9fa07ab9a5eabd4a1e8c4724128446baf432c6ba804dff30c907c876154.

### CS033 / 03 — PASS
- Afirmación y elemento visual: Recuperar, generar, verificar, reformular o abstenerse; citas no garantizan verdad.
- Fuente: Lewis et al. (NeurIPS 2020), Fig. 1, §2, §2.1: https://arxiv.org/pdf/2005.11401#page=2; Gao et al. (EMNLP 2023), ALCE, abstract and evaluation: https://arxiv.org/abs/2305.14627; Yao et al. (ICLR 2023), §2: https://arxiv.org/pdf/2210.03629
- Evidencia: Modelos originales generan condicionados a contexto; evaluación de citas es dimensión independiente. Es esquema conceptual, no una implementación de ReAct.
- Propuesta: Sin cambios imprescindibles.
- Archivo: CS033_v1.0_03.png; SHA256 79935f86fa175b18c4dc2882d1a5d04b271bb104bcec4378b2572f236e88d5d1.

### CS033 / 04 — MATIZ
- Afirmación y elemento visual: Recall@k y precision@k con intersección; métricas de respuesta/citas/abstención.
- Fuente: Manning, Raghavan, Schütze, IIR, §8.3–8.4: https://nlp.stanford.edu/IR-book/pdf/08eval.pdf#page=5; Gao et al. (EMNLP 2023), ALCE, abstract and evaluation: https://arxiv.org/abs/2305.14627
- Evidencia: Fórmulas correctas si T_k tiene exactamente k resultados. Si se devuelven menos de k, |T_k| mide precisión de retornados, no necesariamente la definición estándar P@k. Voz/visual no definen k suficiente.
- Propuesta: Escribir «P@k=|T_k∩R|/k, k>0» y «T_k: k resultados superiores; explicitar convención si faltan resultados». Recall exige |R|>0.
- Archivo: CS033_v1.0_04.png; SHA256 7b13548d41aac98516767e78efe9db9c5fbea4e416e3f0abfabc854c98f55f2a.

### EP094 / 01 — PASS
- Afirmación y elemento visual: Servidor conserva KDF lenta/hash especializado, no contraseña reversible ni SHA-256 solo.
- Fuente: RFC 9106 §§3.1,4,5.3,7.4: https://www.rfc-editor.org/rfc/rfc9106.html; NIST SP 800-63B-4 §3.1.1.2 (password verifiers) y §3.2.5 (phishing resistance): https://pages.nist.gov/800-63-4/sp800-63b.html
- Evidencia: NIST requiere almacenamiento salado y con factor de costo adecuado; RFC9106 Argon2id memory-hard. No implica NIST aprueba Argon2id para entornos regulatorios específicos.
- Propuesta: Sin cambios imprescindibles.
- Archivo: EP094_v1.0_01.png; SHA256 a069cd248461020be9da51e22897cd9e8e5cb4e499e9c4c271f03951955ae665.

### EP094 / 02 — CORRECCION_MATERIAL
- Afirmación y elemento visual: Salt aleatorio público y «diferente para cada derivación».
- Fuente: RFC 9106 §§3.1,4,5.3,7.4: https://www.rfc-editor.org/rfc/rfc9106.html; NIST SP 800-63B-4 §3.1.1.2 (password verifiers) y §3.2.5 (phishing resistance): https://pages.nist.gov/800-63-4/sp800-63b.html
- Evidencia: RFC 9106 §3.1: salt único por contraseña almacenada. La verificación debe reutilizar el salt almacenado; usar uno diferente cada derivación impediría verificar. Pruebas con salts nuevos dan tags distintos; correcto al reutilizar PHC.
- Propuesta: Definición EXACTA: «El salt es un valor aleatorio público, distinto en cada nuevo registro de contraseña». Aplicación: «128 bits recomendados; se almacena y reutiliza al verificar». Fórmula simplificada válida con T fijo y ad/K omitidos.
- Archivo: EP094_v1.0_02.png; SHA256 f7b8f0b91c14724ec785af8258de9ad2026bd9506059b55f52a9a9fdf386654a.

### EP094 / 03 — PASS
- Afirmación y elemento visual: m=65536 KiB, t=3, p=4; segunda recomendación RFC9106 y tag de 32 bytes.
- Fuente: RFC 9106 §§3.1,4,5.3,7.4: https://www.rfc-editor.org/rfc/rfc9106.html
- Evidencia: §4 punto 2 y §7.4: 64 MiB=67.108.864 B, t3,p4, salt16 B, tag32 B. Verificado PHC m=65536,t=3,p=4 y vector oficial §5.3. No velocidad garantizada.
- Propuesta: Sin cambios imprescindibles.
- Archivo: EP094_v1.0_03.png; SHA256 da4eb90e1bece2174f85bf39ccea006b611bca3dfcb9958d649704d52247ab6a.

### EP094 / 04 — MATIZ
- Afirmación y elemento visual: Título registro y verificación; snippet Python genera salt y PHC.
- Fuente: cryptography official KDF reference, Argon2id constructor and derive_phc_encoded/verify_phc_encoded (>=45.0.0): https://cryptography.io/en/latest/hazmat/primitives/key-derivation-functions/; RFC 9106 §§3.1,4,5.3,7.4: https://www.rfc-editor.org/rfc/rfc9106.html
- Evidencia: Ejecuté snippet visual literal en cryptography 50.0.0 con P bytes entregada como contexto. Deriva PHC correcto; requiere P definido; el snippet no verifica pese a título. Narración promete import y prueba en guion (guion MD solo narración, ejemplos_qa.py sí prueba).
- Propuesta: Título: «Registro en Python». Mantener código y aclarar «cryptography ≥45; P: bytes ya obtenidos, no registrar». Voz: «La prueba reproducible complementaria usa contraseña ficticia». Agregar verify en escena 5 como ejemplo.
- Archivo: EP094_v1.0_04.png; SHA256 e80b9648530e0fe15234145ebb10fb8b7d6380d6acaf6d18e204bd01dec102ee.

### EP094 / 05 — PASS
- Afirmación y elemento visual: Verificación reutilizando PHC; comparación mediante biblioteca y límites de intentos.
- Fuente: cryptography official KDF reference, Argon2id constructor and derive_phc_encoded/verify_phc_encoded (>=45.0.0): https://cryptography.io/en/latest/hazmat/primitives/key-derivation-functions/; NIST SP 800-63B-4 §3.1.1.2 (password verifiers) y §3.2.5 (phishing resistance): https://pages.nist.gov/800-63-4/sp800-63b.html
- Evidencia: Prueba independiente correcta y tres contraseñas ficticias incorrectas rechazadas. verify_phc_encoded extrae parámetros, recomputa y compara, no conserva P.
- Propuesta: Para complementar escena 4, sustitución sugerida de visual por código: Argon2id.verify_phc_encoded(P, phc); ante InvalidKey, rechazar. No devolver detalles de autenticación.
- Archivo: EP094_v1.0_05.png; SHA256 be45eec0055616bddb41809df93e4c9159bf85c23fd3afd180f02dfcd117828d.

### EP095 / 01 — MATIZ
- Afirmación y elemento visual: Passkey credencial de clave pública ligada a sitio; privada controlada localmente o sincronizada.
- Fuente: W3C WebAuthn L3 Recommendation (25 Aug 2026) §§5,6.1,7.1,7.2,13.4.3,13.4.9: https://www.w3.org/TR/2026/REC-webauthn-3-20260825/; NIST SP 800-63B-4 §3.1.1.2 (password verifiers) y §3.2.5 (phishing resistance): https://pages.nist.gov/800-63-4/sp800-63b.html
- Evidencia: WebAuthn acota credenciales al relying party y permite backup/sincronización. La privada no se envía al RP. RP ID no necesariamente hostname exacto, puede ser dominio registrable permitido.
- Propuesta: Definición: «Una passkey usa una credencial de clave pública vinculada al RP (sitio o dominio autorizado)». Desplegar RP = relying party / parte que verifica.
- Archivo: EP095_v1.0_01.png; SHA256 e4f1bd6c73a36e183c538f14b231887fbe0c5288d7202507ebfbaaca61b88720.

### EP095 / 02 — PASS
- Afirmación y elemento visual: Registro: challenge y opciones, respuesta de registro, confirmación; verificación desafío, origen y RP ID.
- Fuente: W3C WebAuthn L3 Recommendation (25 Aug 2026) §§5,6.1,7.1,7.2,13.4.3,13.4.9: https://www.w3.org/TR/2026/REC-webauthn-3-20260825/
- Evidencia: §7.1 pasos 7–16: tipo, challenge, origin, rpIdHash, flags y attestation según política; diagrama navegador↔servidor correcto. El autenticador se abstrae en navegador; HTTPS requerido salvo excepciones de origen seguro.
- Propuesta: Opcional: aplicación «Verificar challenge, origin, rpIdHash y datos de registro»; indicar flujo simplificado.
- Archivo: EP095_v1.0_02.png; SHA256 56f06c29972d41adde5cf6c2ee2f6e710cca54c506bd6c46b3db212482326f30.

### EP095 / 03 — PASS
- Afirmación y elemento visual: Aserción: σ=Sign_sk(A||H(C)), A=authenticatorData, C=clientDataJSON, H=SHA-256.
- Fuente: W3C WebAuthn L3 Recommendation (25 Aug 2026) §§5,6.1,7.1,7.2,13.4.3,13.4.9: https://www.w3.org/TR/2026/REC-webauthn-3-20260825/
- Evidencia: §7.2 pasos 20–21 especifica concatenación binaria exacta. Prueba independiente ECDSA/SHA256 con A 37 bytes y hash C 32 bytes verifica, rechazo de bytes modificados y de clave diferente. No ceremonia real.
- Propuesta: Sin cambios imprescindibles.
- Archivo: EP095_v1.0_03.png; SHA256 7a0d6676289c3d39c44e8ce4a11843c106ee12989df9d571e3a86bbc0b70beee.

### EP095 / 04 — CORRECCION_MATERIAL
- Afirmación y elemento visual: Application «flags UP/UV según política» y voz presencia/UV cuando corresponden; contextualización y firma.
- Fuente: W3C WebAuthn L3 Recommendation (25 Aug 2026) §§5,6.1,7.1,7.2,13.4.3,13.4.9: https://www.w3.org/TR/2026/REC-webauthn-3-20260825/
- Evidencia: §7.2 paso 16 exige UP=1 en aserción, paso 17 verifica UV si requerida, paso 18 BS no debe estar activo si BE=0. Registro conditional tiene excepción de UP, no esta aserción. Prueba local demuestra diferencia.
- Propuesta: Aplicación EXACTA: «Challenge, tipo, origin, rpIdHash; UP=1 siempre; UV=1 si se requiere». Caja AUTH DATA «RP ID hash; UP obligatorio; UV según requisito; BE/BS y contador». Voz: verificar credencial y firma, UP obligatorio, UV si requerido, coherencia BE/BS, contador según estado y además topOrigin/crossOrigin/extensiones si aplican.
- Archivo: EP095_v1.0_04.png; SHA256 8b46232b2a051fe12908b4c2911776e5ae10e66e272db70c9c3717780094575d.

### EP095 / 05 — PASS
- Afirmación y elemento visual: Vinculación de credencial a RP, OTP retransmitible, passkeys phishing-resistant; no invulnerable.
- Fuente: W3C WebAuthn L3 Recommendation (25 Aug 2026) §§5,6.1,7.1,7.2,13.4.3,13.4.9: https://www.w3.org/TR/2026/REC-webauthn-3-20260825/; NIST SP 800-63B-4 §3.1.1.2 (password verifiers) y §3.2.5 (phishing resistance): https://pages.nist.gov/800-63-4/sp800-63b.html
- Evidencia: NIST §3.2.5 distingue entrada manual no resistente y verifier name binding con WebAuthn. Correcto si sitio/RP validan origen y la autenticación opera conforme especificación. No promete protección frente a sesión/dispositivo comprometido.
- Propuesta: Sin cambios imprescindibles.
- Archivo: EP095_v1.0_05.png; SHA256 ce1212be22b89721f9ed2f2821d936c384a68a7821e1b1fffb97fb12f0a5e1ef.

### EP096 / 01 — PASS
- Afirmación y elemento visual: HTTPS autentica servidor, integridad/confidencialidad del canal, X.509 y AEAD.
- Fuente: RFC 9846 (July 2026; supersedes RFC 8446), §2 Fig.1, §4.1–4.3.8, §4.5.2–4.5.3, §§5.2,7.1: https://www.rfc-editor.org/rfc/rfc9846.html; RFC 5280 §§3.2,4.1,4.2.1.6,6: https://www.rfc-editor.org/rfc/rfc5280.html; RFC 9525 §§1.3,4,6: https://www.rfc-editor.org/rfc/rfc9525.html
- Evidencia: RFC9846 §§1–2,5.2 y RFC9525 identidad servicio: correcto para HTTPS habitual certificado; no certifica honestidad ni contenido. No protocolo real ejecutado.
- Propuesta: Sin cambios imprescindibles.
- Archivo: EP096_v1.0_01.png; SHA256 4c7f034f901b55c1f3645a27461fa921b446bbd7bc0a66178ac691ddffeecd8e.

### EP096 / 02 — MATIZ
- Afirmación y elemento visual: Raíz/ancla confianza, CA intermedia, certificado servidor DNS SAN.
- Fuente: RFC 5280 §§3.2,4.1,4.2.1.6,6: https://www.rfc-editor.org/rfc/rfc5280.html; RFC 9525 §§1.3,4,6: https://www.rfc-editor.org/rfc/rfc9525.html
- Evidencia: RFC5280 §6 toma ancla confianza como input no necesariamente autocertificado raíz; RFC9525 DNS-ID se deriva SAN dNSName, no CN. Diagrama raíz/intermedia/leaf correcto como caso típico.
- Propuesta: Etiqueta «Ancla de confianza (ej.: CA raíz)», no equivalencia absoluta. En voz aclarar comprobar vigencia, restricciones, política y estado de revocación según políticas aplicables.
- Archivo: EP096_v1.0_02.png; SHA256 7b6dd0dfb096bc9e0e4307b320e4c969b526122a57b21ef3b622fd37ae8a01ae.

### EP096 / 03 — PASS
- Afirmación y elemento visual: Handshake ECDHE, Z=ECDH(sk_C,pk_S), HKDF deriva claves; secreto no transmitido.
- Fuente: RFC 9846 (July 2026; supersedes RFC 8446), §2 Fig.1, §4.1–4.3.8, §4.5.2–4.5.3, §§5.2,7.1: https://www.rfc-editor.org/rfc/rfc9846.html
- Evidencia: RFC9846 §4.3.8.2 y §7.1. Verifiqué 16 pares P-256 producen mismo Z (32 B), un tercero distinto; no test de interoperabilidad TLS. Forma y sentido de fórmula correctos.
- Propuesta: Opcional: añadir igualdad ECDH(sk_C,pk_S)=ECDH(sk_S,pk_C), indicar clave compartida secreta ≠ claves de tráfico.
- Archivo: EP096_v1.0_03.png; SHA256 7df715c48c0760b4140b2a8293acd93bef662aba405325c6f03e5924589c0515.

### EP096 / 04 — CORRECCION_MATERIAL
- Afirmación y elemento visual: Diagrama correcto ClientHello/ServerHello visibles, siguientes mensajes cifrados. Voz: CertificateVerify «firma el transcript».
- Fuente: RFC 9846 (July 2026; supersedes RFC 8446), §2 Fig.1, §4.1–4.3.8, §4.5.2–4.5.3, §§5.2,7.1: https://www.rfc-editor.org/rfc/rfc9846.html
- Evidencia: RFC9846 §4.5.2: firma se aplica a 64 octetos 0x20 || context string || 0x00 || Transcript-Hash(Handshake Context, Certificate); no transcript bruto ni solo hash. §4.5.3 Finished HMAC con finished_key sobre transcript hash. Primitive test independiente rechaza firmar transcript bruto, hash solo o contexto incorrecto.
- Propuesta: Conservar flechas y estado cifrado. Voz EXACTA: «CertificateVerify firma datos que incluyen el hash del transcript, con un prefijo y contexto TLS específicos; Finished verifica el hash del transcript mediante HMAC con la clave Finished derivada». Opcional franja «Flujo sin PSK/0-RTT/HRR/mTLS; firma ligada al transcript y MAC Finished».
- Archivo: EP096_v1.0_04.png; SHA256 be6edb1f0f483109d0fcf0e59957d3ccdbdf083e07a94469f332534130e231ab.

### EP096 / 05 — CORRECCION_MATERIAL
- Afirmación y elemento visual: Caja «CertificateVerify: firma del transcript»; separar firma, ECDHE y AEAD.
- Fuente: RFC 9846 (July 2026; supersedes RFC 8446), §2 Fig.1, §4.1–4.3.8, §4.5.2–4.5.3, §§5.2,7.1: https://www.rfc-editor.org/rfc/rfc9846.html
- Evidencia: Separación de funciones correcta. El texto de la caja no es literalmente fiel a §4.5.2, correlaciona con corrección de escena 4.
- Propuesta: Caja clave de certificado EXACTA: «CertificateVerify: firma sobre contexto y hash del transcript». Voz: «La clave del certificado firma datos ligados al transcript; las claves ECDHE acuerdan secreto; las claves de tráfico derivadas por dirección protegen registros con AEAD».
- Archivo: EP096_v1.0_05.png; SHA256 4b4ddf1f3e37d4058b2793b9abce233ba122a53df973f33b4ebcb2174fa9d9a3.

### CS035 / 01 — PASS
- Afirmación y elemento visual: Argon2id(P,S,m,t,p), salt16B, 64MiB/3/4, tag32B y verify_phc_encoded(P,phc).
- Fuente: RFC 9106 §§3.1,4,5.3,7.4: https://www.rfc-editor.org/rfc/rfc9106.html; cryptography official KDF reference, Argon2id constructor and derive_phc_encoded/verify_phc_encoded (>=45.0.0): https://cryptography.io/en/latest/hazmat/primitives/key-derivation-functions/; NIST SP 800-63B-4 §3.1.1.2 (password verifiers) y §3.2.5 (phishing resistance): https://pages.nist.gov/800-63-4/sp800-63b.html
- Evidencia: RFC9106 segunda recomendación exacta, PHC guardado; fórmula reducida con tag longitud fija 32 B y parámetros opcionales omitidos. Pruebas de biblioteca y KAT PASS.
- Propuesta: Opcional: «Argon2id.verify_phc_encoded(P, phc)» con clase explícita, salt reutilizado al verificar.
- Archivo: CS035_v1.0_01.png; SHA256 dd0d6cb476105e8660d9d6890ea1c25a738652cca1d3cf5423ae2d2136cbec5f.

### CS035 / 02 — MATIZ
- Afirmación y elemento visual: Registro clave pública, firma A||H(C), verificación de flags requeridos y origen/RP.
- Fuente: W3C WebAuthn L3 Recommendation (25 Aug 2026) §§5,6.1,7.1,7.2,13.4.3,13.4.9: https://www.w3.org/TR/2026/REC-webauthn-3-20260825/; NIST SP 800-63B-4 §3.1.1.2 (password verifiers) y §3.2.5 (phishing resistance): https://pages.nist.gov/800-63-4/sp800-63b.html
- Evidencia: Fórmula correcta; «flags requeridos» no contradice norma pero para prevenir la confusión de EP095/4 indicar UP/UV y BE/BS. No claim de autenticación completa en prueba.
- Propuesta: VALIDACIÓN: «Tipo, challenge, origin, rpIdHash; UP=1, UV si se exige, BE/BS coherentes, firma y credencial».
- Archivo: CS035_v1.0_02.png; SHA256 bdd1aea1b062c42225667462ea3fcc19f434c9a07379dd83ebfb20d494fdaf83.

### CS035 / 03 — PASS
- Afirmación y elemento visual: Certificado, cadena, identidad del servicio con SAN, confianza; no confiabilidad de app.
- Fuente: RFC 5280 §§3.2,4.1,4.2.1.6,6: https://www.rfc-editor.org/rfc/rfc5280.html; RFC 9525 §§1.3,4,6: https://www.rfc-editor.org/rfc/rfc9525.html
- Evidencia: RFC5280 §6 y RFC9525 §6: validación de PKIX y cotejo de SAN contra nombre esperado. Caso conceptual con CA intermedia, no requiere siempre intermedia. Inspección visual correcta.
- Propuesta: Sin cambios imprescindibles.
- Archivo: CS035_v1.0_03.png; SHA256 44b2e036ff15cb78c736611e018c875fd066de929569b203d4a827456f9030e3.

### CS035 / 04 — PASS
- Afirmación y elemento visual: Acuerdo ECDH, HKDF, autenticación cifrada, cliente Finished, AEAD por dirección.
- Fuente: RFC 9846 (July 2026; supersedes RFC 8446), §2 Fig.1, §4.1–4.3.8, §4.5.2–4.5.3, §§5.2,7.1: https://www.rfc-editor.org/rfc/rfc9846.html
- Evidencia: RFC9846 §2 Fig.1 y §§4.5,5.2,7.1: flujo simplificado sin PSK/0-RTT/mTLS fiel. No afirma firma directa del transcript. Servidor puede enviar datos de app tras servidor Finished antes del cliente Finished, por lo cual no inferir que no pueda.
- Propuesta: Opcional agregar «ECDHE, caso sin HRR» al pie; en AUTENTICACIÓN aclarar «CertificateVerify (firma ligada al hash del transcript) y Finished (HMAC)».
- Archivo: CS035_v1.0_04.png; SHA256 ac20fb2b4250537c3d1a5642ae0c6bb034956412d80cbd932ae941dbf5247b54.

## Resumen de pruebas independientes
- coseno y ranking comprobados mediante aritmética escalar + 300 comparaciones aleatorias NumPy, rechazo vector nulo, 3 ejemplos de código visual ejecutados; RAG y política de abstención sintéticos, no ejecución de LLM ni encoder real.
- RFC9106 §5.3 test vector Argon2id coincide; PHC con 64 MiB, 3, 4, salt16, tag32; salts y tags distintos; validación correcta y 3 contraseñas ficticias erróneas rechazadas.
- WebAuthn: primitiva de firma y subconjunto de comprobaciones con 7 rechazos de campos, UP obligatorio probado aun UV no requerido, UV opcional en ese caso, rechazo de alteración y clave pública ajena. No ceremonia WebAuthn, browser, autenticador o RP reales.
- TLS: 16 pares ECDHE P-256 comparten Z de 32B; otro par distinto; construcción de primitiva CertificateVerify con contexto y hash, rechazo de transcript bruto, solo hash, contexto incorrecto. HMAC Finished ilustrativo. Sin handshake completo, interoperabilidad real, validación de rutas ni derivación HKDF completa.
- URLs verificadas en consulta pública 27/12/2026 AR. RFC9846 de julio 2026 efectivamente obsoleta RFC8446; WebAuthn L3 Recommendation del 25/8/2026. Los autores se citan por sección, no se copiaron diagramas ni textos largos.
- Evidencia reproducible: ciclos07_09_pruebas.py y ciclos07_09_pruebas.json. No afirmar revisión posterior a aprobación, ni QA de producción.
