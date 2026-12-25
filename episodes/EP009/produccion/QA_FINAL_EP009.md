# EP009 — PWM · QA final v3 PASS

25/12/2026. 60 s, 1800 frames, 1080×1920 a 30 fps, H.264/AAC, 2.041.768 bytes, SHA-256 `89efcc20ad778d79475e0ee97c2377d4a4a402f5f9771b7c49547ea4088f562a`.

- Modelo 0–5 V, T=1ms, f=1kHz ideal, D=0,25/0,5/0,75, media 5D y RMS 5√D. RC tau=10 ms, régimen periódico, 100000 muestras por período, solve_ivp independiente máx. error 1,2254e−11 V, rizado 0,1249715 Vpp en D=.5, resistencia 100 Ω: 0,125 W. Arduino documentado; analogWrite en pin compatible y resolución 8 bits, sin afirmar que 1 kHz sea frecuencia de placa. Cotejo cátedra PWM/PDM previamente registrado. `QA_MODELO_v3.json` y `FUENTES.md`.
- 6/6 fotogramas v3 exactos y 6/6 escenas con movimiento de contenido; MAE máximo 1,55554; contacto visual revisado, t_ON como subíndice o texto de código, sin recortar fórmula. Visual aprobado intacto, secuencia y diferencias media/RMS correctas.
- Voz Orpheus Rioplatense 1795 male, 16/16 tomas y 16/16 ASR AAC; correlación mínima 0,999913, máximo 18,276 CPS, mínimo 2,4333 s. F0 mediana por cue 95–139 Hz.
- Mezcla −20,27 LUFS, −1,97 dBTP, relación activa 22 dB; CLAP 6/6 narrador masculino con electrónica y 6/6 música instrumental synthwave. DNSMOS OVRL 3,049 vs degradada 1,685. Revisión perceptiva automatizada, no escucha humana ni certificado de acento.
- Nowhere Land y Voltaic, Kevin MacLeod, grabaciones autorizadas existentes, intervalos inéditos 95–132 y 0–15/174–182 s, sin nueva descarga. Créditos visibles y en repo; sin repetición de fragmentos.
- Duración editorial cumplida; decodificación completa PASS. Ver `qa_final/`, `runtime_fuentes/`, `SRT_FINAL.srt`. Publicación y Drive se verifican aparte.
