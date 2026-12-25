# EP042 — Modos de operación de AES · QA final v3 PASS

25/12/2026. 89,9666667 s, 2699 frames, H.264/AAC, 1080×1920 30 fps. 3.082.982 bytes; SHA-256 `c64f5c866181d3e4de56a2644e9dba6e6622f5b91980974f8e52aad9665e1568`.

- NIST SP 800-38A/38D, ECB/CBC/CFB-128/OFB/CTR: cinco vectores y OpenSSL; GCM: modificación de AAD rechazada. Confidencialidad no equivale a autenticación; condiciones de IV / contador / nonce correctas.
- Ocho fotogramas finales v3 exactos, aprobados 24/12 23:32 AR. Animación localizada en conexiones de los diagramas preserva fórmulas y nombres. Máximo MAE decodificado 1,5463 en zona de contenido. Se inspeccionaron fotogramas intermedios y subtítulos sin cubrir ecuaciones.
- Orpheus Rioplatense 1795 male, 22/22 tomas validadas y 22/22 ASR AAC small/medium después de retoma de contador. Correlación mínima AAC 0,999906; subtítulos máx. 18,62 caracteres/s y 1,833 s mínimo, dos líneas. F0 mediana por cue 96,22–134,12 Hz.
- Audio: -20,21 LUFS, -1,95 dBTP; separación activa voz/música 22 dB. CLAP mezcla 6/6 narrador masculino sobre instrumental electrónica; música aislada 6/6 favorece synthwave entre tres géneros instrumentales, 4/6 en conjunto de etiquetas; dos falsas clases de voz en stem musical conocido. DNSMOS OVRL 2,997 frente a degradada 1,698. Clasificadores limitados; no se afirma escucha humana ni certificación de acento.
- Grabaciones autorizadas de Kevin MacLeod, Eighties Action CC BY 4.0, tramos inéditos 0–29, 79–99, 141–170 s; Brain Dance CC BY 4.0, 0–11,9666667 s. Adaptación por montaje, nivel y fundidos; atribución en video y documentación. No se descargó música nueva ni se repetió tramo.
- Duración editorial 60–90s cumplida. Se contrastó contra CS012 y EP038: el foco es el encadenamiento y modo concreto, no repite primitiva AES ni mapa general de criptografía.
- Decodificación completa PASS. QA técnico y perceptivo automatizado, no escucha humana. Publicación todavía se comprueba por separado.

Ver `qa_final/`, `SRT_FINAL.srt` y runtime_fuentes; mover a estado publicado solo al verificar dos recibos y archivo privado Drive.
