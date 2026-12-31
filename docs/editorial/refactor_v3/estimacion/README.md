# Estimación y algoritmos · refactor v3

Preliminares silenciosas para aprobación. No publicadas ni constituyen master de voz o música. Manim CE 0.19.0, vertical 540×960, 24 fps. CS011 estático 1080×1350 (4 láminas).

| Pieza | Contenido | Duración |
|---|---|---:|
| EP004 | Kalman, estimador escalar: 61 muestras sintéticas y predicción/corrección | 25,67 s |
| EP005 | Muestreo y aliasing: 3/15 Hz, 12 Hz, Nyquist y filtro RC | 24,21 s |
| EP006 | Búsqueda binaria: 16 valores ordenados, objetivo 29 | 20,17 s |
| CS011 | UART, SPI, I²C y CAN; topologías y tramas originales | 4 láminas |

Fuente exacta: checkpoint Library identificado por SHA256 6e70cd23db43a09e55c169a6bd54994e1412e19abb62176a37b081981a97ed42 (ZIP y extracción comprobados). Los modelos numéricos se reproducen mediante modelos y verificaciones independientes, no se inventan resultados de hardware.

## Reproducción
Con Manim CE 0.19, NumPy, Pillow, ffmpeg y ffprobe:
```sh
python -m manim -r 540,960 --fps 24 --disable_caching estimacion_v3.py EP004 EP005 EP006
python cs011.py
# Tras copiar los MP4 de Manim a videos:
python qa_estimacion_v3.py
```

## Auditoría
- `qa/QA_Estimacion_v3.json`: referencias oficiales y académicas, trazabilidad, resultados cuantitativos, hashes y comprobación de decodificación completa (1681 fotogramas).
- `qa/QA_VISUAL_Estimacion_v3.json`: 54 imágenes de muestra revisadas más cuatro láminas; contactos y archivos individuales adyacentes.
- Las fuentes comprenden Welch/Bishop, MIT 6.003, MIT 6-101, Princeton Algorithms 4e, Microchip, NXP UM10204 y CAN in Automation.
- No se declara validación física ni una garantía matemática universal basada sólo en simulación finita.

Para producción final, narración y música autorizadas, sincronización y QA audiovisual posterior quedan pendientes de la siguiente etapa.
