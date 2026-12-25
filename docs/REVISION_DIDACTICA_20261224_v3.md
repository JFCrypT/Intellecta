# Revisión integral v3.0 — 24/12/2026

El propietario solicitó correcciones a las 22:32 AR y un nuevo control bibliográfico. La v2.0 no está aprobada; la v3.0 debe aprobarse explícitamente **antes de producir o publicar**. No se ha producido audio, música ni MP4 nuevo. Se mantienen 13 videos y 8 fichas ya publicados.

## Correcciones observables

| Pieza | Cambio y verificación |
|---|---|
| EP050 Arduino | Código completo .ino en 2 fotogramas dedicados (inicialización y ciclo de cálculo). `micros()`, intervalo real, muestra anterior, acumulación trapezoidal y salida serial. C++11 ejecutado con reloj simulado regular e irregular; integral 1,5 rad·s y contribución 3 V en el ejemplo. Sin placa física/AVR; no es PID de planta completo. |
| EP044 BJT | En vez de una exposición superficial: DC, punto Q, equivalente híbrido π y h, emisor/base/colector común y parámetros; 31 cargas × 3 topologías. |
| EP047 MOSFET | DC, Q, modelo incremental Norton/Thévenin y fuente/puerta/drenador común; 31 cargas × 3 topologías y 31 equivalencias. La prueba de examen recuperada es JFET–BJT, no se afirma que NMOS fuera evaluado; modelo NMOS cotejado con diapositivas. |
| EP031 Filtros | Normalización `s_n=s/ω_c`, desnormalización, funciones Sallen–Key PB/PA con coeficientes a_i,b_i, cascada pasa banda, ramas paralelas/sumador rechaza banda, dos células de 2º dan 4º y cuatro dan 8º. Ejemplo Chebyshev 3 dB con PA 3 kHz + PB 10 kHz. 4.806 comprobaciones. |
| EP016 Hodge | Descomposición con orden consistente; un mapa de clase hacia clases racionales de Hodge, pregunta de sobreyectividad en bloque único. Hipótesis variedad lisa proyectiva y codimensión. |
| EP025 ICS | Purdue nivel 0 a 5 (extensión) y DMZ 3.5 opcional en frontera 3/4; diferencia modelo funcional de zonas/conductos ISA/IEC 62443. |
| EP009 PWM, CS010 v1.3 | t_ON/t_OFF en textos, ecuación y gráfica; subíndice matemático donde corresponde. Nueva ficha de 2 placas, reemplaza candidata anterior sin publicación. |
| EP042, EP039, EP046 | GCM: J0, H, AAD/longitudes, tag 128 bits y validación; Fourier: frecuencia angular, mariposa y espectro unilateral con hipótesis; ML-KEM: recifrado/rechazo implícito correcto. |
| EP002, EP004, EP005, EP006, EP010, EP033, EP043 | Circuitos: condiciones 0−/0+/∞, α y ξ; Kalman hipótesis de ruido; muestreo antialias; búsqueda binaria distingue inspecciones de comparaciones; Newton no promete convergencia; modelos ξ=0 y característica; Bode pendiente asintótica. |
| EP024 Lean | Ejecución nativa 4.37.1: prueba correcta aceptada, falsa rechazada, prueba incompleta detectada por sorryAx. Conservar fotogramas exactos. |

El cotejo recuperó, entre otros, material de filtros activos pp.19/24 e informe Chebyshev pp.10–12/tabla 4, examen original de pequeña señal pp.1–2, diapositivas 70–79 y 122–132, conversación de preparación, guías de control/cálculo numérico, código de integración del proyecto de péndulo, programa de Análisis III y textos de Fourier. No se publican las fuentes privadas ni se menciona la institución en las piezas. Los alcances sin evidencia de cátedra específica (Kalman, Z, parte de computación, IA, problemas matemáticos) se tratan como temas complementarios con bibliografía primaria; **no** se atribuyen a una evaluación. Cada `FUENTES.md` documenta fuentes consultadas y límites verificables. Cotejo externo según el tema: NIST, IETF, ISA, organismos oficiales Clay, MIT OCW, materiales universitarios, documentación de fabricante.

## QA preproducción

- 36/36 modelos ejecutados por bloques temáticos, con resultados registrados en cada episodio. Lean nativo, C++ de sketch y verificación de filtros adicionales.
- 224 fotogramas de videos (175 con expresión matemática), 7 láminas (CS010 y CS020) y 12 PDF completos. Se modificaron 47 fotogramas de 17 videos respecto a los hashes anteriores, incluyendo una escena nueva en EP050; ambas láminas de CS010 también cambiaron. 231/231 imágenes reabiertas y contrastadas píxel a píxel en PDF. 49 páginas de cambios extractadas sin repetir las que permanecen idénticas. 49/49 PNG RGB exactos verificados al descargar los tres PDF entregados al propietario.
- La detección de 155/224 cambios de píxeles en el contenido excluye marcadores decorativos conocidos y **no** acredita la calidad de animación. Al producir, validar semánticamente las animaciones necesarias, tiempo de lectura y subtítulos. Mantener el fotograma final aprobado.
- 148 pruebas de repositorio: 145 aplicables PASS, 3 omitidas. [Reserva de fichas](REVISION_RESERVA_CS_20261224.md): 51/51 PNG de diez fichas ya aprobadas se regeneraron con SHA exacto; no requieren nuevo OK. CS020 candidata v2.0 se mantiene exacta. CS010 v1.3 exige aprobación nueva.
- Manifiesto de revisión [v3](APROBACION_VISUAL_LOTES_20261224_v3.json) y QA_RENDER_v3.json por episodio. Para reproducir usar `render_v3.py`, no v1/v2. Los manifiestos anteriores quedan como historial (reproducir v2 mediante commit histórico).
- Orden estricto vigente tras nuevo OK: EP042 → EP039 → EP040 → CS006 y restantes ciclos de catálogo. Publicar cada pieza en ambas redes, archivo individual Drive y recibos, sin pagos ni duplicados. Entregar al propietario, al cierre de todo el ciclo autónomo, bloque de actualización del repositorio local (`git pull --ff-only origin main` desde su checkout de Intellecta), sin operar su computadora.

## Reproducibilidad

```bash
export INTELLECTA_FONT_DIR="$(bash scripts/preparar_fuentes.sh)"
python episodes/EP050/produccion/render_v3.py build/review3/frames/EP050
python scripts/armar_lote_revision_v3.py
python scripts/resumir_cambios_v3.py
python -m unittest discover -s tests
```

Los dos scripts PDF requieren imágenes regeneradas por episodio y las fichas exactas CS010/020 bajo build/review3. Solo se versionan fuentes, pruebas y registros; imágenes/PDF fuera de Git. No se modifica la tanda publicada ni se inicia producción mientras se espera aprobación.
