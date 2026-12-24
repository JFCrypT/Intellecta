# EP008 v1.0 · QA preproducción
- p=23 primo; g=5 genera los 22 elementos no nulos. Exponentes privados a=6, b=15.
- 5^6=15625=23×679+8; A=8, B=19. Z_A=19^6 mod 23=2, Z_B=8^15 mod 23=2.
- Identidad verificada por enumeración de 441 pares de exponentes en [model.py](model.py). Ejemplo explícitamente inseguro: búsqueda exhaustiva recupera a=6. Las condiciones DLP y CDH no se afirman equivalentes.
- Cotejo primario: FUENTES.md. No afirmar seguridad poscuántica; DH no cifra ni autentica por sí solo; protocolo autentica, deriva claves y usa AEAD.
- Fotogramas 1080×1920, logo oficial, 7 escenas; revisar manifest SHA-256. Animación prevista de tokens, recorrido de restos, intercambio y flujo de clave. SRT provisional se reajustará a voz real.
- Aprobación visual del propietario aún pendiente. No existe voz ni MP4 de EP008; no iniciar producción final sin aprobación.
