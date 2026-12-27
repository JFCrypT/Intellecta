# EP060 v1.2: revisión teórica posterior a aprobación
Aprobación de José 27/12 08:27 AR. Segundo cotejo 08:43–08:45 AR con fuentes académicas y técnicas primarias, antes de publicación.
## Fuentes consultadas
- J. Watrous, IBM Quantum Learning, [Quantum information: single systems](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/quantum-information), secciones Quantum state vectors / Examples of qubit states: vector complejo unitario, notación de base y superposición.
- J. Watrous, IBM Quantum Learning, [Bloch sphere](https://quantum.cloud.ibm.com/learning/en/courses/general-formulation-of-quantum-information/density-matrices/bloch-sphere), Qubit states as points on a sphere: fase global, parametrización theta/phi, coordenadas reales y radio uno; estados mixtos fuera del alcance de esta pieza.
- P. Shor, MIT 18.435/2.111, [Lecture 2: Basics of Quantum Mechanics](https://ocw.mit.edu/courses/18-435j-quantum-computation-fall-2003/c1095b496b364b56aaa0cbb2d725234a_qc_lec02.pdf#page=2), pp. 1–3: operadores Pauli, H, medición proyectiva y probabilidades.
- IBM Quantum Learning, [Superposition with Qiskit](https://quantum.cloud.ibm.com/learning/en/modules/quantum-mechanics/superposition-with-qiskit): diferencia de amplitudes y probabilidades, fase relativa, interferencia.
## Cotejo por escena
1. El bit clásico tiene valores 0/1; se compara con un **estado puro** de qubit, vector con dos amplitudes complejas, no dos valores clásicos leídos a la vez. Correspondencia Watrous/estados.
2. Ket 0/1 vectores columna ortonormales de la base computacional; alpha/beta amplitudes complejas. Correspondencia Watrous.
3. Norma unitaria: módulo cuadrado de raíz(3)/2 = 3/4 y de i/2 = 1/4; suma uno, no confunde amplitud y probabilidad. Correspondencia Watrous, cálculo independiente.
4. Bloch: cos(theta/2)|0> + exp(i phi) sin(theta/2)|1>, salvo fase global. Theta polar desde +z y phi azimut desde +x; proyección del gráfico usa r=(sin(theta)cos(phi),sin(theta)sin(phi),cos(theta)); polos |0>, |1>. Para pi/3,pi/2 r=(0,sqrt(3)/2,1/2) y estado anterior exacto. La referencia a probabilidades en narración se entiende en la medición Z, indicada en fórmula/aplicación y escena 5, no otras bases. La fase relativa no se identifica con fase global. Correspondencia Watrous Bloch.
5. Born en la base Z: P(0)=|alpha|² y P(1)=|beta|², 75%/25%; resultados teóricos y una salida clásica por preparación. Shor lección 2, cálculo independiente con proyectores P0/P1.
6. Estados |+>, |-> ambos equiprobables en Z; H transforma en |0>, |1>, respectivamente; fase relativa distingue resultados de otra operación. Shor p.2, multiplicación independiente.
## Pruebas independientes posteriores a aprobación
- Proyectores P0 y P1: 0,75/0,25 exactos en tolerancia numérica.
- H|+>=|0>, H|->=|1>, PASS.
- 1000 estados complejos aleatorios normalizados, comparación de matrices densidad obtenidas directamente contra expansión Pauli y comprobación de invariancia por fase global; PASS. Precisión de punto flotante.
- 6/6 fotogramas de versión aprobada, sin discrepancias teóricas detectadas. No se declara ejecución en QPU.
**Resultado teórico post-aprobación: PASS.** QA audiovisual se verifica por separado.

### Adenda v1.3 aprobada 08:50:54 AR
Dos placas corrigen exclusivamente representación de kets y texto menor. Se vuelven a contrastar la base computacional y H en Watrous, *Quantum information* y Shor, lección 2, pp.2–3; 6/6 SHA de nueva versión. Son los mismos estados, fórmulas y ejemplos; 4/6 placas idénticas. **PASS post última aprobación de EP060 v1.3**.
