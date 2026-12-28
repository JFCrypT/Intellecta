# CS035 v1.1 — cotejo posterior a aprobación 28/12/2026

**4 PNG aprobados exactos. Formato silencioso sin voz ni música.**

| Placa | Cotejo | Evidencia |
|---|---|---|
| 1 | RFC9106 §§3.1,4,7.4; cryptography PHC | Salt reutilizado, m=64MiB,t=3,p=4, tag 32B. |
| 2 | W3C WebAuthn §§7.1–7.2 | Aserción authData||hash; UP obligatorio, UV si requerido, BE/BS. |
| 3 | RFC5280 §§4,6; RFC9525 | Ancla de confianza, cadena e identidad SAN; no garantía de sitio honesto. |
| 4 | RFC9846 §§2,4.5.2–4.5.3,5.2,7.1 | ECDHE + derivación de claves, CertificateVerify firma contexto+hash; Finished HMAC, AEAD. |

- [RFC 9106](https://www.rfc-editor.org/rfc/rfc9106.html), §§3.1,4,5.3,7.4.
- [cryptography KDF reference](https://cryptography.io/en/latest/hazmat/primitives/key-derivation-functions/), Argon2id PHC.
- [NIST SP800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), §3.1.1.2, §3.2.2, §3.2.5.
- [W3C WebAuthn L3 W3C Recommendation 25/08/2026](https://www.w3.org/TR/2026/REC-webauthn-3-20260825/), §§5,6.1.3,7.1,7.2,13.4.3,13.4.9.
- [RFC5280](https://www.rfc-editor.org/rfc/rfc5280.html), §§4,6; [RFC9525](https://www.rfc-editor.org/rfc/rfc9525.html), §§4–6.
- [RFC9846](https://www.rfc-editor.org/rfc/rfc9846.html), julio 2026, obsoleta RFC8446. §§2,4.3.8,4.5.2–4.5.3,5.2,7.1–7.2.
