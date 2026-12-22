# CS009 r2 — RC, RL y RLC

Cinco láminas RGB de 1080 × 1350 para aprobación visual.

## Cotejo de cátedra
Material de estudio de Teoría de Circuitos 2026: clase de primer orden 31/03, segundo orden 07/04, funciones de transferencia 25/09; apuntes del curso (capítulos 01–02) y programa oficial de estudios. Los circuitos didácticos son propios. 
- RC y RL: ecuaciones diferenciales de malla, continuidad vC/iL si no hay impulsos ideales, constantes de tiempo RC y L/R. Carga/descarga y escalón con condiciones iniciales arbitrarias; transferencia con CI nulas.
- RLC serie: transferencia VC/VI, α=R/(2L), ω0=1/sqrt(LC), ecuación característica normalizada s²+2αs+ω0². Se relaciona ω0 con ωn y α con ζ para vincular control.
- Regímenes de amortiguamiento, polos y resistencia crítica serie; frecuencia amortiguada dada por sqrt(ω0²-α²) en región subamortiguada.
- Se agrega RLC paralelo natural con KCL, α=1/(2RC), Rcrit=(1/2)sqrt(L/C). Respuesta natural homogénea y forzada particular; CI de los elementos independientes. Se distingue el efecto de R en cada topología.
- No se confunden corriente y tensión ni respuesta a escalón con respuesta natural. No se generaliza el circuito RC serie sin obtener antes la resistencia equivalente en circuitos de mayor complejidad.

## QA
4 contrastes EDO de primer orden, max error absoluto 2,83e-12; 4 respuestas RLC comparadas con scipy.signal.step, max 1,23e-14; 3 contrastes de polos RLC paralelo mediante matriz de estado. 5/5 PNG decodificados, dimensiones y SHA256 en MANIFEST.json. Ejemplo L=100 mH, C=100 µF: ω0≈316,23 rad/s; Rcrit serie≈63,25Ω. No se afirma prueba en prototipo.
