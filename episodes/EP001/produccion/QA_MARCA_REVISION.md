# EP001 · QA de la revisión privada con marca · 22/12/2026

Artefacto privado: `Intellecta_EP001_PID_marca_revision.mp4` (3.263.976 bytes; SHA-256 `6ad3c5717771f2c6aee506e9494bf21f94f64d9dd76b62c1c9c26b17ce578e7e`). Este documento no contiene ni distribuye el MP4. [Evidencia estructurada](QA_MARCA_REVISION.json).

## Comprobaciones

| Control | Resultado |
| --- | --- |
| Imagen y archivo | 66,000 s; 1080 × 1920; H.264 a 30 fps, 1.980 cuadros, yuv420p; AAC mono a 48 kHz. Decodificación integral sin errores. |
| Inspección visual | **Aprobada para esta revisión**: se inspeccionaron 12 escenas, con marca correcta y texto legible. No es aprobación del episodio completo. |
| Igualdad del audio exportado | La revisión previa y la revisión con marca produjeron el mismo MD5 `9958643b6226e1245d0c2e3b1a4a81b9` al leer solo el stream AAC en modo copia; los MP4 completos tienen SHA-256 distintos. |
| ASR y mezcla técnica | Coincidieron 111/111 palabras normalizadas del guion. Mezcla integrada −18,00 LUFS, pico verdadero −1,24 dBTP; la voz quedó 23,94 dB RMS por encima de la música durante el habla. |
| Análisis de voz | 12 frases; medianas de F0 de 106,2 a 130,1 Hz, ritmos de 112,5 a 225,6 palabras/min y ninguna muestra recortada detectada en la voz analizada. No acredita acento, naturalidad ni percepción de género. |
| Calidad predictiva sin referencia | [Microsoft DNSMOS P.835](https://www.microsoft.com/en-us/research/academic-program/deep-noise-suppression-challenge-icassp-2023/), [revisión fijada](https://github.com/microsoft/DNS-Challenge/tree/785ab12275d5cf9341c5e946b0eee9f8825ece3b/DNSMOS): 34 ventanas de voz con pausas cortas. Promedios SIG 3,633, BAK 4,156, OVRL 3,405; OVRL mínimo 3,271 y percentil 10 de 3,316. Un control degradado por ruido sintético obtuvo OVRL promedio 1,828. Son predicciones de calidad de la voz, no una escucha humana, prueba de acento ni evaluación de la mezcla musical final. |

## Acento: evidencia exploratoria, no aprobación

La ruta estándar de [CommonAccent para español](https://huggingface.co/Jzuluaga/accent-id-commonaccent_xlsr-es-spanish) no quedó validada: el cabezal del checkpoint no coincide con el YAML. Se cargó estrictamente el encoder y se reconstruyó un cabezal de dos capas 1024 × 1024 a partir de los pesos. Se probaron activaciones propuestas; el [artículo original, figura 2](https://www.isca-archive.org/interspeech_2023/zuluagagomez23_interspeech.pdf), muestra FFN con GELU, pero eso no garantiza que la reconstrucción reproduzca la inferencia oficial.

Con ReLU y GELU, dos controles públicos etiquetados de México y España peninsular recuperaron el origen esperado en estas muestras. Los cuatro grupos del EP001 quedaron en la clase rioplatense en ambas variantes:

| Tomas | Puntaje ReLU | Puntaje GELU |
| --- | ---: | ---: |
| 1–3 | 0,803 | 0,916 |
| 4–6 | 0,742 | 0,915 |
| 7–9 | 0,855 | 0,922 |
| 10–12 | 0,792 | 0,922 |

Con identidad y tanh los controles y los grupos cambiaron a otra clase; se conservan esos resultados en el JSON. Una segunda reconstrucción, más cercana al orden de la figura 2 (FFN temporal Lineal–GELU–Lineal antes del agrupamiento temporal), no reconoció correctamente los controles de México y España. Ninguna reconstrucción cuenta como validación oficial. Los puntajes son salidas de pruebas no calibradas; no equivalen a probabilidad de acierto. La clase rioplatense agrupa varios territorios y no demuestra un acento argentino específico. El resultado es corroborativo; no reemplaza una evaluación perceptiva.

**Estado: cuarentena.** Mantener Orpheus Rioplatense 1795 `male`. Falta revisar mediante escucha perceptiva el acento, la pronunciación, la naturalidad y la mezcla final. No publicar ni retomar otro episodio mientras EP001 no apruebe sus controles.
