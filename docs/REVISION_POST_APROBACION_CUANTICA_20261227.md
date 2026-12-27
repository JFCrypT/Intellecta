# Segunda revisión teórica de cuántica — 27/12/2026, posterior a aprobación
Alcance: EP061 v1.1, EP062 v1.1, EP063 v1.0 y CS024 v1.2; aprobación de José 08:45 AR. Revisión independiente: 22/22 hashes exactos de originales aprobados, guiones, storyboard, diagramas y fórmulas examinados. Pruebas independientes en check.py (construcción mediante proyectores, traza parcial, simulación NumPy y comparación de los estados). Se detectan únicamente defectos tipográficos gráficos, documentados al final; no publicar esos fotogramas con glifos ausentes.

## Fuentes comprobadas
- [IBM, J. Watrous, Quantum information, single systems](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/quantum-information): Quantum state vectors, operaciones unitarias, Pauli y medición estándar.
- [IBM, Quantum information, multiple systems](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/multiple-systems/quantum-information): producto tensorial, estados producto, Bell y medidas parciales.
- [IBM, Circuits](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/quantum-circuits/circuits): CNOT, orden de qubits y lectura temporal circuital. La convención Qiskit es diferente respecto a índice superior y significancia; las piezas usan explícitamente control izquierdo, objetivo derecho y código NumPy.
- [IBM, Bloch sphere](https://quantum.cloud.ibm.com/learning/en/courses/general-formulation-of-quantum-information/density-matrices/bloch-sphere), Qubit states as points on a sphere: estados puros salvo fase global, parametrización y coordenadas.
- [IBM, Multiple systems and reduced states](https://eu-de.quantum.cloud.ibm.com/learning/en/courses/general-formulation-of-quantum-information/density-matrices/multiple-systems): matrices densidad y estados reducidos.
- [P. Shor, MIT 18.435J Lecture 2](https://ocw.mit.edu/courses/18-435j-quantum-computation-fall-2003/c1095b496b364b56aaa0cbb2d725234a_qc_lec02.pdf), pp. 2–3, operadores Pauli/Hadamard, proyectores, medición y tensor.
- [P. Shor, Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer](https://arxiv.org/abs/quant-ph/9508027), resumen, sección de factoring y sección de discrete logarithms; complejidad polinómica en el tamaño de entrada, reducción al orden de función modular y transformada discreta de Fourier.
- [L. Grover, A fast quantum mechanical algorithm for database search](https://arxiv.org/abs/quant-ph/9605043), resumen y descripción algorítmica de la búsqueda: O(√N) consultas, no tiempo real.
- [NIST PQC FAQ](https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/faqs), seguridad simétrica ante Grover y dificultad de paralelización; no equivale a afirmar ruptura de AES.
- [NIST IR 8547 final](https://csrc.nist.gov/pubs/ir/8547/final), alcance y transición de estándares vulnerables a esquemas de establecimiento de claves y firma.
- [NIST, aprobación de FIPS 203/204/205](https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved): roles de KEM y firmas.

## EP061 Compuertas — cotejo por escena
1. U†U=I y salida norma uno; la inversa U† coincide con Watrous/unitary operations. Norma uno presupone entrada normalizada, como especifica vector de estado.
2. Matriz X con antidiagonal unitaria, X|0>=|1>, X|1>=|0>, X²=I; comprobado y coincide con Shor p.2.
3. H=(1/√2)[[1,1],[1,-1]], base X, H²=I, estados más/menos; signo relativo físicamente observable por interferencia. Shor p.2.
4. Control izquierdo, objetivo derecho; XOR y matriz [00,01,10,11] coherentes. Se construye mediante |0><0|⊗I + |1><1|⊗X, verifica permutación [0,1,3,2], autoinversa; IBM Circuits, convención explicitada.
5. Flechas temporales U1 seguida por U2; producto U2 U1 sobre columna, orden correcto. IBM Circuits lectura izquierda-derecha. Los diagramas representan compuertas ideales.
**Resultado teórico PASS.** Defectos gráficos de cierre ket en aplicaciones escenas 3/4, corregir antes de publicar.

## EP062 Bell — cotejo por escena
1. Dos qubits, espacio de dimensión cuatro, base ordenada y vector (1,0,0,0)^T de |00>. Shor p.3, IBM multiple systems.
2. H⊗I sobre |00> produce (|00>+|10>)/√2, estado separable |+>⊗|0>; circuito ubica H solo en control.
3. CNOT con control izquierdo deja |00> e intercambia |10>↔|11>; resultado Phi+ correcto, rango Schmidt dos: matriz de coeficientes I/√2 de rango 2, no separable. IBM multiple systems/Bell.
4. P00=P11=1/2 y P01=P10=0; histogramas teóricos, no medida real. Traza parcial I/2 a ambos lados. Desfasar un lado sin condicionar conserva I/2 del otro; no señalización. **La correlación Z sola no demuestra entrelazamiento**, una mezcla separable diagonal tendría iguales probabilidades; la escena 3 sí demuestra no separabilidad por el estado puro construido. No se atribuye el entrelazamiento al histograma.
5. Código NumPy inspeccionado: np.eye(4)[[0,1,3,2]], np.kron(H,I), z=[1,0,0,0] calculan las mismas probabilidades; ejemplo clásico sin pretensión de ventaja ni ejecución QPU.
**Teoría PASS.** Glifos ausentes en aplicaciones escenas 1/2 y rótulos de circuito escenas 2/3; corregir.

## CS024 — cotejo por placa
1. Base ortonormal, vectores columna, bra conjugado y norma; ejemplo sqrt(3)/2 e i/2 correcto. Watrous single systems y Shor pp.2–3.
2. Estado puro sobre esfera, omisión fase global; θ∈[0,π], φ∈[0,2π), φ irrelevante en polos. Coordenadas r=(sinθcosφ,sinθsinφ,cosθ); θ=π/3 y φ=π/2 produce r=(0,√3/2,1/2), P0=3/4,P1=1/4. Rótulos de polos y arcos son coherentes con proyección del renderer. Bloch ball para mixtos queda fuera del alcance. Watrous Bloch sphere.
3. Regla de Born en Z y ejemplo, signos relativos de estados +/− y H que los separa; probabilidades bien diferenciadas de amplitudes. Shor p.2.
4. Unitariedad, X/H, XOR y autoinversas; coincide con EP061 y convención izquierda. IBM Circuits.
5. Entrada tensor, circuito Bell, resultado probabilístico y alcance local, coherente con EP062. IBM multiple systems/reduced states.
**Teoría PASS.** Glifos no soportados en placa 1 (transpuesta y bra) y 4 (ket); corregir.

## EP063 — cotejo por escena
1. Diferencia Shor y Grover: Shor amenaza RSA, DH, ECC; Grover mejora búsqueda exhaustiva en número de consultas, no ruptura universal. NIST FAQ/IR 8547, artículos originales.
2. N=pq, 35=5×7; Shor factoriza en tiempo polinómico en bits del módulo, frente a dificultad conocida clásica; no afirma cota inferior clásica ni equivalencia probada entre romper RSA y factorizar. Shor artículo.
3. f(x)=2^x mod7, período mínimo 3 (1,2,4); es ilustración de periodicidad, no demostración de factorizar N=35 ni algoritmo completo. QFT e interferencia revelan la información periódica; artículo Shor factoring.
4. y=g^a mod p y Q=aG representan logaritmo discreto y multiplicación escalar de curva, respectivamente. Vulnerabilidad DH/ECDH/ECDSA con computadora cuántica pertinente; artículo Shor, NIST IR8547. No aporta procedimiento operativo.
5. Para N=2^k, O(2^(k/2)) consultas ideales vs O(2^k) búsqueda no estructurada clásica; exponentes AES128→64, AES256→128, barras de exponente, no segundos. Grover y FAQ NIST. Preferir locución inequívoca «dos elevado a la mitad de k»; la fórmula visible ya es inequívoca.
6. Necesidad de qubits lógicos fiables, corrección errores, circuitos grandes y condiciones físicas; no afirma fecha ni ruptura actual ni equivalencia consultas-tiempo. NIST IR8547 y FAQ.
7. ML-KEM establecimiento de claves (FIPS203); ML-DSA y SLH-DSA firmas (FIPS204/205); se ejecutan en computadoras clásicas y diseñados contra ataques conocidos, no garantía absoluta. NIST anuncio oficial.
**Teoría y gráficos PASS**: sin corrección visual material. 

## Pruebas independientes y hallazgos
- 10/10 frames EP061/EP062, 7/7 EP063, 5/5 CS024 hashes coincidentes. Unitariedad, autoinversas y permutación CNOT construida mediante proyectores, Bell y probabilidades, rango Schmidt, márgenes I/2 y no señalización por canal de dephasado no condicionado: PASS. La mezcla desfasada preserva histograma sin entrelazamiento: prueba adicional contra interpretación incorrecta. 300 estados Bloch con expectativas Pauli, norma y caso ejemplo: PASS. Período modular y exponentes de consulta: PASS.
- Revisión tipográfica adicional EP060: rótulos Dirac escena2 y aplicación escena6; también afecta los otros materiales arriba. La fuente Inter no admite U+27E8/U+27E9/U+1D40. Propuesta de corrección mínima gráfica: fuente DejaVu para etiquetas y ASCII (>|, <, ^T, donde corresponda) solo en texto menor, fórmulas matemáticas intactas. Versiones EP060/CS024 v1.3 y EP061/062 v1.2, 9 placas modificadas (2+2+3+2), 12/21 intactas byte a byte; diferencias delimitadas a texto/etiquetas y guion no alterado. 21/21 hashes reproducidos del ZIP. Requiere confirmación de la revisión visual antes de publicar.

### Confirmación después de aprobación de las correcciones (08:50:54 AR)
José aprobó las nueve placas de corrección tipográfica. Comparación y verificación 21/21 SHA exactos, 9 corregidas y 12 idénticas. Dirac y transpuesta ahora legibles, equivalencia semántica exacta de los kets con notación de texto plano |0>, |1> y bra <ψ|, superíndice ^T; no cambia la base, los operadores, fórmula, vector ni los guiones. Se corroboró nuevamente la notación de base en IBM Quantum Learning (Watrous, Quantum information, ejemplos de qubit) y las ecuaciones mediante las pruebas previas independientes. EP060 v1.3, EP061 v1.2, EP062 v1.2, CS024 v1.3: **PASS posterior a última aprobación**. EP063 v1.0: PASS, sin cambio visual. QA audiovisual final aparte.
