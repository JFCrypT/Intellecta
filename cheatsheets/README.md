# Intellecta — Cheat sheets

Reserva privada revisada: 16 IDs, 74 láminas, pendiente de aprobación visual del propietario. [Auditoría de cátedra](AUDITORIA_CATEDRA.md) e [índice de hashes](INDICE_REVISION.json). No implican aprobación ni publicación. Véase [catálogo](../docs/CATALOGO_CHEATSHEETS.md).

- Cada carpeta CSxxx contiene el generador, el QA técnico y el manifiesto de hashes del corte presentado. Los PNG, PDF y ZIP se mantienen en respaldo privado y no se versionan.
- Reproducción: Python 3, Pillow, NumPy, SciPy, Matplotlib, SymPy, cryptography, reportlab y pypdf. Configurar INTELLECTA_FONT_DIR con directorio que contenga Inter-Regular.otf e Inter-Bold.otf, o Inter_400Regular.ttf e Inter_700Bold.ttf (fuente Inter, SIL OFL). Se reutiliza el PNG de identidad oficial ya versionado; no cambiarlo.
- Ejecutar los generadores desde su carpeta de trabajo, con `python generar.py`, `python generar_cs002.py`, `python generar_cs009.py` o `python render.py` según corresponda. Los QA.md identifican las pruebas específicas. Para QA común ejecutar `python QA_control.py` según su interfaz y `python validar_reserva.py CS001 ... CS016` con los PNG generados. El QA no afirma simulación física ni prototipo.
- `preparar_revision.py` produce PDF y ZIP privados de la reserva; no publicar las imágenes sin aprobación expresa. No incluir estos productos en Git.
- Formato común 1080×1350 RGB; hasta 10 páginas por pieza para el mismo carrusel en ambos destinos. Según [Buffer: medios](https://support.buffer.com/en-us/articles/attaching-images-videos-and-other-media-to-your-posts-eudySt0TnS), TikTok acepta hasta 10 imágenes y los carruseles de Instagram hasta 20; [especificaciones](https://support.buffer.com/en-us/articles/ideal-image-sizes-and-formats-for-your-buffer-posts-JxHNGZFvf9). Verificar en cuenta real al publicar, sin simular vídeo ni duplicar.

Candidatas presentadas el 22/12/2026. La reserva aprobada tendrá publicación individual después de cada tres videos. CS001 es la primera tras EP030; EP014 sigue en orden una vez cumplida la transición.

## Estado de revisión gráfica (22/12/2026, 20:00 AR)

Revisión de cátedra completada: reserva CS001–CS016 de 74 PNG, 16 piezas; corregidos CS001, CS002, CS008, CS009 y CS010; nuevas CS015–CS016. Las otras nueve piezas mantienen su versión. Cotejo de fuentes y límites explícitos en AUDITORIA_CATEDRA.md. 43 PNG de piezas modificadas/nuevas regenerados con SHA idéntico; 74 PNG decodificados y verificados. No se publicó ni se aprobó ninguna lámina; esperar revisión visual de la versión vigente.
