# EP038 · QA final v1.2 — PASS

24/12/2026. Corte final 112,133333 s, 3364 fotogramas, 1080×1920 a 30 fps, H.264/AAC. 4.672.300 bytes, SHA-256 `7db274f66dd2e7b0cd7c271c50afd362793767db3ed2d9f20d5edadacd120f92`.

- Teoría: 40 estados NIST, 120 bloques/descifrados OpenSSL; [QA previo](QA_PREPRODUCCION.md). AES simétrico por bloques, expansión de claves, 10/12/14 rondas según clave y omisión de MixColumns en última ronda. Los modos quedan en EP042.
- Diseño: diez escenas con fuente exacta, primeros nueve SHA preservados en v1.2; MAE máximo decodificado 1,868; movimiento verificado.
- Voz: Orpheus Rioplatense 1795 male. 24/24 cues originales verificados por ASR; AAC 21/24 small, tres retomas resueltas con medium, 24/24 tras normalización. Retomas semánticamente equivalentes y revisión de contexto; correlación mínima AAC 0,998877.
- Subtítulos: 32 cues, 1,933 s mínimo, 19,86 caracteres/s máximo, 41 caracteres por renglón.
- Música: Neon, Scott Buckley, original autorizado, intervalo inédito 135–247,133333 s. CC BY 4.0, atribución en cierre. Separación activa voz/música 22,01 dB; -20,2 LUFS y -2,0 dBTP. CLAP fuente 6/6 y mezcla 6/6; falsos positivos en los controles de stem de menor amplitud. Correlación del stem musical 0,99999894. DNSMOS OVRL 3,045 vs control degradado 1,670. F0 98,96–145,37 Hz.
- Decodificación completa PASS. Revisión técnica y perceptiva automatizada, **no escucha humana ni certificación de acento**.

Evidencias: [JSON final](qa_final/QA_FINAL_EP038.json), [SRT](SRT_FINAL.srt), scripts de [runtime](runtime_fuentes/README.md), [créditos](CREDITOS.md).
