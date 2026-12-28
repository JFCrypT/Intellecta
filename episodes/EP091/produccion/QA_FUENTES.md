# EP091 v1.1 — cotejo teórico posterior a aprobación visual

PASS teórico y visual exacto; no equivale a QA audiovisual.

## Escena 1 — PASS
Afirmación: Complejo a+jb, j²=-1; 3+j4 tiene módulo 5

Fuente: Oppenheim, MIT RES.6-007, lección 2 + lecturas §2.3.1, pp. 17–22 de Signals and Systems: https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-2-signals-and-systems-part-i/ ; https://live.ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/pages/readings/ | MIT 6.007, Complex Numbers and Phasors, lección 19 p.17: https://ocw.mit.edu/courses/6-007-electromagnetic-energy-from-motors-to-lasers-spring-2011/7c18778ca0e6c11c2264aadaf42c2bd6_MIT6_007S11_lec19.pdf#page=17 ; MIT 6.061, cap.2: https://www.ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/6_061_s11_textbook.pdf#page=30

Evidencia: Triángulo de catetos 3 y 4; módulo exacto 5. Visual consistente.

Resolución: Conservado byte a byte; PASS.

Límite: Ejemplo didáctico ideal.

## Escena 2 — PASS
Afirmación: Polar r exp(jφ); fase 53,13°

Fuente: Oppenheim, MIT RES.6-007, lección 2 + lecturas §2.3.1, pp. 17–22 de Signals and Systems: https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-2-signals-and-systems-part-i/ ; https://live.ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/pages/readings/ | MIT 6.007, Complex Numbers and Phasors, lección 19 p.17: https://ocw.mit.edu/courses/6-007-electromagnetic-energy-from-motors-to-lasers-spring-2011/7c18778ca0e6c11c2264aadaf42c2bd6_MIT6_007S11_lec19.pdf#page=17 ; MIT 6.061, cap.2: https://www.ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/6_061_s11_textbook.pdf#page=30

Evidencia: atan2(4,3)=53,130102354°; fase no definida para z=0.

Resolución: Añadir en definición «Para z≠0, la fase es el ángulo desde el eje real».

Límite: Fase módulo 2π.

## Escena 3 — PASS
Afirmación: e^(jθ)=cosθ+j sinθ; a 90° se obtiene j

Fuente: Oppenheim, MIT RES.6-007, lección 2 + lecturas §2.3.1, pp. 17–22 de Signals and Systems: https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-2-signals-and-systems-part-i/ ; https://live.ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/pages/readings/ | MIT 6.007, Complex Numbers and Phasors, lección 19 p.17: https://ocw.mit.edu/courses/6-007-electromagnetic-energy-from-motors-to-lasers-spring-2011/7c18778ca0e6c11c2264aadaf42c2bd6_MIT6_007S11_lec19.pdf#page=17 ; MIT 6.061, cap.2: https://www.ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/6_061_s11_textbook.pdf#page=30

Evidencia: Círculo de radio uno y vector vertical correctos.

Resolución: Conservado byte a byte; PASS.

Límite: θ en radianes al usar ωt; grados para ejemplo.

## Escena 4 — PASS
Afirmación: Proyección real de vector giratorio da coseno; 50 Hz→20 ms, ω=100π

Fuente: Oppenheim, MIT RES.6-007, lección 2 + lecturas §2.3.1, pp. 17–22 de Signals and Systems: https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-2-signals-and-systems-part-i/ ; https://live.ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/pages/readings/ | MIT 6.007, Complex Numbers and Phasors, lección 19 p.17: https://ocw.mit.edu/courses/6-007-electromagnetic-energy-from-motors-to-lasers-spring-2011/7c18778ca0e6c11c2264aadaf42c2bd6_MIT6_007S11_lec19.pdf#page=17 ; MIT 6.061, cap.2: https://www.ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/6_061_s11_textbook.pdf#page=30

Evidencia: Gráfico de coseno 2 períodos en 40 ms; verificación directa.

Resolución: Conservado byte a byte; PASS.

Límite: Ejemplo didáctico ideal.

## Escena 5 — PASS
Afirmación: Fasor pico y suma a frecuencia común: 3∠0 +4∠90=5∠53,13

Fuente: MIT 6.007, Complex Numbers and Phasors, lección 19 p.17: https://ocw.mit.edu/courses/6-007-electromagnetic-energy-from-motors-to-lasers-spring-2011/7c18778ca0e6c11c2264aadaf42c2bd6_MIT6_007S11_lec19.pdf#page=17 ; MIT 6.061, cap.2: https://www.ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/6_061_s11_textbook.pdf#page=30

Evidencia: 20.001 instantes aleatorios, comparación con la suma temporal max error 1,30e-13. PNG real: ∠ glifo ausente en pie gráfico y tres veces en aplicación; rompe lectura de notación.

Resolución: Pie gráfico «3 + 4j: módulo 5, fase 53,13°»; aplicación «Amplitud pico: 3 con fase 0° + 4 con fase 90° → módulo 5, fase 53,13°».

Límite: No mezclar RMS/pico ni frecuencias diferentes.

Prueba independiente reproducida; no ensayos físicos. Material de estudio cotejado en comunicaciones, sin mención institucional pública. No se consultó texto íntegro de libros cerrados.
