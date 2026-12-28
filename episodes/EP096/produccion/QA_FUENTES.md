# EP096 v1.1 — cotejo posterior a aprobación visual 28/12/2026

**PASS teórico y numérico condicionado a la ejecución documentada en QA_POST_V1_1.json; no equivale a QA final audiovisual.** Se preservan 5 fotogramas aprobados y se reproduce exactamente el final de cada escena. Guion oral mantiene conceptos y límites; no se añadieron afirmaciones externas nuevas.

| Escena | Cotejo | Evidencia / límite |
|---|---|---|
| 1 | RFC9846 §§1–2,5.2; RFC9525 §§4–6. | Canal autenticado, no veracidad del sitio. |
| 2 | RFC5280 §§4.1,4.2.1.6,6; RFC9525. | Ancla no necesariamente raíz; comprobar SAN, restricciones, vigencia, política/revocación. |
| 3 | RFC9846 §4.3.8,§7.1. | ECDHE compartido + HKDF; 24 pares P256 independientes; no protocolo real. |
| 4 | RFC9846 §2 Fig.1, §§4.5.2–4.5.3. | CertificateVerify: prefijo de 64 espacios + contexto + separador + hash; Finished HMAC sobre hash con clave derivada; flujo cifrado correcto. |
| 5 | RFC9846 §§4.5.2,5.2,7.1–7.2. | Separa clave firma, acuerdo efímero y claves tráfico AEAD; pruebas de estructura, no handshake real. |

## Fuentes primarias/autor y documentación oficial reconsultadas
- [RFC 9106](https://www.rfc-editor.org/rfc/rfc9106.html), §§3.1,4,5.3,7.4.
- [cryptography KDF reference](https://cryptography.io/en/latest/hazmat/primitives/key-derivation-functions/), Argon2id PHC.
- [NIST SP800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), §3.1.1.2, §3.2.2, §3.2.5.
- [W3C WebAuthn L3 W3C Recommendation 25/08/2026](https://www.w3.org/TR/2026/REC-webauthn-3-20260825/), §§5,6.1.3,7.1,7.2,13.4.3,13.4.9.
- [RFC5280](https://www.rfc-editor.org/rfc/rfc5280.html), §§4,6; [RFC9525](https://www.rfc-editor.org/rfc/rfc9525.html), §§4–6.
- [RFC9846](https://www.rfc-editor.org/rfc/rfc9846.html), julio 2026, obsoleta RFC8446. §§2,4.3.8,4.5.2–4.5.3,5.2,7.1–7.2.
