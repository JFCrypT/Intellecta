# Revisión didáctica de los doce ciclos · v2.0

## Decisión del propietario

**Criterio didáctico obligatorio · 24/12/2026, 19:42 AR:** El propietario solicita que los fotogramas y videos sirvan también para estudiar y preparar exámenes, no solo para divulgación. Mostrar en cada escena el nombre inequívoco del tema y el subtema/operación con jerarquía legible; no usar únicamente ganchos o siglas pequeñas. Incluir definición conceptual mínima, notación y variables, expresiones matemáticas completas con hipótesis/unidades cuando corresponda, procedimiento y ejemplo o aplicación concreta con resultados. En temas conceptuales o industriales, definir términos y mostrar un caso realista; no forzar fórmulas irrelevantes. Mantener visualizaciones, animaciones originales y rigor de cátedra/bibliografía; no convertir el video en una lista superficial ni saturar de texto. Revisar legibilidad móvil, evitar solapamientos y que subtítulos/fondos tapen fórmulas. Corregir narración/guion y subtítulos cuando el cambio de contenido lo requiera. No introducir datos privados. La tanda v1.0 no fue aprobada; presentar v2.0 completa para aprobación explícita antes de producción final. No publicar nada en espera de esa autorización. Las piezas anteriores aprobadas y sin cambios mantienen su estado.

## Resultados y QA

- 36 videos, 223 fotogramas representativos 1080×1920 RGB. 175 fotogramas con fórmula nueva o explicitada; los demás definen conceptos y aplicaciones concretas sin fórmulas artificiales. Se revisaron los modelos y referencias, con 36 modelos ejecutados correctamente. En EP024 aún falta ejecutar Lean nativo y controles de pruebas falsas/incompletas antes de producción definitiva.
- Título persistente del tema, título del paso, definición breve, preservación proporcional del diagrama, expresión matemática tipografiada con fondo transparente y aplicación concreta; tamaños acotados por medidas de píxeles. Revisión visual de muestras de cada tema y las cinco placas CS020.
- Modos AES: nombres ECB, CBC, CFB-128, OFB, CTR y GCM explícitos, operaciones y requisitos IV/nonce, vector NIST. Fourier: integral continua, DFT, FFT, muestreo, ejemplo 8/24 Hz, magnitud unilateral e IFFT. Euler/RK4: problema inicial, regla explícita, cuatro pendientes, ejemplo numérico, error y costo. Los demás temas reciben el mismo criterio, apropiado a su alcance.
- CS020 v2.0: cinco placas RGB 1080×1350, ejemplos rectángulos izq./der., trapecio, Simpson y PID digital; pruebas en verificar.py.
- 12 PDF con marcadores por episodio; 228 páginas, imágenes RGB exactas frente a PNG verificados también al descargar las copias guardadas. SHA de fuente y entrega en manifiesto v2.0 (el PDF alojado puede añadir metadatos al archivo sin cambiar imágenes).
- 180/223 gráficos cambian comprobando subfotogramas u=.4 y .75; los demás son paneles estáticos representativos, no se los acredita como animación gráfica. En montaje final validar transiciones y movimiento útil, sin sacrificar tiempo de lectura. No se generó voz, música ni video final; los subtítulos definitivos deberán ajustarse a una zona segura sin tapar fórmulas y ejemplos, retirando el pie de marca si se necesita.
- Archivos v1 históricos conservados como fuentes de diagramas: no usar el renderer anterior para entrega. En EP033 se corrigió condición del régimen subamortiguado 0<ξ<1; la captura histórica mantiene su registro original.

## Reproducción local

Python, Pillow, Matplotlib, NumPy y dependencias de cada modelo, fuentes Inter; PyMuPDF (fitz) para los paquetes PDF. Los medios de salida no se versionan.

    export INTELLECTA_FONT_DIR="$(bash scripts/preparar_fuentes.sh)"
    export MPLCONFIGDIR=/tmp/intellecta-revision-mpl
    python episodes/EP042/produccion/render_v2.py build/review_v2/frames/EP042
    # Repetir para los 36 IDs del manifiesto y CS020 con su generar.py.
    python scripts/armar_lote_revision_didactica.py --build build/review_v2

Cada render_v2.py usa revision_didactica.json, src/produccion/revision_didactica.py y renderer histórico para los diagramas. Para producción final utilizar **frame(i,u) de render_v2.py**, respetar escena aprobada y contrastar hashes de FOTOGRAMAS_SHA256_v2.0.txt. No confundir aprobación visual con QA final ni presentación con aprobación. Los 12 ciclos v2.0 se presentaron para revisión; esperar decisión explícita de José y registrar los ID/versiones aprobados. La cadencia 3+1 y archivo privado Drive no cambian.
