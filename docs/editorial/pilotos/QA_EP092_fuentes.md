# EP092 — Figuras de Lissajous (prototipo Manim)
## Fidelidad teórica
El osciloscopio en modo X–Y representa simultáneamente la abscisa y ordenada de dos señales sinusoidales ortogonales:
- x(t)=A sen(2π fₓ t+φₓ), y(t)=B sen(2π fᵧ t+φᵧ).
- Casos representados con amplitudes iguales normalizadas A=B=1, φₓ=0; Δφ=φᵧ−φₓ.
- Razón 1:1, Δφ=0 → y=x (segmento).
- Razón 1:1, Δφ=90° → x²+y²=1 (circunferencia).
- Razón 2:1, Δφ=0 → x²=4y²(1−y²), ocho de lóbulos verticales.
- Razón racional fₓ/fᵧ=n/m (enteros positivos coprimos): fₓ=n f₀, fᵧ=m f₀ y T=1/f₀; ambas señales repiten el mismo valor al transcurrir T y la trayectoria es periódica.
- Los ejemplos son casos independientes, identificados como tales; los cambios de parámetros no pretenden describir una trayectoria físicamente continua entre casos.
- Cada marcador de señal avanza sincrónicamente con el punto X–Y, usando el mismo parámetro temporal normalizado; el trazo brillante acumula únicamente posiciones ya recorridas; la guía tenue inicial muestra el recorrido esperado, identificado en pantalla. No se usa música ni audio de ejemplo en esta revisión visual silenciosa.

## Fuentes universitarias revisadas
1. University of Maryland, Department of Physics, *Beats and Lissajous figures*, sección Lissajous: ecuaciones, razones de frecuencia, ejemplos 1:1 recta/círculo, 2:1 ocho de lóbulos verticales, periodicidad racional. https://www.physics.umd.edu/hep/drew/music/beats.html
2. Stony Brook University, Physics Lab Demo H4-18, *Lissajous Figures With Sound*: dos osciladores conectados a ejes independientes del osciloscopio y patrones para relaciones racionales de frecuencia. https://labdemos.physics.sunysb.edu/h.-sound/h4.-music/lissajous-figures-sound
3. University of Texas at Austin, Mathematics, *Lissajous Figures*: representación paramétrica y variación de frecuencia. https://web.ma.utexas.edu/users/m408m/Display10-1-6.shtml

## Verificación numérica independiente
4 casos, 10.001 puntos por caso. Error máximo de cierre/periodicidad <8e−15; error recta 0; error ecuación circunferencia 6,66e−16; identidad del ocho 6,35e−16. Resultados detallados en QA_EP092_LISSAJOUS.json. Todos los controles numéricos pasan.
