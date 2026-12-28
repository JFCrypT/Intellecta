# EP095 v1.1 — cotejo posterior a aprobación visual 28/12/2026

**PASS teórico y numérico condicionado a la ejecución documentada en QA_POST_V1_1.json; no equivale a QA final audiovisual.** Se preservan 5 fotogramas aprobados y se reproduce exactamente el final de cada escena. Guion oral mantiene conceptos y límites; no se añadieron afirmaciones externas nuevas.

| Escena | Cotejo | Evidencia / límite |
|---|---|---|
| 1 | W3C WebAuthn L3 §§5,6.1.3. | Credential bound al RP; privada no enviada; sincronización posible. |
| 2 | W3C §7.1, challenge y datos de registro. | Flujo simplificado; HTTPS/origen seguro; credencial pública almacenada. |
| 3 | W3C §7.2 pasos 20–21. | Firma authData || SHA256(clientDataJSON), prueba local. |
| 4 | W3C §7.2 pasos 10–22. | UP obligatorio, UV si requerido, BS implica BE, contador según política; 7 rechazos locales. |
| 5 | NIST §3.2.5; W3C §13.4.9. | Resistente phishing por vínculo RP y origin; no invulnerable ante otros riesgos. |

## Fuentes primarias/autor y documentación oficial reconsultadas
- [RFC 9106](https://www.rfc-editor.org/rfc/rfc9106.html), §§3.1,4,5.3,7.4.
- [cryptography KDF reference](https://cryptography.io/en/latest/hazmat/primitives/key-derivation-functions/), Argon2id PHC.
- [NIST SP800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), §3.1.1.2, §3.2.2, §3.2.5.
- [W3C WebAuthn L3 W3C Recommendation 25/08/2026](https://www.w3.org/TR/2026/REC-webauthn-3-20260825/), §§5,6.1.3,7.1,7.2,13.4.3,13.4.9.
- [RFC5280](https://www.rfc-editor.org/rfc/rfc5280.html), §§4,6; [RFC9525](https://www.rfc-editor.org/rfc/rfc9525.html), §§4–6.
- [RFC9846](https://www.rfc-editor.org/rfc/rfc9846.html), julio 2026, obsoleta RFC8446. §§2,4.3.8,4.5.2–4.5.3,5.2,7.1–7.2.
