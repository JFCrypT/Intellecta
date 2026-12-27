# CS009 v3 — RC, RL y RLC

Seis láminas RGB de 1080 × 1350 para aprobación visual. Las notas del primer cotejo se conservan como antecedente; el segundo cotejo prevalece.

## Cotejo de cátedra
Material de estudio de Teoría de Circuitos 2026: clase de primer orden 31/03, segundo orden 07/04, funciones de transferencia 25/09; apuntes del curso (capítulos 01–02) y programa oficial de estudios. Los circuitos didácticos son propios. 
- RC y RL: ecuaciones diferenciales de malla, continuidad vC/iL si no hay impulsos ideales, constantes de tiempo RC y L/R. Carga/descarga y escalón con condiciones iniciales arbitrarias; transferencia con CI nulas.
- RLC serie: transferencia VC/VI, α=R/(2L), ω0=1/sqrt(LC), ecuación característica normalizada s²+2αs+ω0². Se relaciona ω0 con ωn y α con ζ para vincular control.
- Regímenes de amortiguamiento, polos y resistencia crítica serie; frecuencia amortiguada dada por sqrt(ω0²-α²) en región subamortiguada.
- Se agrega RLC paralelo natural con KCL, α=1/(2RC), Rcrit=(1/2)sqrt(L/C). Respuesta natural homogénea y forzada particular; CI de los elementos independientes. Se distingue el efecto de R en cada topología.
- No se confunden corriente y tensión ni respuesta a escalón con respuesta natural. No se generaliza el circuito RC serie sin obtener antes la resistencia equivalente en circuitos de mayor complejidad.

## QA
4 contrastes EDO de primer orden, max error absoluto 2,83e-12; 4 respuestas RLC comparadas con scipy.signal.step, max 1,23e-14; 3 contrastes de polos RLC paralelo mediante matriz de estado. 5/5 PNG decodificados, dimensiones y SHA256 en MANIFEST.json. Ejemplo L=100 mH, C=100 µF: ω0≈316,23 rad/s; Rcrit serie≈63,25Ω. No se afirma prueba en prototipo.

## Segundo cotejo (v3)
Material de transitorios, pp.1–4 y ejercicio con ξ=1/4, 1, 4: nomenclatura ξ=α/ω₀, nuevos valores de R con ξ=4, gráfica 0–40 en tiempo normalizado ω₀t; incluye 5τ≈99,3% y procedimiento de reducción Thévenin para RC y Norton para RL, evaluación de 0−, 0+, ∞ y CI. Seis PNG; se actualizó el test de funciones y polos para ξ=4. Modelo ideal, no medición experimental.

## Auditoría teórica final v3.1
p6: aclarar condiciones de régimen final y constancia de la excitación, R equivalente positiva finita, 0− antes de conmutar. Auditoría de KVL/KCL: matrices de estado de serie y paralelo, polos, energía, constantes de tiempo, gráficos, continuidad y reducciones Thévenin/Norton. 400 controles independientes de traza/determinante; 4+4+3 pruebas del verificador original. No se agregó alcance. Láminas revisadas visualmente, sin aprobación editorial ni medición física.

## QA final de reserva, 27/12/2026
Versión v3.1, 6/6 PNG RGB 1080×1350 coinciden SHA-256 y bytes con APROBACION_VISUAL.json. Reproducción del generador original con dependencias fijadas, inspección del mosaico final, seis láminas legibles. Verificador independiente: 4 casos EDO primer orden, 4 RLC escalón, 3 polos paralelo; más 400 controles de traza/determinante sobre matrices de estado serie y paralelo con parámetros positivos. Se preserva el segundo cotejo de material de curso y auditoría v3.1. QA PASS; carrusel silencioso, sin modificar placas. Reservado, no publicado ni en Drive definitivo. Publicación 27/12 14:15 AR solo tras cierre EP027.

**Actualización de calendario (27/12, 01:14 AR):** por instrucción del propietario, la publicación se desplaza a las 19:15 AR del 27/12, después del ciclo cuántico completo y del prefijo ICS correspondiente. QA, versión y medios intactos.
