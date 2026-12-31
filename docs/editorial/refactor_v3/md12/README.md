# MD12 · Criptografía simétrica discreta · refactor v3

Tres preliminares Manim CE 0.19.0, 540×960 @24 fps, sin audio; cuatro CS048 1080×1350. No publicados.

EP133 bloque y flujo (AES, ECB conceptual, flujos, CTR y AEAD); EP134 Vernam exacto BECA/FE12 → 40D8 y regreso, condiciones OTP, tabla de equiprobabilidad y reutilización; EP135 LFSR 1+D+D⁴, semilla 0110, topología, realimentación y desplazamiento, 15 estados, secuencia y postulados de Golomb, límite criptográfico.

Fuente exacta checkpoint SHA256 9f3ecf79cb972dda49c127926d5de011bf0bc72b137e51a70caa399dbaf231b5; Clase 10 SHA256 51c71afa2873a7fea3493d4ff8194bd5722332abd7b16fba28bd566bf5266626. Ejemplos pp11–13 y 20–32 exactos; se corrige errata de conteo en p29 (8 unos, 7 ceros) y afirmación amplia sobre cifradores de flujo (p6), sin confundir autocorrelación con seguridad (p31). No se incluye material original privado.

Auditoría QA_MD12.json: 87.380 pares mensaje/clave para longitudes 1–8, XOR en binario y hex; 15 estados exactos y todas las semillas no nulas, rachas, autocorrelación. NIST FIPS197, SP800-38A/D, RFC8439, Shannon y Handbook of Applied Cryptography. No se declara prueba de seguridad universal ni implementación segura.

Reproducción: Manim CE 0.19 con -r 540,960 --fps 24, ejecutar escenas individualmente EP133, EP134, EP135 de md12_v3.py. Copiar resultados a videos/. Ejecutar python cs048.py, python qa_md12.py, python contacts.py. Narración, música autorizada y mezcla pendientes.
