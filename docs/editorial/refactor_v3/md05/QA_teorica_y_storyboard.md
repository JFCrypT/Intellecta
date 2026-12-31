# MD05 — Árboles y recorridos · refactor Manim
Preliminares silenciosas: tres animaciones completas en 9:16 a 540×960/24 fps; seis placas estáticas 1080×1350. No se ha hecho publicación. El eventual montaje final requiere voz, música autorizada, sincronización y QA audiovisual.

## Fidelidad al material privado de clase
Se transcribieron, redibujaron y verificaron los grafos originales de `Clase 3 - Árboles, algoritmos  y grafos ponderados.pdf` (páginas físicas). Se preservan topología, rótulos, recorrido y casos, con adaptación gráfica vertical. No se reproducen las diapositivas.

| Pieza | Páginas | Material exacto |
|---|---|---|
| EP112 | 28–30 | Árbol original de 8 vértices y 7 aristas; corte v4–v7, adición v5–v6 y ciclo v4–v5–v6–v1–v8–v7–v4. Contraejemplo 9v/8e desconectado y cíclico. |
| EP112 | 31–35 | Bosque exacto de 15 vértices y 13 aristas, dos componentes; el árbol original reorientado desde v8, hojas v3/v6/v5/v2 y altura 3. |
| EP112 | 44–45 | Grafo original de diez vértices a–j y 16 aristas, con los dos recubridores originales de 9 aristas. |
| EP113 | 37–41 | Árbol binario original de 10 nodos; 3-ario no lleno original de 11 nodos; 3-ario lleno p39 de 13 nodos, R=4 y H=9. Se resalta el único hijo de 4 (p38) y se cuentan los hijos/ramificación (p39). |
| EP113 | 42 | Los tres ejemplos de la clase: árbol binario no balanceado de altura 4 (hojas a niveles 2 y 4); balanceado de altura 4 (hojas en nivel 4); binario lleno y balanceado de altura 3, 8 hojas. |
| EP114 | 50–54 | Grafo DFS original de 11 vértices y 12 aristas, recorrido exacto, pila y vuelta por aristas de descubrimiento. |
| EP114 | 58–61 | Grafo BFS original de 11 vértices y 17 aristas, visita exacta con cola FIFO. Comparación adicional aplicando DFS al mismo grafo de BFS para mostrar que los recubridores pueden diferir. Esta comparación es derivada, no afirmada como un caso trabajado en clase. |
| EP114 | 37 | Árbol binario numerado original, izquierda/derecha según dibujo, con convención explícita para el hijo único de 3; tres recorridos con marcador que sigue aristas y procesamiento diferenciado. |
| CS041 | 28–61 | Seis placas con ejemplos de clase, propiedades, fórmulas y recorridos verificables. |

## Ajustes conceptuales y erratas detectadas
- p30 enumera solo v1…v8 en el conjunto pero dibuja v9 y da cardinalidad 9; se utiliza el grafo dibujado completo de 9 vértices / 8 aristas. La cardinalidad por sí sola no caracteriza un árbol: debe haber conexidad.
- p35 separa la raíz v8 de los nodos de ramificación y solo lista v1/v7/v4. La definición p34 (“los demás”) establece que la raíz v8 también es interna cuando tiene hijos: R=4. Se evita omisión y se explica raíz/hoja.
- p53–54 imprime la última arista DFS como {v10,v11}, en contradicción con la figura del grafo (no existe) y el texto de retroceso desde v10 hasta v9 y avance a v11. La arista correcta del árbol es **{v9,v11}**; la secuencia y el grafo visual siguen el ejemplo auténtico. p57 dice V:=V∪{u} al agregar v; la implementación marca v al descubrirlo, como muestran los ejemplos p58–61.
- La clase usa “m-ario completo” en el sentido de *full* (cada nodo tiene m o 0 hijos), no la convención informática que llama completo a un árbol con último nivel ocupado de izquierda a derecha. Se explicita “lleno (completo en clase)”. R incluye la raíz si esta es interna. Por conteo de hijos, V=mR+1; H=V−R=(m−1)R+1; requieren árbol lleno. H≤m^h y h≥ceil(log_m H) para m≥2; si además está lleno y balanceado en convención de la clase, h=ceil(log_m H). 
- “Balanceado” se usa como hojas sólo a niveles h y h−1, no el criterio AVL ni otras convenciones. Se distingue altura (máximo nivel) con raíz en nivel 0.
- BFS da ruta mínima por cantidad de aristas en un grafo no ponderado (o de costes iguales positivos); DFS no la garantiza. Ambos visitan la componente alcanzable, forman el árbol de descubrimiento, y, con listas de adyacencia, complejidad O(V+E) excluyendo un ordenamiento previo de vecinos. En código, los vecinos se ordenan numéricamente para respetar la consigna exacta; no se afirma que ese ordenamiento sea parte de la complejidad lineal.
- El grafo p37 no especifica si el hijo único 6 de 3 es izquierdo o derecho. Se fija **6 izquierdo de 3**, manteniendo todos los rótulos y aristas; sin esa convención, el inorden no está determinado. El dibujo, la nota de las tres secuencias y CS muestran esta decisión. Preorden: 1 3 6 9 10 2 5 4 8 7. Inorden: 9 6 10 3 1 5 2 8 4 7. Postorden: 9 10 6 3 5 8 7 4 2 1.
- BFS p58–61: 1 2 3 4 8 5 7 9 6 10 11. DFS p50–54: 1 3 2 4 5 6 7 8 9 10 11. Marcador en cada paso recorre una arista real; en BFS no se representa falsamente un único cursor que salta entre distintos nodos de cola: el marcador nace en el nodo extraído y sigue la arista descubierta. Los retrocesos de DFS siguen el padre real.

## Fuentes bibliográficas y técnicas verificadas
1. R. Diestel, *Graph Theory*, 6.ª ed., cap.1 §1.5 (árboles y bosques, equivalencias, recubridores). [Vista técnica del autor en Universidad de Hamburgo](https://www.math.uni-hamburg.de/home/diestel/books/graph.theory/preview/Ch1.pdf).
2. Kenneth H. Rosen, *Discrete Mathematics and Its Applications*, 8.ª ed., McGraw-Hill, cap.11, §§11.1, 11.3, 11.4. [Copia académica Universidad Temple, cap.11.1](https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf#page=812), contiene conteo de árbol lleno y convención de balance. Corroboración independiente: [Building Blocks, University of Illinois](https://mfleck.cs.illinois.edu/building-blocks/version-1.4/trees.html).
3. E. Lehman, F. T. Leighton y A. R. Meyer, *Mathematics for Computer Science*, MIT OCW, 2015, cap.11 (simple graphs: forests and trees), [texto oficial](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf).
4. R. Sedgewick y K. Wayne, *Algorithms*, 4.ª ed., Addison-Wesley, §4.1. [Material oficial Princeton](https://algs4.cs.princeton.edu/41graph/index.php), [API BFS](https://algs4.cs.princeton.edu/code/javadoc/edu/princeton/cs/algs4/BreadthFirstPaths.html), [API DFS](https://algs4.cs.princeton.edu/code/javadoc/edu/princeton/cs/algs4/DepthFirstPaths.html). Confirma árbol de búsqueda, ruta más corta en número de aristas, O(V+E), y búsquedas de componente.

## Storyboard y narración propuesta (sin locución todavía)
EP112: “¿Cómo conectás todo con lo mínimo?” Primer plano del grafo original completo. La trayectoria de v5 a v6 muestra el camino único. Regancho: quitar el puente v4–v7 separa dos componentes; restaurarlo y agregar v5–v6 cierra el único ciclo. Contraejemplo al conteo, bosque, reorientación desde v8 y dos recubridores del mismo G. Cierre: mínimo = n−1 con conexidad.
EP113: “¿Cuánto crece un árbol por nivel?” Vista del 3-ario lleno p39. Resaltar sus cuatro nodos internos, contar 9 hojas y 13 vértices. Regancho: quitar la condición de lleno invalida las fórmulas exactas; p38 muestra el nodo 4 con un hijo, luego binario p37. Cota de hojas y comparación p42 a/b/c; cerrar con convención de balance y caso de igualdad.
EP114: “¿Explorar por niveles o hasta el fondo?” Grafo BFS p58 completo desde el primer cuadro. Descubrimiento y cola en tiempo real. Regancho: la pila de DFS produce otro árbol, con retrocesos por aristas, y en el mismo grafo BFS un recubridor diferente. Tres órdenes de procesamiento del binario p37, con cursor por rutas reales y lista acumulada. Cierre: complejidad lineal en representación de adyacencia.

## QA reproducible
- `python new_source/checks.py`: 81 pruebas matemáticas (unión-find para aciclicidad, componentes por expansión, casos de clase, BFS por relajación independiente, rutas de cursor y secuencias exactas). Resultado en `QA_checks.json`.
- `python new_source/check_media.py`: decodificación integral ffmpeg, 540×960 a 24 fps, un stream de video y sin audio, hashes y duración de tres MP4, seis imágenes 1080×1350 y contactos. Resultado `QA_media.json`.
- `python new_source/check_first_frame.py`: inspección de cada arista de los tres grafos iniciales (7+12+17 = 36 aristas, 3 muestras por arista). PNG de primer cuadro y `QA_first_frame.json`.
- `PYTHONPATH=... python new_source/check_edge_style.py`: confirma relleno cero en las trayectorias de cada grafo en cinco estados de opacidad de trazo. Flechas preservan punta rellena. `QA_edge_style.json`.
- Inspección visual de contactos y cuadros ampliados; fuentes DejaVu Sans normal/negrita verificadas mediante FontTools cmap para cada carácter no ASCII: 0 faltantes. No se usan transiciones morph de texto; se funde/sustituye el texto de forma legible. Se eligió 2D porque estos grafos planares y no planares abstractos de clase no representan geometría espacial: añadir 3D ocultaría las etiquetas y la topología y no aportaría al algoritmo.
