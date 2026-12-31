# MD03 v3.0 — Planaridad y coloración
Preliminares visuales silenciosas, no másteres finales.

## Entregables
- EP106: cruce de K₄, redibujo exterior exacto del ejemplo de clase, modelo tetraédrico con rotación real xyz/proyección explícitamente ilustrativa, K₅ y K₃,₃ con las desigualdades necesarias y sus hipótesis. El dibujo cruzado no basta para decidir planaridad.
- EP107: grafo cubo Q₃, ejemplo central de clase (R₁ interior, R₂ izquierda, R₃ arriba, R₄ derecha, R₅ abajo, R₆ exterior no acotada); Euler; K₄ triangular complementario; derivación de cotas; detalle de subdivisión elemental v₁–v₂ y aplicación a K₃,₃; Kuratowski finito simple, subgrafo subdividido, no menor.
- EP108: mapa continental sudamericano de la clase (13 regiones, 25 fronteras); coloración propia y definición de χ; conflicto y corrección C₅; grafos exactos G₁ y G₂ de las páginas 15–17 (G₁ contiene K₄; G₂ prueba razonada de imposibilidad con tres colores y asignación válida con cuatro); K₄, teorema de cuatro colores y K₇ no planar con siete colores.
- CS039: siete láminas 1080×1350. Mantienen cuatro tópicos originales (planaridad, Euler/cotas, Kuratowski, número cromático) y añaden ejemplos exactos G₂, mapa continental y reglas de referencia del material (bipartito, completos, ciclos, ruedas, componentes).
- QA: tres contactos de 23 fotogramas de cada video (69 en total) y contacto de siete láminas, JSON teórico y visual. Los tres MP4 se decodificaron íntegramente sin errores.

## Fuentes
Material autorizado del usuario: Clase 2 — Representación de grafos, planaridad y grafos sociales, pp.26–40 (códigos K₄/K₅/K₃,₃, dibujo Q₃, fórmula, cotas, subdivisión). Clase 4 — Coloración de grafos planares, número cromático y teorema de los cuatro colores, pp.4–20 (mapa, K₇, reglas y G₁/G₂). Se redibujaron las estructuras; no se distribuyen PDFs ni capturas privadas.

Bibliografía:
- Diestel, Graph Theory, cap.4 §4.2 y §4.4 https://www.math.uni-hamburg.de/home/diestel/books/graph.theory/preview/Ch4.pdf ; cap.5 §5.1 https://www.math.uni-hamburg.de/home/diestel/books/graph.theory/preview/Ch5.pdf
- MIT OCW, Mathematics for Computer Science, 2015, cap.12 https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf
- MIT OCW 6.1200J, lecture 11 Graphs and Coloring https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/mit6_1200j_s24_lec11.pdf
- Robertson, Sanders, Seymour y Thomas, The Four-Colour Theorem, JCTB 70 (1997), https://thomas.math.gatech.edu/PAP/fc.pdf

Mapa: Natural Earth 1:110m Admin 0 map units (dominio público), geometría simplificada continental, no cartografía oficial. Fuente https://www.naturalearthdata.com/downloads/110m-cultural-vectors/ ; términos de uso https://www.naturalearthdata.com/about/terms-of-use/ . La paleta reproduce la partición de las 13 regiones del material (azul→cian, amarillo→ámbar, rojo→rosa, verde→verde). Las 25 fronteras comunes del grafo se confrontaron con intersección de segmentos de las geometrías filtradas. No se incluyó una imagen de la clase.

## Reproducción
Manim CE 0.19.0; 540×960, 24 fps, silencioso. CS039 con Pillow y DejaVu Sans.
```bash
python -m manim --disable_caching -r 540,960 --fps 24 --media_dir media md03_scenes.py EP106 EP107 EP108
python cs039.py
python qa_md03_v3.py
```
El script de QA requiere los dos PDFs privados en la raíz del trabajo para contrastar códigos y comprobantes. Formalización: verificación de las aristas literales, planaridad estructural independiente, intersecciones geométricas de los redibujos, incidencias de caras, supresión del vértice de subdivisión, búsqueda exhaustiva de coloraciones inferiores y testigo, pruebas del grafo/mapa con 25 fronteras comunes, comprobaciones de Cₙ/Wₙ para n=3..8. No pretende demostrar por enumeración los teoremas generales.
