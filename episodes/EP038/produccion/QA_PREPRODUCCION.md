# EP038 AES · control previo v1.0
- NIST AES_Core128, primer bloque, 40/40 estados coincidentes byte a byte, incluido 3AD77BB40D7A3660A89ECAF32466EF97.
- Tres vectores de AES-128/192/256: PASS (69C4…, DDA9…, 8EA2…). 120 bloques pseudorrandómicos deterministas comparados independientemente con OpenSSL 3.5.10, 40 por tamaño de clave: PASS. Script verify_openssl.py.
- Estructura por columnas, XOR inicial, S-box no lineal e invertible, desplazamientos 0/1/2/3, matriz de MixColumns, GF(2^8) reducción 0x11b, expansión y XOR de subclave, 10/12/14 rondas y omisión MixColumns final. AES-GCM es modo autenticado; nonce único por clave. Caso ECB estrictamente didáctico de un bloque.
- Para MixColumns primera fila 02·09 ⊕ 03·28 ⊕ 7F ⊕ 47 = 12 ⊕ 78 ⊕ 7F ⊕ 47 = 52; 02·BF = 65 (GF), 17E ⊕ 11B = 65. K1 primer término A0FAFE17, 52⊕A0=F2.
- 9/9 fotogramas PNG 1080×1920, reproducción sin diferencia de píxeles; movimiento verificado entre muestras en cada escena y diseño inspeccionado. Referencias SHA-256 en FOTOGRAMAS_SHA256.txt. 192 palabras, 20 cues provisionales, estimación 81,947 s; duración real queda pendiente.
- Sin voz, música ni video final. **Pendiente aprobación expresa de los nueve fotogramas.** No avanzar a otro episodio.
