# EP054 — Autovalores y autovectores: prototipo editorial
## Trazabilidad y fidelidad
Se preserva la matriz del EP054 aprobado: A=[[3,1],[1,3]], v₁=(1,1), λ₁=4; v₂=(−1,1), λ₂=2; w=(1,0) → Aw=(3,1). No se cambió el tema ni el ejemplo. En primera escena, círculo unitario transformado a elipse por A y red interna mapeada punto a punto. La animación utiliza la interpolación A_s=(1−s)I+sA (s de cero a uno) para visualizar el mapa, no una evolución física temporal. Las unidades x e y tienen igual escala en cada escena. Guía tenue: imagen esperada del círculo. Flechas iniciales sobre la circunferencia normalizadas para evidenciar las rectas propias; en la segunda escena se muestran explícitamente los vectores enteros del ejemplo. El cambio de escala entre las dos vistas no implica un cambio en A.

- Av₁=(4,4)=4v₁; Av₂=(−2,2)=2v₂, dos rectas invariantes, no invariancia punto a punto.
- Aw=(3,1), no paralelo a w; θ=arctan(1/3)≈18,435°.
- Definición: Av=λv, v≠0; λ puede ser positivo, negativo, cero o complejo según el campo y la matriz.
- Se preserva el segundo ejemplo original M=diag(−2,0): Meₓ=−2eₓ, Meᵧ=0; el autovector eₓ invierte sentido y eᵧ se anula. El vector cero no es autovector.
- Se preserva el tercer ejemplo original: R=[[0,−1],[1,0]], rotación antihoraria de 90°, sin autovectores reales no nulos; autovalores complejos ±i.
- El mapa lineal de una circunferencia unitaria por A es una elipse con ejes en direcciones propias y semiejes 4 y 2. Los vectores visualizados se obtienen realmente de las matrices; no se dibujan flechas arbitrarias.
- No se pretende que esta animación corta sustituya el episodio completo aprobado; es una demostración del nuevo estilo, antes de producción final y sin narración ni música.

## Fuentes
1. Gilbert Strang, MIT OpenCourseWare, *Lecture 21: Eigenvalues and Eigenvectors*, 18.06SC Linear Algebra, Fall 2011. Notas pp. 1–3, con LA MISMA matriz A y LOS MISMOS dos autovectores en p. 2; además valor propio cero y ejemplo negativo en p. 1, rotación 90° y autovalores ±i en p. 3. https://live.ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/1999c9f4accdbef05571a1014438f8dd_MIT18_06SCF11_Ses2.8sum.pdf
2. Gilbert Strang, MIT OpenCourseWare, *Eigenvalues and Eigenvectors* (curso, conferencia y recursos). https://www.ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/resources/lecture-21-eigenvalues-and-eigenvectors/
3. MIT OpenCourseWare, *Lecture 6: Singular Value Decomposition (SVD)*, 18.065. Para matriz simétrica definida positiva, los ejes de la imagen del círculo se obtienen de sus direcciones propias y escalas positivas 4 y 2. https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/resources/lecture-6-singular-value-decomposition-svd/

## Pruebas independientes
Valores exactos A·v₁, A·v₂, A·w, producto escalar, autovalores y valores singulares. Para 10.001 puntos del círculo, ecuación implícita de la elipse (3x−y)²+(−x+3y)²=64, error residual máximo 4,27e−14; interpolación de las tres flechas para 10.001 pasos, error máximo 4,45e−16; ángulo de giro de w 18,4349488229°; productos de M exactos, producto escalar de v y Rv en 10.001 muestras nulo, autovalores ±i comprobados. Resultado PASS en QA_EP054_autovalores.json.
