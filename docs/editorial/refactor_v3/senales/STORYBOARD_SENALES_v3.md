# Señales y osciloscopio · v3
Preliminares completas de EP091, EP092 y EP093, silenciosas para revisión editorial. No publicación, no música ni locución regeneradas aún. Modelo, fórmulas, parámetros y ejemplos de los fotogramas v2.0 aprobados conservados. CS034 rediseñado en cuatro láminas 1080×1350, estáticas/sin audio. Gráficos y código reproducibles; visualización teórica y sensor sintético, no adquisición real.

## EP091 · Complejos, Euler y fasores (41,04 s)
| Tiempo | Escena / visual | Locución sugerida |
|---|---|---|
| 00,00–06,00 | Vector unitario giratorio con proyección real sincronizada; primer cuadro ya en movimiento, período de 20 ms. | Mirá este vector: gira y su proyección real traza una sinusoide. Una vuelta dura veinte milisegundos. |
| 06,00–14,92 | Componentes 3, 4, vector 3+j4, j²=−1, módulo 5; polar, atan2, fase 53,13°. | Un número complejo tiene parte real e imaginaria. Jota cuadrado vale menos uno. Tres más jota cuatro da módulo cinco y fase cincuenta y tres coma trece grados. |
| 14,92–22,88 | Circunferencia unitaria; exp(jθ)=cos θ+j sen θ; giro a 90°, resultado j. | Euler relaciona la exponencial compleja con coseno y seno. En noventa grados obtenemos jota: parte real cero e imaginaria uno. |
| 22,88–32,08 | Regancho, gráfica de 50 Hz; dos períodos en 40 ms, T=20 ms y ω=100π rad/s; x(t)=A cos(ωt+φ). | Si gira cincuenta veces por segundo, el período es veinte milisegundos y la frecuencia angular cien pi radianes por segundo. En cuarenta milisegundos vemos dos períodos. |
| 32,08–41,04 | Suma de fasores de frecuencia común; giro y recuperación del fasor fijo; 3∠0°+4∠90°=5∠53,13°, X̃=A exp(jφ), x(t)=Re{X̃ exp(jωt)}. | Un fasor omite la rotación común. Tres a cero y cuatro a noventa dan cinco a cincuenta y tres coma trece grados. Amplitudes pico, misma frecuencia. |

## EP092 · Figuras de Lissajous (43,83 s)
| Tiempo | Escena / visual | Locución sugerida |
|---|---|---|
| 00,00–05,29 | Traza XY desde primer cuadro, x de 100 Hz e y de 150 Hz. La figura de fase cero se completa a 3,5 s. | Cien hertz en X, ciento cincuenta en Y. El osciloscopio dibuja una figura, no una onda contra tiempo. |
| 05,29–12,50 | Dos ondas en función de tiempo y punto XY sincronizados; x=A cos(2π fₓt), y=B cos(2π fᵧt+φ). | Cada canal maneja una coordenada independiente. Usamos cosenos y uno puede tener fase distinta. El tiempo parametriza el punto. |
| 12,50–21,50 | Regancho: fase de 0°, 90°, 180°, traza recta, círculo, recta inversa; misma frecuencia, amplitud y escala. | Con frecuencia, amplitud y escala iguales, cero grados produce una recta, noventa un círculo y ciento ochenta una recta inversa. |
| 21,50–29,17 | Elipse centrada, igual frecuencia, B=2 V, interceptos y=±1 V, |senφ|=|y₀|/B=0,5; fase principal 30°. | Corte vertical de uno, amplitud de dos: el seno absoluto vale un medio. Fase principal, treinta grados. Signo y cuadrante siguen ambiguos. |
| 29,17–36,38 | Razones de frecuencia positivas racionales, 1:2, 2:3, 3:4; p,q coprimos; T₀=p/fₓ=q/fᵧ; 100/150=2/3, T₀=20 ms. | Si la razón de frecuencias es racional, la traza tiene período común. Cien sobre ciento cincuenta es dos tercios: veinte milisegundos. |
| 36,38–43,83 | Código original NumPy+Matplotlib literal (t en 0–0,02, 2000 puntos), gráfica XY, axis equal. | Reproducí ambos cosenos en NumPy y graficá y contra x. La escala igual evita deformar la figura. Probá otra razón o fase. |

## EP093 · Pulsaciones y sonificación (42,75 s)
| Tiempo | Escena / visual | Locución sugerida |
|---|---|---|
| 00,00–06,17 | Suma exacta de cosenos de 440 y 444 Hz, fase inicial cero; traza parcial desde primer cuadro y 4 pulsaciones por s reveladas. | Dos tonos de cuatrocientos cuarenta y cuatrocientos cuarenta y cuatro hertz se superponen. Aparecen cuatro pulsaciones por segundo. |
| 06,17–14,29 | Identidad producto 2cos(πΔft)cos(2π f̄t), f̄=442 Hz, Δf=4 Hz, envolvente absoluta 2|cos(πΔft)|. | La identidad trigonométrica separa la portadora de cuatrocientos cuarenta y dos hertz de la envolvente. El módulo crece y decrece cuatro veces por segundo. |
| 14,29–21,54 | Regancho, gráfico del mapeo elegido T→f: f(T)=400+20(T−20), 20 °C→400 Hz y 30 °C→600 Hz, simulación. | Podemos representar datos mediante frecuencias. Este sensor simulado asigna cuatrocientos hertz a veinte grados y seiscientos a treinta. Es una ley elegida. |
| 21,54–27,88 | Ventanas reales de la secuencia sintética (primeros/últimos 96 valores, 12 ms nominales); θ[n]=θ[n−1]+2π f[n]/fₛ, y[n]=0,2 sen θ[n], θ[−1]=0. | Cuando la frecuencia cambia hay que acumular fase en cada muestra, no simplemente multiplicar frecuencia por tiempo. Acá son ocho mil muestras por segundo. |
| 27,88–35,33 | Código literal NumPy: fs=8000, t=arange(fs)/fs, T=20+10t, f=400+20(T−20), theta=2*pi*cumsum(f)/fs, y=.2*sin(theta). Máximo 599,975 Hz. | El código acumula fase y calcula el seno normalizado. En ocho mil muestras, la frecuencia final es quinientos noventa y nueve coma novecientos setenta y cinco hertz. |
| 35,33–42,75 | Sensor simulado, mapeo elegido y señal numérica. No emisión física del sensor ni medición acústica real. | La sonificación transforma datos bajo una convención, no registra audio físico del sensor. Declaramos rango, unidades y función de mapeo. |

Las duraciones guía corresponden a las marcas de Manim. Ajustar pausas y velocidad natural de voz al grabar después de la aprobación; si una locución excede una marca, adaptar animación sin perder rigor.

## Cotejo teórico y límites
- EP091: MIT OCW Oppenheim, *Signals and Systems*, [Lecture 2, sinusoides y exponenciales](https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/defeabeacb2b0ffecfbda27d7cc0b1dd_MITRES_6_007S11_lec02.pdf). La suma de fasores solo elimina el factor rotatorio si comparten ω; amplitudes de pico.
- EP092: [Tektronix TBS2000B, modo XY](https://download.tek.com/manual/TBS2000BSeriesUserManual%3D1%3DTraditional_US_Letter_PDF%3DEN-US%5B1%5D_077152500.pdf#page=106) y [University of Maryland, Lissajous](https://www.physics.umd.edu/hep/drew/music/beats.html). Para x=0, con igual frecuencia y traza centrada, cos(ωt)=0; entonces y=±B senφ. Por eso |y₀|/B=|senφ|. El cociente 0,5 admite 30°,150°,210°,330° módulo 360°; no determina signo/cuadrante sin información adicional. Para ratio p:q coprimo, T₀=p/fₓ=q/fᵧ, con frecuencias positivas; 100 y 150 Hz dan 0,02 s.
- EP093: [OpenStax University Physics 1, 17.6 Beats](https://openstax.org/books/university-physics-volume-1/pages/17-6-beats), [University of Maine ECE486 NCO](https://web.eece.maine.edu/~hummels/classes/ece486/docs/NCO_tutorial.pdf#page=1), [Georgia Tech DSP First, chirp](https://dspfirst.gatech.edu/archives/statemnt/sp_01/pset03_7.pdf#page=1). Identidad suma-producto verificada, frecuencia de pulsación es la diferencia, no la frecuencia del factor coseno firmado (Δf/2); por eso se toma módulo. El mapeo T→f es una decisión de codificación, no una propiedad física del sensor. La fase inicial θ[−1]=0 y actualización inclusiva por muestra reproducen el código del original. Con t[n]=n/8000, T alcanza idealmente 30 °C a 1 s, pero la última muestra es n=7999 y f=599,975 Hz. No se produce archivo audible ni se simula precisión del hardware.

## CS034
Las cuatro páginas originales conservan contenido completo, con gráficos de referencia y nueva composición:
1. Rectángulo/polar, Euler y fasor pico (el ejemplo 3+j4, 5∠53,13° permanece).
2. Modo XY y escalas, recta/círculo/recta inversa, elipse y ambigüedad de fase, período común.
3. Señal de 440+444 Hz, producto, frecuencia media 442 Hz, pulsación 4 Hz y envolvente en módulo.
4. Mapeo T→f, fase acumulada, 8.000 muestras, amplitud normalizada y advertencia de no medición física.
