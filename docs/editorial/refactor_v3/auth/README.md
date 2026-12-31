# Autenticación y criptografía en Internet · refactor v3

EP094 Argon2id; EP095 passkeys/WebAuthn; EP096 PKI y TLS 1.3; CS035 cuatro láminas. Manim CE 0.19.0, tres preliminares 540×960 @24 fps silenciosas, CS 1080×1350. No publicado.

## Trazabilidad
Library checkpoint de nombre correcto: SHA externo 8e3bb84c08066e094889eda34741a0da58672e8f214fca66fb2a4d4750ed72ff, distinto al SHA esperado 962924004e4763f9a80eec90aaa021b145e9bd96015d224856c040e96f21f74b. No se afirma identidad binaria del ZIP. QA histórico ad25085444497967841d3a0b6a337081528c5457c7017f5b5ede69dd5e6a43f3 idéntico a Library independiente. Dossier de 20 páginas del ZIP y Library separado renderizado a 40 dpi, 20/20 páginas idénticas pixel a pixel. 45 archivos de fotogramas v2 coinciden con su manifesto. GitHub: storyboard de 15 escenas y APPROVED_EXACT de EP094–096; contenido fiel por escena, sin los 15 PNG planos originales disponibles en ZIP para verificar SHA directamente. Cuatro CS035 originales coinciden byte por byte con sus hashes de aprobación del repo. No se incluyen fuentes/archivos privados en el paquete más allá del propio material de trabajo.

## QA
RFC9106 known-answer; parámetros 64MiB,3,4 salt16/tag32, 2 snippets originales del repo ejecutados con datos ficticios, 3 contraseñas incorrectas rechazadas. WebAuthn: 7 predicados negativos y firma ECDSA local, rechazo modificación y otra clave; no ceremonia. TLS: 24 ECDHE P256 (32B), estructura CertificateVerify y tres errores de contexto rechazados, Finished HMAC aislado. No test integral PKI, protocolo, HKDF tráfico ni interoperabilidad.

Fuentes RFC9106, NIST SP800-63B-4, W3C WebAuthn L3 recomendación agosto 2026, RFC5280/9525 y TLS RFC9846 julio 2026 (obsoleta 8446). No seguridad absoluta. Distinguir certificado, acuerdo ECDHE, firma transcript y HMAC Finished; flujo completo típico sin PSK, 0RTT, HRR, ni autenticación cliente.

Reproducción: Manim CE 0.19, -r 540,960 --fps 24; escenas EP094, EP095, EP096 en auth_v3.py individualmente. Copiar vídeos a videos/. Ejecutar python cs035.py, python qa_auth_v3.py (requiere fuente y evidencia repo recuperadas), python contacts.py. Narración/música autorizada/mezcla posterior pendientes.
