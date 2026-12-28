# EP092 v1.1 — cotejo teórico posterior a aprobación visual

PASS teórico y visual exacto; no equivale a QA audiovisual.

## Escena 1 — PASS
Afirmación: XY usa canales como ejes, no tiempo; curva paramétrica de dos cosenos

Fuente: Tektronix, TBS2000B User Manual, XY display mode, p.106 de PDF: https://download.tek.com/manual/TBS2000BSeriesUserManual%3D1%3DTraditional_US_Letter_PDF%3DEN-US%5B1%5D_077152500.pdf#page=106 ; Tektronix primer Oscilloscope Systems and Controls: https://www.tek.com/en/documents/primer/oscilloscope-systems-and-controls | University of Maryland, Beats and Lissajous figures: https://www.physics.umd.edu/hep/drew/music/beats.html ; Tektronix 2215 manual p.30 PDF: https://download.tek.com/manual/tek_2215_service.pdf#page=30 ; derivación paramétrica propia

Evidencia: Fórmulas correctas, pero flecha canal X→canal Y insinúa conexión en cadena. El glifo ᵧ de fᵧ en canal Y es ilegible en PNG real.

Resolución: Dos bloques X(t) e Y(t) en paralelo, flechas independientes a «MODO XY: (x(t), y(t))». Definición: «En modo XY cada eje recibe la tensión de un canal, en lugar de representar el tiempo». Etiquetas internas usar f_x, f_y en ASCII o mathtext.

Límite: No presupone tensiones distintas; no instrumento probado.

## Escena 2 — PASS
Afirmación: Con A=B, fX=fY y escala igual, φ=0,90,180 produce rectas y círculo

Fuente: Tektronix, TBS2000B User Manual, XY display mode, p.106 de PDF: https://download.tek.com/manual/TBS2000BSeriesUserManual%3D1%3DTraditional_US_Letter_PDF%3DEN-US%5B1%5D_077152500.pdf#page=106 ; Tektronix primer Oscilloscope Systems and Controls: https://www.tek.com/en/documents/primer/oscilloscope-systems-and-controls | University of Maryland, Beats and Lissajous figures: https://www.physics.umd.edu/hep/drew/music/beats.html ; Tektronix 2215 manual p.30 PDF: https://download.tek.com/manual/tek_2215_service.pdf#page=30 ; derivación paramétrica propia

Evidencia: Los tres gráficos concuerdan con la parametrización y condiciones.

Resolución: Conservado byte a byte; PASS.

Límite: Ejemplo didáctico ideal.

## Escena 3 — PASS
Afirmación: Corte vertical en x=0 y cociente respecto de B para fase

Fuente: Tektronix, TBS2000B User Manual, XY display mode, p.106 de PDF: https://download.tek.com/manual/TBS2000BSeriesUserManual%3D1%3DTraditional_US_Letter_PDF%3DEN-US%5B1%5D_077152500.pdf#page=106 ; Tektronix primer Oscilloscope Systems and Controls: https://www.tek.com/en/documents/primer/oscilloscope-systems-and-controls | University of Maryland, Beats and Lissajous figures: https://www.physics.umd.edu/hep/drew/music/beats.html ; Tektronix 2215 manual p.30 PDF: https://download.tek.com/manual/tek_2215_service.pdf#page=30 ; derivación paramétrica propia

Evidencia: Los interceptos ±1 V son correctos, |y₀|/B=1/2, pero definición visible dice corte mide |sinφ| (dimensiones incorrectas).

Resolución: Definición y voz «Con traza centrada y frecuencias iguales, el cociente |y₀|/B del corte vertical con la amplitud B da |sin φ|». Aplicación «B=2 V, |y₀|=1 V → |sin φ|=0,5; fase principal 30°, ambigua».

Límite: No determina signo ni cuadrante; ideal, sin offset.

## Escena 4 — PASS
Afirmación: Razón racional permite período común p/fx=q/fy

Fuente: University of Maryland, Beats and Lissajous figures: https://www.physics.umd.edu/hep/drew/music/beats.html ; Tektronix 2215 manual p.30 PDF: https://download.tek.com/manual/tek_2215_service.pdf#page=30 ; derivación paramétrica propia

Evidencia: 100 Hz y 150 Hz: T=20 ms. Validación de ambos canales.

Resolución: Añadir «p,q coprimos; fₓ,fᵧ>0» al texto o voz.

Límite: Período temporal común del par; la curva geométrica puede retrazarse.

## Escena 5 — PASS
Afirmación: Código genera x,y de 100/150 Hz y eje igual

Fuente: Tektronix, TBS2000B User Manual, XY display mode, p.106 de PDF: https://download.tek.com/manual/TBS2000BSeriesUserManual%3D1%3DTraditional_US_Letter_PDF%3DEN-US%5B1%5D_077152500.pdf#page=106 ; Tektronix primer Oscilloscope Systems and Controls: https://www.tek.com/en/documents/primer/oscilloscope-systems-and-controls | University of Maryland, Beats and Lissajous figures: https://www.physics.umd.edu/hep/drew/music/beats.html ; Tektronix 2215 manual p.30 PDF: https://download.tek.com/manual/tek_2215_service.pdf#page=30 ; derivación paramétrica propia

Evidencia: np.linspace 0,.02 produce un período común; curva a fase cero coherente.

Resolución: Conservado byte a byte; PASS.

Límite: Code y curva son simulación.

Prueba independiente reproducida; no ensayos físicos. Material de estudio cotejado en comunicaciones, sin mención institucional pública. No se consultó texto íntegro de libros cerrados.
