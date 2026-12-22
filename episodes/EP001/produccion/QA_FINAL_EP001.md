# EP001 · Decisión de QA y mezcla final · 22/12/2026

**Decisión de QA: EP001 aprobado para publicación.** Posteriormente se confirmaron ambas publicaciones; ver [recibos](PUBLICACION.json). Primer episodio aprobado (1/29). La revisión perceptiva fue **automatizada sobre señal de audio real**, con modelos y controles; no hubo escucha humana ni se aprobó solo por mediciones. [Salidas literales, controles y evidencia estructurada](QA_FINAL_EP001.json).

## Variante aprobada

| Control | Resultado |
| --- | --- |
| MP4 privado | Variante Newer Wave atenuada; 3.270.781 bytes. SHA-256 `7d570c661ce8f86f02ae3c3b21ade73c2232036dc66cadf04f18ef00738635a6`. |
| Imagen | 66,000 s, 1.980 cuadros, 1080 × 1920, H.264 a 30 fps; decodificación completa. Conserva el stream de imagen de las 12 escenas revisadas (rigor, animación, legibilidad y marca): MD5 H.264 `5f8c2c6751bf97affc86266b87fdeac2`. |
| Audio | AAC mono a 48 kHz, voz Orpheus Rioplatense 1795 masculina de catálogo; WAV vocal sin cambios (SHA-256 `601d2dc571375576a3d3755161328772c9f9abde15601c42781907ca5f9abd78`). *Newer Wave*, Kevin MacLeod, CC BY 4.0, primeros 66 s. Ganancia del fondo 0,87 (≈ −1,21 dB), con −18,1 LUFS integrados, −1,8 dBTP medido y voz 23,8777 dB RMS por encima de la música durante habla. |
| ASR final | WER de palabras 1,80 % (2 ediciones/111; única separación «Medimos» → «Me dimos»); 11/12 escenas exactas por palabras y 12/12 (555/555 caracteres) después de normalizar sin espacios. Sin divergencia textual de contenido; no es WER cero. |
| Atribuciones | [Fuentes y derechos](FUENTES_Y_DERECHOS.md); no se redistribuyen pesos ni corpus; el MP3 fuente no se publica en GitHub ni redes. La compatibilidad documental no garantiza derechos de terceros. |

## Revisión perceptiva automatizada: evidencia y límites

- **Música y mezcla:** CLAP favoreció synthwave enérgica e instrumental sin canto en las seis ventanas del recorte. [MiDashengLM 0.6B](https://huggingface.co/mispeech/midashenglm-0.6b-fp32/tree/3969e451d1c62618089c1135fe4c58ed33af2457) describió un narrador masculino y electrónica en 6/6 ventanas de la mezcla inicial. Con pista sola describió bajo, sintetizadores y ritmo bailable. Una consigna dirigida inventó música sobre voz sola; la de prominencia señaló batería o ritmo en dos de tres ventanas a pesar de la separación de niveles. No se usó como detector fiable de dominancia.
- **Alerta a 45 s:** el descriptor neutral reportó ruido/distorsión en la mezcla inicial. DNSMOS estimó SIG 3,617 para voz sola y 3,621 para mezcla; BAK 4,136 en voz sola y 2,105 en mezcla, sensible al fondo musical deliberado. MiDasheng describió voz sola clara con distorsión mínima en 45 y 54 s, y ante la consigna comparativa describió voz más electrónica en ambas mezclas a 45 s sin afirmar distorsión. A 54 s etiquetó erróneamente francés en ambos cortes; el ASR final reproduce el guion en español. Las respuestas aisladas no se trataron como diagnóstico.
- **Voz regional:** las medianas de F0 por frase (106,2–130,1 Hz), el análisis de inteligibilidad y el CommonAccent reconstruido complementan el audio directo. CommonAccent favoreció la clase rioplatense en 4/4 grupos de EP001 con GELU y ReLU, y acertó 5/6 en controles GELU. Es evidencia corroborativa, no clasificación oficial ni prueba de origen, identidad personal o juicio humano de acento.
- **Elección:** se aprobó la variante atenuada por la convergencia de controles, menor fondo y mayor margen de pico, sin cambiar la imagen ni la voz. La suite en `5caf41a` tuvo 99 pruebas (96 pasan, 3 omitidas), que no sustituyen la evaluación audiovisual.

## Reproducción

Usar el MP4 privado de la revisión Newer Wave inicial (SHA-256 `acaadf4c9cd6cab656a29b223289cc0b991074c25442e8ce152829832cd2da98`) con sus WAV originales de narración y música, PCM mono 24 kHz. El script recombina stems, cuantiza PCM, normaliza con I=−16 / TP=−2 / LRA=7 y copia H.264 sin reencode; no sobrescribe artefactos existentes.

```bash
python -m scripts.ajustar_mezcla_ep001 \
  --video /ruta/Intellecta_EP001_PID_Newer_Wave_revision.mp4 \
  --voz /ruta/narracion.wav --musica /ruta/musica.wav \
  --ganancia-musica 0.87 --objetivo-pico-dbtp -2 \
  --salida /ruta/EP001_final.mp4
```

El hash verifica la edición aprobada. Volver a medir si cambia el codificador o los insumos. El MP4 y los stems se conservan fuera de GitHub. EP002 no se inicia hasta registrar la gestión de ambos destinos; aprobación no equivale a publicación confirmada.

**Actualización posterior al QA:** publicado el 22/12/2026 a las 02:43 AR en los dos destinos. [Registro verificable de publicación](PUBLICACION.json); el estado anterior de pendiente correspondía al instante de aprobación.
