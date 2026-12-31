# MD04 v3.0 — Grafos ponderados y Dijkstra
Preliminares visuales silenciosas para aprobación, no másteres publicables.

## Entregables
- EP109: Grafos ponderados y costos. Contraste inicial de tres aristas (50) y cinco (48); peso de una arista, peso total del grafo (273), acumulación de pesos de un camino, distancia ponderada y condición de Dijkstra. Se conserva el contraejemplo dirigido A→B=2, A→C=5, C→B=−4 de v1.1, marcado expresamente como ejemplo adicional y no como material de la cátedra.
- EP110: Dijkstra. Reel ampliado del piloto v2 aprobado: exacto grafo de clase, comparación inicial, inicialización, fórmula de relajación, conservación o actualización de P, 11 relajaciones (9 mejoran y 2 no), orden de fijación 1,2,5,3,4,7 y reconstrucción. El algoritmo del material actualiza vecinos de v7 antes de salir; v6 queda provisional (64).
- EP111: Recuperación de ruta. Gancho y recorrido inverso mediante P, inversión y acumulación hacia destino; ejemplo real de actualización P(v3), empate conservando P en el algoritmo de clase, diferencia entre distancia desde el origen y suma global de aristas, condición de inalcanzabilidad en caso general. Se compara el SPT tras completar Dijkstra (89) con MST real del mismo grafo (80) y se distingue el destino fijado de completar todo el árbol.
- CS040: cuatro láminas estáticas y silenciosas 1080×1350; grafo/redibujo original completo, algoritmo, 49 celdas L/P de la traza y ruta/controles.

## Material de referencia
Clase 3 — Árboles, algoritmos y grafos ponderados (material autorizado privado): pp.4–9 conceptos, 11–15 algoritmo, 16 grafo, 17–22 relajaciones y fijaciones, 23 reconstrucción, 24–26 código y resultado. Exactitud comprobada contra la lista del código (p.26) y la imagen de la p.16. No se reproduce ni se incluye el PDF en esta entrega.

Bibliografía técnica complementaria:
1. MIT OCW 6.006 (Spring 2020), Lecture 11, Weighted Shortest Paths:
https://live.ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/aa57a9785adf925bc85c1920f53755a0_MIT6_006S20_lec11.pdf
2. MIT OCW 6.006 (Spring 2020), Lecture 13, Dijkstra:
https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/lecture-13-dijkstra/
3. E. W. Dijkstra, 1959. A note on two problems in connexion with graphs. Numerische Mathematik 1:269–271. DOI: 10.1007/BF01386390.
https://doi.org/10.1007/BF01386390

## Reproducción
Manim Community Edition 0.19.0, vertical 540×960 a 24 fps; primer fotograma explícito y sin placa de introducción. CS040 mediante Pillow/DejaVu Sans.
```bash
python -m manim --disable_caching -r 540,960 --fps 24 --media_dir media dijkstra_catedra.py EP110
python -m manim --disable_caching -r 540,960 --fps 24 --media_dir media md04_continuidad.py EP109 EP111
python cs040.py
python qa_md04_v3.py
```
El script QA requiere el material privado original en el directorio raíz del trabajo; se verifica SHA, 11 aristas, 18 caminos simples, 11 relajaciones, 49 celdas L/P, 462 subconjuntos de seis aristas (156 árboles válidos) para comprobar MST, y la decodificación íntegra de cada medio final.
QA visual: contactos de 18 muestras por video (54) y los cuatro PNG. Las zonas de gráfico principal dominan el cuadro; las fórmulas y datos cambian con movimiento, los pulsos recorren las aristas y no se usan placas de texto solas en los diagramas principales. La topología es exacta; su orientación cambia para aprovechar pantalla móvil.
