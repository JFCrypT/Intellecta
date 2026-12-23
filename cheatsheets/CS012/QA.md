# CS012 — Criptografía (versión 2, candidato privado)

4 PNG 1080×1350. Diseño propio con la identidad gráfica de Intellecta. No publicar antes del visto bueno visual individual. No se reproducen figuras externas.

## Contenido y revisión conceptual
- 01: cifrado simétrico (misma clave secreta compartida) frente a **cifrado** asimétrico (clave pública/privada del receptor); no se generaliza a todas las operaciones de clave pública. AES-GCM y RSA-OAEP son ejemplos de familias distintas. El dibujo expresa el flujo conceptual, no el formato de mensajes (AEAD incluye nonce, datos asociados opcionales y etiqueta).
- 02: se distinguen AEAD, hash, MAC y firma según objetivos; unicidad del nonce por clave GCM, preimagen criptográfica difícil (no imposible), MAC con secreto común sin atribución pública, firma privada y verificación pública con confianza en la identidad asociada a esa clave. No se afirma autenticación de identidad mediante hash o cifrado sin más.
- 03: DH en grupo multiplicativo de campo finito: (A=g^amod p), (B=g^bmod p), (B^a=A^b=g^{ab}mod p). Secreto → KDF → claves de sesión para AEAD. Parámetros validados y autenticación obligatoria por riesgo MITM en DH anónimo. No enseñar uso efectivo de parámetros diminutos.

## Pruebas ejecutadas
`python verify.py`: PASS. Igualdad DH didáctica p=23,g=5,a=6,b=15: A=8,B=19,Z=2; el tamaño no es seguro. AES-GCM: vector conocido y tag alterado rechazado. RSA-OAEP: cifrado público/descifrado privado; SHA-256 y HMAC-SHA-256: vectores conocidos; Ed25519: firma verificada y mensaje alterado rechazado; HKDF-SHA-256: vector RFC 5869 caso 1. Son pruebas didácticas sobre una biblioteca, no certificación del protocolo ni implementación propia destinada a producción.
Revisión de las cuatro imágenes renderizadas a 1080×1350: rótulos, flechas de transmisión y dirección izquierda/derecha, fórmulas y texto dentro de tarjetas. PNG decodifican vía PIL.

## Referencias primarias consultadas
- NIST CSRC, [symmetric cryptography](https://csrc.nist.gov/glossary/term/symmetric_cryptography), [asymmetric cryptography](https://csrc.nist.gov/glossary/term/asymmetric_cryptography).
- NIST SP 800-38D, [GCM/GMAC](https://csrc.nist.gov/pubs/sp/800/38/d/final).
- IETF [RFC 8017, RSA-OAEP](https://www.rfc-editor.org/rfc/rfc8017), §7.1; [RFC 2104, HMAC](https://www.rfc-editor.org/rfc/rfc2104); [RFC 8032, EdDSA](https://www.rfc-editor.org/rfc/rfc8032); [RFC 5869, HKDF](https://www.rfc-editor.org/rfc/rfc5869).
- NIST [SP 800-56A Rev. 3](https://csrc.nist.gov/pubs/sp/800/56/a/r3/final), establecimiento de claves y validación; IETF [RFC 8446 TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html), ejemplo de protocolo con (EC)DHE, autenticación y derivación de claves. No es un tutorial de implementación.

## Revisión v2
Material de criptografía, clase 8, sección sobre cifrado asimétrico y Diffie–Hellman: se incorpora nomenclatura (e, d) para las claves pública y privada, y s para el secreto compartido. Se añade un ejemplo numérico original cuya igualdad se verifica por aritmética modular. Distinguir s de la clave derivada con KDF es una precisión adicional; se preservan las garantías de seguridad y la advertencia del ejemplo pequeño. No se reproduce ningún gráfico ni dato privado.
