# EP039 — Transformada de Fourier y FFT · QA final v3 PASS

25/12/2026. 79,966667 s, 2399 frames, 1080×1920 a 30 fps, H.264/AAC, 2.768.188 bytes, SHA-256 `c7a70f8666acc1e491fd01df6cf607d47f5ab434be45fe0089d0df189501f58a`.

- DFT directa y FFT: error máximo 3,3011e−14; señales 8 y 24 Hz, amplitudes 1 y 0,5, N=256 y fs=256 Hz, Δf=1 Hz. Integral, DFT, radix-2, escala asintótica y reconstrucción correctamente distinguidas. Ver fuentes y model.py.
- Siete fotogramas v3 exactos y siete escenas con movimiento explicativo. MAE decodificado máximo 1,4053; inspección visual de siete fotogramas intermedios, fórmulas y subtítulos separados.
- Orpheus Rioplatense 1795 male, 19/19 tomas y 19/19 ASR AAC validadas con small/medium. Correlación mínima AAC 0,999913; subtítulos máximo 18,061 caracteres/s, mínimo 2,067 s, dos líneas. F0 mediana 109–153 Hz.
- Audio -20,38 LUFS, -1,87 dBTP; separación activa voz/música 22 dB. CLAP mezcla 6/6 narrador masculino con instrumental electrónica; stem musical 5/6 synthwave y una ventana dudosa. DNSMOS OVRL 3,024 frente a degradado 1,696. Clasificadores limitados; no se afirma escucha humana ni certificación del acento.
- Grabaciones autorizadas de Kevin MacLeod, Exit the Premises y Nowhere Land; cortes inéditos 0–15 y 164–210 s; 0–15 y 91–94,9667 s, respectivamente. Atribución visible y documentación; sin descarga de música externa ni repeticiones.
- Duración editorial 60–90 s cumplida; contenido aplicado mediante análisis espectral, no ficha de consulta narrada.
- Decodificación completa PASS. Ver `qa_final/`, `runtime_fuentes/` y `SRT_FINAL.srt`. Recepción de publicación y Drive se verifican aparte.
