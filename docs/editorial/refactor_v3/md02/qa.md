# QA MD02 v3.0 — fidelidad a la clase, correctitud y lectura visual

La revisión reutiliza teoría de las cuatro placas CS038 y episodios EP103–105 v1.1. El grafo completo de cinco vértices con lazo se extrajo del código de las pp. 5, 6 y 17 de la clase 2; el orden e1–e6 reproduce la página 17. No es una invención: (1,3),(2,3),(2,1),(3,4),(4,5),(5,5).

Para grafos sociales, la clase (pp.42–44) contiene conceptos, imágenes y vínculos, pero no lista de aristas etiquetadas suficiente para reproducir una red social exacta; se conserva el ejemplo ilustrativo aprobado de dos triángulos conectados por un puente (A,B,C y D,E,F), sin afirmar que es la misma red del apunte.

## Precisiones necesarias del material original (ya registradas en la QA v1.1)
- P.14: las potencias cuentan **paseos** de longitud exacta, que admiten repetición de vértices/aristas; no exclusivamente caminos simples. El lazo se cuenta una vez en la matriz de adyacencia del ejemplo. Para paralelas, las entradas de A cuentan multiplicidad.
- P.15: para expresar alcanzabilidad reflexiva y tratar la diagonal correctamente, se agrega I (longitud cero). Sin I, los pares distintos se pueden evaluar hasta n−1; una diagonal no positiva no prueba desconexión. R positiva identifica conexidad en grafo no dirigido; en dirigido expresa alcance ordenado y positividad total indica conexidad fuerte.
- P.19/20: el lazo en incidencia binaria de presencia vale 1, pero contribuye 2 al grado no dirigido. La convención alternativa con 2 o con columnas de cero debe documentarse.
- P.21: −1 al salir y +1 al llegar implica g_e−g_s, no g_s−g_e. El lazo dirigido se cancela; conservar columna cero es válido si se explicita la convención (la cátedra la omite por convención). Todos los demás arcos conservan el orden.
- P.44: mayor modularidad para una partición frente a la misma red/modelo nulo implica mayor concentración relativa de aristas internas. La afirmación de valores inferiores a 0,3 como señal universal de estructura fuerte no es general; no se adopta umbral fijo. La fórmula utilizada es la de Newman con resolución γ=1.

## Comprobaciones reproducibles exactas
`qa_theory.py`: extracción independiente del PDF, cotejo del orden de aristas en ambos generadores, comparación de matrices y 250 conteos por enumeración recursiva de paseos de longitud 0–4 (grafo y digrafo, todos los pares); verificación de alcanzabilidad de todos los pares con NetworkX; incidencia con lazo y signos; sumas de grados y balances; todas las geodésicas para las seis centralidades, cálculo de Q con aritmética racional y comparación NetworkX. Resultado PASS. Valores de verificación en qa_theory.json.
- (A²)₁₁=2; (1→3→4) es único paseo de longitud 2 de 1 a 4.
- B orientada: balances [0,−2,+1,0,+1]. Lazo orientado cero.
- C,D: grado=3, intermediación=6, cercanía=5/7; Q=5/14.

## Bibliografía y fuentes de referencia consultadas
- MIT 18.211 Combinatorial Analysis, Lecture 27, *Adjacency Matrices and the Matrix-Tree Theorem*: https://math.mit.edu/~fgotti/docs/Courses/C.%20Combinatorial%20Analysis/27.%20The%20Matrix-Tree%20Theorem/The%20Matrix-Tree%20Theorem.pdf
- NetworkX docs, matriz de incidencia: https://networkx.org/documentation/stable/reference/generated/networkx.linalg.graphmatrix.incidence_matrix.html
- NetworkX docs, intermediación: https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.centrality.betweenness_centrality.html
- NetworkX docs, cercanía: https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.centrality.closeness_centrality.html
- Newman, M. E. J. (2006). Modularity and community structure in networks. *PNAS*, 103(23), 8577–8582. DOI 10.1073/pnas.0601602103. https://pmc.ncbi.nlm.nih.gov/articles/PMC1482622/
- NetworkX docs, modularidad (fórmula por comunidad): https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.community.quality.modularity.html

## Técnica audiovisual
Control de decodificación de cada video mediante FFmpeg, dimensiones/fps/audio por FFprobe, inspección de muestras uniformes y primera imagen, comprobación de movimiento por diferencia de cuadros. Se reemplazó el morph de textos por fundidos para evitar deformación transitoria de caracteres; todas las operaciones matemáticas se mantuvieron como textos legibles. Las 4 placas se revisan visualmente y se verifican dimensiones 1080×1350 RGB. No se ha publicado ni subido a Drive/GitHub.

Referencia bibliográfica general adicional: Diestel, R. (2025), *Graph Theory*, 6.ª ed., Springer GTM 173, cap. 1, «The Basics». DOI https://doi.org/10.1007/978-3-662-70107-2 (ficha oficial de la edición); las definiciones específicas de matriz/paseos se contrastaron además con la demostración MIT indicada.

Verificación de cobertura tipográfica por cmap del archivo DejaVu Sans usado: 100% de los caracteres no ASCII en ambos generadores disponibles, sin glifo ausente. Las fórmulas de las placas se generan mediante MathText.
