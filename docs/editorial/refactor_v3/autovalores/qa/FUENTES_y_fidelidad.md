# Auditoría teórica y fidelidad: Autovalores
## Fuentes cotejadas
1. Gilbert Strang (MIT OpenCourseWare), 18.06SC Linear Algebra, Lecture 21 *Eigenvalues and eigenvectors*, pp. 1–3. Ejemplo EXACTO A=[[3,1],[1,3]], λ=4,2 y vectores (1,1), (−1,1); determinante, valor propio 0, valor negativo, rotación 90° y complejos. https://live.ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/1999c9f4accdbef05571a1014438f8dd_MIT18_06SCF11_Ses2.8sum.pdf
2. MIT OpenCourseWare, 18.06SC, *Diagonalization and Powers of A*. Matriz de autovectores independientes y descomposición. https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/least-squares-determinants-and-eigenvalues/diagonalization-and-powers-of-a/
3. MIT OpenCourseWare, 18.065, *Multiplying and Factoring Matrices*. Descomposición ortogonal de matriz simétrica. https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/resources/lecture-2-multiplying-and-factoring-matrices/
4. OpenStax, *Precálculo 2ed*, 10.4 Rotación de ejes. Sustitución de coordenadas, eliminación de término cruzado, cot(2θ)=(A−C)/B y casos de cónicas. https://openstax.org/books/prec%C3%A1lculo-2ed/pages/10-4-rotacion-de-ejes
5. OpenStax, *Calculus Vol.3*, 1.5 Conic Sections (formas de elipse, hipérbola, parábola, rotación). https://openstax.org/books/calculus-volume-3/pages/1-5-conic-sections
6. Documentación oficial NumPy, numpy.linalg.eigh: autovalores ascendentes, autovectores unitarios en columnas. https://numpy.org/doc/stable/reference/generated/numpy.linalg.eigh.html
7. GNU Octave, Basic Matrix Functions, eig: [V,D] devuelve D diagonal, columnas de V y orden no fijado. https://docs.octave.org/latest/Basic-Matrix-Functions.html

## Trazabilidad
Se cotejaron las 20 escenas del dossier fuente v2.0 (6/7/7) y las 5 fichas originales CS022 01–05, incluyendo expresiones, textos y código source/eigen.py. Se reconstruyeron escenas con estilo v2 aprobado de EP054, conservando ejemplos, fórmulas y todas las ideas centrales. eigen_approved_pilot_original.py es el archivo exacto de GitHub; eigen_approved_pilot.py añade etiqueta y=Ax y separa visualmente la etiqueta del eje x del último tick, sin alterar la geometría aprobada. cycle.py incorpora normalización y rediseña EP055 y EP056. CS022 utiliza parametrizaciones analíticas.

## Cálculos reproducibles
Ejecutar python qa_numeric.py. Comprueba simbólicamente definiciones, polinomio característico, ambos autoespacios, normalización, diagonalización ortogonal, defecto de J, rotación 90°, matriz simétrica de cónica, sustitución completa, ecuaciones canónicas y clasificación. Ver qa_teorica.json para resultados exactos y ejecución real del código NumPy (residuo 0). No se dispone del ejecutable GNU Octave aquí; sintaxis y salidas esperadas contrastadas con documentación oficial y equivalencia matemática, sin afirmar ejecución de Octave.

## Convenciones correctas
- Autovector no nulo. Valor propio negativo invierte sentido; cero puede anular el autovector, no lo transforma en un vector propio nulo.
- A preserva las rectas propias, no todos sus puntos. La interpolación mapea exactamente cada punto y flecha; representación gráfica del mapa, no dinámica física.
- EP056 cambio pasivo. En el gancho, curva y punto fijos mientras se rotan ejes; cuando se redibuja en u,v se indica nuevo sistema de coordenadas.
- Cónicas: ejemplos concretos no degenerados. Para ecuación general también importan términos lineales y constantes.
- Las cinco fichas conservan cinco temáticas y todos los datos esenciales de v2; escala x/y igual en cada recuadro.
