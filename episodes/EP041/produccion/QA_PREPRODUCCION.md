# QA de preproducción v1.0 · 24/12/2026
- Logo coincide con GitHub (blob 85dcd34ee614df475ce71420961b90eb7650cf49). Siete PNG originales 1080×1920; revisar manifiesto.
- Modelos: NumPy 2.3.5 PASS, GNU Octave 9.4.0 PASS (exit 0; mensaje final de limpieza del intérprete, no un error de cálculo). Igualdad exacta de M, T y R para ambos; cambio de base, invariantes y tracción comprobados con tolerancia 1e-12.
- La contracción utiliza el producto interno euclídeo para identificar covector y vector; las escenas no generalizan a bases no ortonormales. Uso computacional de tensor como array distinguido explícitamente.
- Fuente teórica UC Davis, MIT, ETH; referencia oficial NumPy y Octave en FUENTES.md. Sin reproducción de material de terceros.
- Siete escenas con componentes dinámicos comprobados; duración provisional ~80 s, 37 caracteres máximo por línea, ≤16.51 CPS estimados. SRT provisional, se ajustará a voz real tras aprobar.
- Estado: espera aprobación editorial expresa. Sin voz, música, montaje ni publicación final.
