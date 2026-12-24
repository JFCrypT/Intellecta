# QA de preproducción v1.0 · 24/12/2026
- Logo coincide con GitHub (blob 85dcd34ee614df475ce71420961b90eb7650cf49). Siete PNG originales 1080×1920; revisar manifiesto.
- Modelos: NumPy 2.3.5 PASS, GNU Octave 9.4.0 PASS (exit 0; mensaje final de limpieza del intérprete, no un error de cálculo). Igualdad exacta de M, T y R para ambos; cambio de base, invariantes y tracción comprobados con tolerancia 1e-12.
- La contracción utiliza el producto interno euclídeo para identificar covector y vector; las escenas no generalizan a bases no ortonormales. Uso computacional de tensor como array distinguido explícitamente.
- Fuente teórica UC Davis, MIT, ETH; referencia oficial NumPy y Octave en FUENTES.md. Sin reproducción de material de terceros.
- Siete escenas con componentes dinámicos comprobados; duración provisional ~80 s, 37 caracteres máximo por línea, ≤16.51 CPS estimados. SRT provisional, se ajustará a voz real tras aprobar.
- Estado: espera aprobación editorial expresa. Sin voz, música, montaje ni publicación final.

## Cotejo final v1.1, por solicitud del propietario
Cotejo de citas y ecuaciones ETH A.20–A.21, MIT 3.5 y UC Davis 701.21–701.29; NumPy, GNU Octave y PyTorch documentación oficial. 100 productos tensoriales y contracciones de vectores enteros aleatorios exactos frente a triple bucle, 100 verificaciones de covariancia de la tracción con normales aleatorias (máx. error 8,89e−16); traza 8, determinante 12 y autovalores 2,6 invariantes. Octave 9.4.0 reejecutó ejemplo v1.1 y todas las aserciones, exit 0. Se ajustaron escenas 4 (normal unitaria, ejemplo 2D) y 7 (construcción de ambas capas desde las componentes reales de c, sin constantes fijas). Se precisó el gancho y el texto de la normal. PASS teórico. Pendiente visto bueno visual de v1.1.
