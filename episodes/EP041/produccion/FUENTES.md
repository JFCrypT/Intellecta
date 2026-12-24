# Fuentes primarias y alcance
- ETH Zürich, *Dynamics Lecture Notes* (2025), apéndice de vectores/tensores y transformación: https://ethz.ch/content/dam/ethz/special-interest/mavt/mechanical-systems/mm-dam/documents/Notes/Dynamics_LectureNotes.pdf
- MIT OCW 2.080 Structural Mechanics, Lecture 3, Cauchy y tracción: https://ocw.mit.edu/courses/2-080j-structural-mechanics-fall-2013/8e61abd2b094e2214465ce18ab8eb440_MIT2_080JF13_Lecture3.pdf
- UC Davis, notas Key formulas stress and strain, cambio de base ortogonal: https://sokocalo.engr.ucdavis.edu/~jeremic/Classes/ENG104/Key_formulas_stress_and_strain.pdf
- NumPy outer/einsum, contracción explícita: https://numpy.org/doc/stable/reference/generated/numpy.outer.html y https://numpy.org/doc/stable/reference/generated/numpy.einsum.html
- GNU Octave, arreglos multidimensionales y reshape: https://docs.octave.org/octave-9.4.0.pdf ; https://docs.octave.org/latest/Rearranging-Matrices.html
- Los números son ejemplos propios. Convención de base ortonormal cartesiana, Q convierte coordenadas antiguas a nuevas; tensor de tensiones en 2D. La contracción con un vector se entiende en esta base euclídea; no se generaliza la fórmula QσQᵀ sin especificar tipo de tensor/base. Una matriz puede representar un tensor de orden dos, dependiendo del contexto y ley de transformación; un array de IA no implica tal ley geométrica. Orden (cantidad de índices) no es rango matricial ni dimensión del espacio.

## Cotejo final 24/12/2026
- ETH, apéndice A.4, ecuaciones A.20–A.21 y párrafos siguientes (pp. 258–259), define las componentes, independencia de la base, producto tensorial de tres vectores y ejemplos de tensiones/inercia.
- MIT Structural Mechanics Lecture 3, ecuación (3.5), tracción t_i=σ_ij n_j, con n unitaria. UC Davis §701.2.1.1, ec. 701.21–701.26 y 701.29, el mismo signo de rotación pasiva, invariancia de autovalores y tracción.
- NumPy outer y einsum: la convención explícita 'ij,k->ijk' preserva tres índices y 'ijk,k->ij' suma k. Octave reshape y broadcasting reproducen la contracción y cat construye dos capas a partir de c(1), c(2).
- Tensor computacional RGB como arreglo H×W×C (pueden existir otras convenciones de almacenamiento): https://pytorch.org/blog/tensor-memory-format-matters/
- Se precisó el gancho al tensor de tensiones (no todas las fuerzas de volumen/superficie) y se identifica expresamente la normal unitaria del plano. No se generaliza a matrices de cualquier tipo.
