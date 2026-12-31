# MD08 v3.0 — revisión teórica y fidelidad
Material de referencia original: Clase 6 - Ecuaciones diofánticas(2).pdf, pp. 4–45 (SHA256 63435bb52c9fa9986d4f48052283ea908b985ddd95eb633959cedd79319c67f2). Checkpoint v1.1 íntegro SHA256 4017695c0d03b914e849ac258c2438b2a8599ebe767004990805253ce7616204. Se conservan todos los ejemplos y teoría de EP121–123 y CS044 v1.1; se incorporan más ejemplos exactos del material de clase, sin mencionar institución en las piezas.
## Correcciones del material
- 42x+105y=30 tiene MCD(42,105)=21; el texto de p.11 dice MCD(45,75), errata. 21 no divide 30. Para 45x+75y, MCD=15.
- Los renglones iniciales q=1 de tablas de Euclides en pp.19/20, 24/25, 28/29 producen restos no estándar. La nueva tabla utiliza cociente entero y 0≤r<divisor; se conserva invariante r=ax+by. La columna q usada es la de las dos filas anteriores para obtener la nueva fila. No se aproximan restos mediante decimales.
- El caso a=−3402,b=114,c=6 tiene d=6, solución (−6,−179). Para a positivo, (6,−179). Las menciones 3400,97,−167 o d=1 del bloque original son erratas. Para c=30, a=3402, solución (30,−895).
- Al multiplicar por c/d (entero), 5400x+97y=2 da solución (6,−334); el par es (x₀,y₀).
- d>0 y a,b no ambos cero. Paso mínimo (b/d,−a/d) permite todas las soluciones. Recta con y despejada presupone b≠0. Las restricciones no negativas del ejemplo presupuesto vienen del v1.1, no del PDF.
## QA exacta
QA reproducible ejecutada PASS: 21 casos con MCD, divisibilidad y sustitución exacta; 4 trazas Euclides de 84/60, 1820/231, 5400/97, 3402/114, verificadas por divmod, invariante y SymPy gcdex. 2312 familias resolubles de todos los patrones de signos (incluido un coeficiente cero) y 14720 puntos comprobados recuperando parámetro inverso entero; k de −12 a 12 comprobado por sustitución. Retículas completas enumeradas: 4x+6y=5 no tiene puntos enteros; 3x+2y=13 dentro del gráfico tiene (−1,8),(1,5),(3,2),(5,−1), y solo (1,5),(3,2) son no negativos. Cobertura cmap 100% de caracteres no ASCII DejaVu Sans. Fórmulas MathText. 
## Fuentes oficiales consultadas
- MIT, David Vogan, Beginning Number Theory / Euclidean algorithm: https://math.mit.edu/~dav/euclidC.pdf
- MIT 6.087, Practical Programming in C, lecture 3, resolución de ecuación diofántica y escalado: https://ocw.mit.edu/courses/6-087-practical-programming-in-c-january-iap-2010/6ef53f22595564c47c0c377ef8bd5398_MIT6_087IAP10_lec03.pdf
- MIT 18.310, Euclides extendido e invariante: https://math.mit.edu/~djk/18.310/Lecture-Notes/Alternate_Euclid.html
- SageMath, documentación oficial xgcd: https://doc.sagemath.org/html/en/reference/rings_standard/sage/arith/misc.html y https://doc.sagemath.org/html/en/reference/rings_standard/sage/rings/integer.html
No publicación.
