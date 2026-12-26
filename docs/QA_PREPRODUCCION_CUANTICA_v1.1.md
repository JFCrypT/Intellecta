# Revisión didáctica y bibliográfica — ciclo cuántico v1.0

Estado: v1.1 aprobada visualmente el 26/12 09:43 AR; pendiente producción final. HEAD de referencia: e4cf02a61a09af2fcd08b7bad0d270a428a7bce9. Ninguna publicación ni render de audio/video.

## Fuentes comprobadas
- J. Watrous, IBM Quantum Learning, *Basics of Quantum Information*, "Quantum information" (single systems): https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/quantum-information — vectores unitarios de amplitudes complejas, medición en base estándar, regla de Born, evolución unitaria y fase.
- J. Watrous, IBM Quantum Learning, *Basics of Quantum Information*, "Quantum information" (multiple systems): https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/multiple-systems/quantum-information — producto tensorial, estados de Bell, medición parcial/conjunta, no separabilidad y probabilidad.
- IBM Quantum Learning, *Quantum mechanics basics*: https://quantum.cloud.ibm.com/learning/en/courses/use-a-qc-today/quantum-mechanics-basics — circuito con Hadamard y CNOT, correlación de mediciones.
- P. Shor, MIT 18.435J Quantum Computation, Lecture 2 (p. 2): https://ocw.mit.edu/courses/18-435j-quantum-computation-fall-2003/c1095b496b364b56aaa0cbb2d725234a_qc_lec02.pdf#page=2 — compuertas Pauli y Hadamard.
- MIT 6.045J, Lecture 22 (p. 4): https://ocw.mit.edu/courses/6-045j-automata-computability-and-complexity-spring-2011/e8d549f529ffe46cbf2e53eb962f6c7d_MIT6_045JS11_lec22.pdf#page=4 — circuito de entrelazamiento, separabilidad.
- MIT 22.51, Chapter 6 (p. 3): https://ocw.mit.edu/courses/22-51-quantum-theory-of-radiation-interactions-fall-2012/9a95eabb21e54a75aea4ca2c1c23fccc_MIT22_51F12_Ch6.pdf#page=3 — CNOT, transformaciones unitarias.

## Verificaciones independientes
Norma = 1 (tolerancia numérica); ejemplo α=√3/2 y β=i/2: P0=.75, P1=.25. X,H,CNOT unitarias. H²=I y H|-⟩=|1⟩. CNOT concuerda con sus cuatro columnas en el orden |00⟩, |01⟩, |10⟩, |11⟩; control izquierdo, convención explícita (algunos SDK usan otro orden). H⊗I seguido de CNOT produce (1/√2,0,0,1/√2); P=(.5,0,0,.5). Rango de Schmidt=2: no separable. Ambos estados reducidos son I/2. Correlación Z sola no demuestra entrelazamiento, y ninguna correlación permite señalización superlumínica. El código NumPy es una simulación clásica de amplitudes, no una demostración de ventaja cuántica.
15/15 escenas presentan cambios animables; 4/4 placas generadas con comprobación de wrapping. Contacto visual revisado: títulos, expresiones, orden y ausencia de solapamiento. No se ha producido narración/MP4 ni publicado.

## Revisión v1.1
Único cambio didáctico: EP060 escena 1. Gancho aprobado: «¿Qué diferencia a un qubit de un bit clásico?». Guion y storyboard reflejan la misma pregunta antes de la explicación original. 18/19 imágenes idénticas a v1.0, único rectángulo cambiado (73,260,898,362) en el título de EP060 escena 1 (dentro del área de título); inspección visual del salto a dos líneas sin superposición. Las 15 escenas y 4 fichas regeneradas, pruebas matemáticas originales PASS. No existe nueva producción audiovisual ni publicación.

Cotejo adicional independiente: script Bell NumPy ejecutado, unitariedad, H², estado Bell, rango Schmidt 2 y estados reducidos I/2 PASS.
