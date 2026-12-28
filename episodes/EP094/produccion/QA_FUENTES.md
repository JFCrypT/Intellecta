# EP094 v1.1 — cotejo posterior a aprobación visual 28/12/2026

**PASS teórico y numérico condicionado a la ejecución documentada en QA_POST_V1_1.json; no equivale a QA final audiovisual.** Se preservan 5 fotogramas aprobados y se reproduce exactamente el final de cada escena. Guion oral mantiene conceptos y límites; no se añadieron afirmaciones externas nuevas.

| Escena | Cotejo | Evidencia / límite |
|---|---|---|
| 1 | NIST 800-63B-4 §3.1.1.2; RFC9106 §3.1. | KDF con costo ajustable y salt; no reversible. |
| 2 | RFC9106 §3.1, salt único por contraseña y reutilizado. | Diferentes salts por registro; verificar con guardado. |
| 3 | RFC9106 §§4,7.4. | Segunda recomendación: 65536 KiB, t=3,p=4, salt de 16 B, tag 32 B; no universalidad. |
| 4 | Documentación cryptography KDF Argon2id. | Código PHC ejecutado literal; versión 50.0.0 soporta método. |
| 5 | NIST §§3.1.1.2,3.2.2; cryptography verify_phc_encoded. | Correcta verificada; 3 incorrectas rechazadas; vector RFC §5.3 exacto. |

## Fuentes primarias/autor y documentación oficial reconsultadas
- [RFC 9106](https://www.rfc-editor.org/rfc/rfc9106.html), §§3.1,4,5.3,7.4.
- [cryptography KDF reference](https://cryptography.io/en/latest/hazmat/primitives/key-derivation-functions/), Argon2id PHC.
- [NIST SP800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), §3.1.1.2, §3.2.2, §3.2.5.
- [W3C WebAuthn L3 W3C Recommendation 25/08/2026](https://www.w3.org/TR/2026/REC-webauthn-3-20260825/), §§5,6.1.3,7.1,7.2,13.4.3,13.4.9.
- [RFC5280](https://www.rfc-editor.org/rfc/rfc5280.html), §§4,6; [RFC9525](https://www.rfc-editor.org/rfc/rfc9525.html), §§4–6.
- [RFC9846](https://www.rfc-editor.org/rfc/rfc9846.html), julio 2026, obsoleta RFC8446. §§2,4.3.8,4.5.2–4.5.3,5.2,7.1–7.2.
