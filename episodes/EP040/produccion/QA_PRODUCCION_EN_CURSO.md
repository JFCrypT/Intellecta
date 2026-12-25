# EP040 — producción v3.0

25/12/2026: visual aprobada por el propietario en la tanda v3 (24/12 23:32 AR). Reproducción 7/7 hashes exactos. Siete escenas con cambios de contenido: avances temporales, foco secuencial k1–k4 y ponderación, comparación de errores por h y número de evaluaciones. No se cambian fórmulas ni fotogramas finales aprobados.

Modelo comprobado: Euler y RK4 sobre y'=-y, y(0)=1; error t=2 con h=.5 de 0.0728352832 y 0.000214487271. Con h=.125→.0625, órdenes empíricos 1.01471229 y 4.0753096. Consistencia, estabilidad condicionada y órdenes verificados con MIT 10.001 [métodos Runge-Kutta](https://web.mit.edu/10.001/Web/Course_Notes/Differential_Equations_Notes/node5.html) y MIT 18.330 [Demanet, capítulo 5](https://math.mit.edu/icg/resources/notes330.pdf#page=48); el borrador Demanet omite el divisor 6 en una fórmula de RK4, se conserva la fórmula clásica correcta con /6 confirmada por 10.001 y cálculo independiente. RK4 como extensión del curso, no se afirma que se haya evaluado en examen.

Voz Orpheus Rioplatense 1795 male; música de biblioteca autorizada ya existente con tramos no utilizados Brain Dance (160–214 s), Voltaic (165–196 s) sujetos a duración real y QA. No publicar hasta QA completo y comprobación de ambas redes, luego Drive privado.
