# QA final · Métodos matemáticos / CS012 · v3.0

Cotejo visual de las seis escenas aprobadas por episodio (review_methods/EP007, EP010, EP011, v2.0) y las cuatro imágenes CS012 originales. Se mantiene toda la teoría principal, modelos y ejemplos, aunque cambia el orden para dar el resultado visual primero. El CS añade precisiones de notación: en RSA la clave pública contiene n,e y la privada incluye n,d; e y d son exponentes, no claves completas. DH conserva módulo p a ambos lados de cada igualdad. AES-GCM mantiene etiqueta y recordatorio de nonce único por clave; Ed25519 se distingue de cifrado y MAC. Las pequeñas cifras de DH son exclusivamente didácticas.

## Correctitud numérica
- **Descenso por gradiente:** diferenciación simbólica J′=2(w−2), prueba algebraica eₖ₊₁=(1−2η)eₖ, 13 valores por tasa en tres tasas calculados exactamente mediante fracciones, coincidencia con eₖ=−3(1−2η)ᵏ. w₀=−1, w₁=.2, w₂=.92, w₃=1.352 y w₄=1.6112. η=.2 factor .6; .9 factor −.8; 1.1 factor −1.2. Magnitud del error graficada, oscilación explicada por signo del error. Criterio 0<η<1 sólo para este problema específico.
- **Newton:** números racionales exactos: x₀=2, x₁=3/2, x₂=17/12, x₃=577/408, x₄=665857/470832. Verificación independiente a 60 dígitos de √2, error del cuarto ≈1,59486×10⁻¹², y de eₙ₊₁=eₙ²/(2xₙ). Se grafica log₁₀|eₙ| y se aclara naturaleza local de la convergencia.
- **Laplace RC:** R=1000 Ω, C=.0001 F, τ=.1 s; H(s)=1/(1+.1s), VC(s)=1/s−1/(s+10). Prueba simbólica de fracciones parciales, transformada directa e inversa, EDO y condiciones inicial/final. Integración independiente solve_ivp sobre 501 muestras en [0,.5]: máximo error 1,9438895×10⁻¹² V contra solución exacta. vC(τ)=.6321205588 V. El circuito se muestra cerrado, con polaridad correcta y el marcador de corriente no atraviesa el dieléctrico.
- **CS012:** pow modular exacto y orden multiplicativo g=5 (22 módulo 23). A=8, B=19, s=2 ambos lados. Se ejecutaron vectores de respuesta conocida AES-GCM (y rechazo de tag alterado), SHA-256, HMAC-SHA-256 RFC4231, HKDF RFC5869, Ed25519 RFC8032 (y rechazo tras alteración) y prueba funcional de ida y vuelta RSA-OAEP 2048 bits. Todos PASS. No se afirma que el ejemplo pequeño de DH sea seguro.
- **Tipografía:** comprobación cmap DejaVu Sans para todos los caracteres no ASCII de ambos scripts: ninguna ausencia. Fórmulas de MathText para subíndices, superíndices, fracciones, sumas e integrales, sin sustitución.

## Fuentes oficiales consultadas
- MIT OCW, 18.065 Matrix Methods, Lecture 22, *Gradient Descent: Downhill to a Minimum*: https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/resources/lecture-22-gradient-descent-downhill-to-a-minimum/
- MIT OCW 18.330, Introduction to Numerical Analysis, cap. 4, *Nonlinear equations*: https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/5b325bfa56a599794c7196de926844b0_MIT18_330S12_Chapter4.pdf
- MIT OCW 18.013A, Newton: https://ocw.mit.edu/ans7870/18/18.013a/textbook/chapter13/section01.html
- MIT OCW 18.03, Laplace y respuesta al escalón: https://ocw.mit.edu/courses/18-03-differential-equations-spring-2010/916ffb3f993faa81d4f51fddd18ef591_MIT18_03S10_chapter_21.pdf
- MIT OCW 2.04A, modelo entrada/salida, Laplace y RC: https://ocw.mit.edu/courses/2-04a-systems-and-controls-spring-2013/0556c7a3256c54887ea160186e511958_MIT2_04AS13_ProblemSet2.pdf
- NIST SP800-38D (AES-GCM/GMAC): https://csrc.nist.gov/pubs/sp/800/38/d/final ; FIPS180-4 SHA: https://csrc.nist.gov/pubs/fips/180-4/upd1/final ; SP800-56A Rev3 acuerdo de clave DH: https://csrc.nist.gov/pubs/sp/800/56/a/r3/final
- IETF RFC 8017 RSA-OAEP: https://www.rfc-editor.org/rfc/rfc8017
- RFC2104 HMAC: https://www.rfc-editor.org/rfc/rfc2104 ; RFC4231 vectores: https://www.rfc-editor.org/rfc/rfc4231
- RFC8032 EdDSA/Ed25519: https://www.rfc-editor.org/rfc/rfc8032
- RFC5869 HKDF: https://www.rfc-editor.org/rfc/rfc5869

Revisión reproducible: qa_theory.py y qa_theory.json. El material audiovisual es visual preliminar completo, silencioso, no publicado. QA técnica en qa_media.json; hojas de fotogramas con muestras equiespaciadas y primera imagen.
