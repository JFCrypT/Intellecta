# Referencias
- University of Michigan CTMS, https://ctms.engin.umich.edu/CTMS/index.php?example=Introduction&section=SystemAnalysis

Concordancia indirecta con CS005/QA.md, fuentes TEO_CTR3, formulario p.1 y Ogata cap.5. Usa ξ, T, MO, tp; banda de establecimiento real sin equiparar aproximaciones.

Revisión didáctica: contraste adicional con MIT OCW, 16.06 Recitation 2 (respuesta al escalón de 2º orden, ωd y tp) https://ocw.mit.edu/courses/16-06-principles-of-automatic-control-fall-2012/82a3a9b474b86097dda269af65cd26a4_MIT16_06F12_Recitation_2.pdf y MIT OCW 2.004 Lecture 21 (criterios de sobreimpulso y establecimiento) https://ocw.mit.edu/courses/2-004-dynamics-and-control-ii-spring-2008/8e6878353de8beaeacbab817cb8c314b_lecture_21.pdf . Se mantiene notación ξ, T, MO y tp de CS005. El valor 4/(ξωn) se indica como aproximación, no una igualdad.

Concordancia directa: material de preparación «Final Teoría de Control», apartados de respuesta temporal, primer/segundo orden y parámetros de respuesta al escalón. Se distingue ξ=0 (en las notas se lee PSI), no amortiguado, de 0<ξ<1. Se conserva la notación ξ de CS005. El ejemplo propio satisface los criterios; la aproximación de 4/(ξωn) y medición de banda ±2 % no se confunden. En el sistema de 1er orden, 5T corresponde a 99,326 %, no 99,9 %. Modelo contrastado con University of Michigan CTMS mediante cálculo independiente y SciPy, PASS.
