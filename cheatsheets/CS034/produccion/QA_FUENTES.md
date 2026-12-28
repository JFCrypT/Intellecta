# CS034 v1.1 — QA teórico posterior a aprobación visual

PASS: cuatro PNG exactos. Sin música ni audio.

## Placa 1 — PASS
Rectangular, Euler, fasor pico y ejemplo

Oppenheim, MIT RES.6-007, lección 2 + lecturas §2.3.1, pp. 17–22 de Signals and Systems: https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-2-signals-and-systems-part-i/ ; https://live.ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/pages/readings/ | MIT 6.007, Complex Numbers and Phasors, lección 19 p.17: https://ocw.mit.edu/courses/6-007-electromagnetic-energy-from-motors-to-lasers-spring-2011/7c18778ca0e6c11c2264aadaf42c2bd6_MIT6_007S11_lec19.pdf#page=17 ; MIT 6.061, cap.2: https://www.ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/6_061_s11_textbook.pdf#page=30

Todas las expresiones correctas, fase de cero indefinida. PNG real muestra glifo ausente en pie 5∠53,13°.

Resolución: Cambiar «Fase con atan2(b,a)» por «Para z≠0, fase con atan2(b,a)». Pie «3+j4: módulo 5, fase 53,13°».

## Placa 2 — PASS
Modelo XY, cociente fase y período común

Tektronix, TBS2000B User Manual, XY display mode, p.106 de PDF: https://download.tek.com/manual/TBS2000BSeriesUserManual%3D1%3DTraditional_US_Letter_PDF%3DEN-US%5B1%5D_077152500.pdf#page=106 ; Tektronix primer Oscilloscope Systems and Controls: https://www.tek.com/en/documents/primer/oscilloscope-systems-and-controls | University of Maryland, Beats and Lissajous figures: https://www.physics.umd.edu/hep/drew/music/beats.html ; Tektronix 2215 manual p.30 PDF: https://download.tek.com/manual/tek_2215_service.pdf#page=30 ; derivación paramétrica propia

Fórmula de cociente correcta. A diferencia de EP092/03 no afirma que corte solo mida seno; falta explicitar traza centrada. Glifo ᵧ en fᵧ del texto MODELO ausente a resolución completa.

Resolución: FASE: «Con traza centrada y fₓ=fᵧ, cociente |y₀|/B del corte x=0. Ambigüedad de signo/cuadrante». Modelo: «y=B cos(2π f_y t+φ). Ejes X, Y con escala declarada».

## Placa 3 — PASS
Identidad de suma/producto, media, diferencia y envolvente absoluta

OpenStax University Physics Vol. 1 §17.6 Beats: https://openstax.org/books/university-physics-volume-1/pages/17-6-beats ; identidad trigonométrica comprobada independientemente

Cálculo 4 pulsaciones/s y fórmula correctos; coincide EP093.

Resolución: Conservado byte a byte; PASS.

## Placa 4 — PASS
Mapeo, fase acumulada y señal 0,2 sinθ

Hermann, Hunt, Neuhoff (eds.), The Sonification Handbook (2011), ISBN 978-3-8325-2819-5, cap.15 Grond y Berger, pp.363–397, ficha editorial universitaria https://noah.nrw/ubbihs/content/titleinfo/5124030 ; Hermann (2002), ejemplo funcional Parameter Mapping eq.(3.1) p.46 PDF https://ni.www.techfak.uni-bielefeld.de/files/Hermann2002-SFE.pdf#page=46 ; UCSB https://w2.mat.ucsb.edu/240/F/week-3-parameter-mapping-sonification.html | Oppenheim, MIT RES.6-007, lección 2 + lecturas §2.3.1, pp. 17–22 de Signals and Systems: https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-2-signals-and-systems-part-i/ ; https://live.ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/pages/readings/

Expresión de acumulación correcta para fase inicial.

Resolución: Añadir «θ[-1]=0 si se inicia con cumsum» y declarar 400–600 Hz como rango ideal de mapeo.

Sin hardware ni medición física.
