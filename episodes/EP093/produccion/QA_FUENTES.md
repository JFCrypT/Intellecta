# EP093 v1.1 — cotejo teórico posterior a aprobación visual

PASS teórico y visual exacto; no equivale a QA audiovisual.

## Escena 1 — PASS
Afirmación: Suma de tonos cercanos de igual amplitud produce pulsaciones

Fuente: OpenStax University Physics Vol. 1 §17.6 Beats: https://openstax.org/books/university-physics-volume-1/pages/17-6-beats ; identidad trigonométrica comprobada independientemente

Evidencia: 440 y 444 Hz; gráfico muestra modulación de envolvente correcta.

Resolución: Conservado byte a byte; PASS.

Límite: Punto espacial fijo, fases cero, amplitudes unitarias.

## Escena 2 — PASS
Afirmación: Identidad producto y cuatro máximos/s en envolvente absoluta

Fuente: OpenStax University Physics Vol. 1 §17.6 Beats: https://openstax.org/books/university-physics-volume-1/pages/17-6-beats ; identidad trigonométrica comprobada independientemente

Evidencia: 20.001 casos, error max 6,70e-13. Cálculo Δf=4 Hz.

Resolución: Rotular en escena Δf=|f₂−f₁| y f̄=(f₁+f₂)/2; ya definido en CS.

Límite: Máximos por período, no contar ambos extremos duplicados.

## Escena 3 — PASS
Afirmación: Sonificación por mapeo T=20..30°C→f=400..600Hz

Fuente: Hermann, Hunt, Neuhoff (eds.), The Sonification Handbook (2011), ISBN 978-3-8325-2819-5, cap.15 Grond y Berger, pp.363–397, ficha editorial universitaria https://noah.nrw/ubbihs/content/titleinfo/5124030 ; Hermann (2002), ejemplo funcional Parameter Mapping eq.(3.1) p.46 PDF https://ni.www.techfak.uni-bielefeld.de/files/Hermann2002-SFE.pdf#page=46 ; UCSB https://w2.mat.ucsb.edu/240/F/week-3-parameter-mapping-sonification.html

Evidencia: Mapeo elegido 400+20(T−20); pendiente 20 Hz/°C, no medición física.

Resolución: Conservado byte a byte; PASS.

Límite: Valores simulados.

## Escena 4 — PASS
Afirmación: Acumulación fase discreta, 8kHz, frecuencia máxima 600Hz

Fuente: Hermann, Hunt, Neuhoff (eds.), The Sonification Handbook (2011), ISBN 978-3-8325-2819-5, cap.15 Grond y Berger, pp.363–397, ficha editorial universitaria https://noah.nrw/ubbihs/content/titleinfo/5124030 ; Hermann (2002), ejemplo funcional Parameter Mapping eq.(3.1) p.46 PDF https://ni.www.techfak.uni-bielefeld.de/files/Hermann2002-SFE.pdf#page=46 ; UCSB https://w2.mat.ucsb.edu/240/F/week-3-parameter-mapping-sonification.html | Oppenheim, MIT RES.6-007, lección 2 + lecturas §2.3.1, pp. 17–22 de Signals and Systems: https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-2-signals-and-systems-part-i/ ; https://live.ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/pages/readings/

Evidencia: Código arange(8000)/8000 llega a 0,999875 s, f.max=599,975 Hz; recurrencia válida con θ[-1]=0.

Resolución: Cambiar «frecuencia instantánea máxima es 600 Hz» por «frecuencia del mapeo llega a ≈600 Hz»; indicar θ[-1]=0 en guion/código.

Límite: Tonalidad sencilla; no prueba acústica.

## Escena 5 — PASS
Afirmación: Señal numérica 0,2 sin θ[n], mapeo no emisión térmica física

Fuente: Hermann, Hunt, Neuhoff (eds.), The Sonification Handbook (2011), ISBN 978-3-8325-2819-5, cap.15 Grond y Berger, pp.363–397, ficha editorial universitaria https://noah.nrw/ubbihs/content/titleinfo/5124030 ; Hermann (2002), ejemplo funcional Parameter Mapping eq.(3.1) p.46 PDF https://ni.www.techfak.uni-bielefeld.de/files/Hermann2002-SFE.pdf#page=46 ; UCSB https://w2.mat.ucsb.edu/240/F/week-3-parameter-mapping-sonification.html

Evidencia: Amplitud normalizada, circuito de datos→mapeo→señal coherente.

Resolución: Conservado byte a byte; PASS.

Límite: No se reprodujo audio ni sensor.

Prueba independiente reproducida; no ensayos físicos. Material de estudio cotejado en comunicaciones, sin mención institucional pública. No se consultó texto íntegro de libros cerrados.
