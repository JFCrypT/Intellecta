- MIT, Runge-Kutta Methods, https://web.mit.edu/10.001/Web/Course_Notes/Differential_Equations_Notes/node5.html
- MIT 18.330, Chapter 5, https://math.mit.edu/icg/resources/notes330.pdf#page=48 : explicit RK4, convergencia, estabilidad.
- Caso propio y'=-y, y(0)=1. Representación de pendientes y resultados calculados, no captura de libro.

- Cotejo v3.0: el usuario pidió en los apuntes de EDO enfocarse en Euler; RK4 se presenta como extensión solicitada para el canal, no como contenido confirmado de examen. MIT distingue Euler y RK4 (error local O(h²)/O(h⁵), global O(h)/O(h⁴)); la convención de k en este video es pendiente sin h, algebraicamente equivalente.
- En el ejemplo, k₂ y k₃ están en el mismo instante, pero corresponden a estados estimados distintos. RK4 no es la regla del trapecio; cuando y'=g(t) independiente de y, las dos pendientes del punto medio coinciden y sus pesos se suman, dando Simpson 1/3. Heun (RK2 explícito) se reduce a trapecio en ese caso.
