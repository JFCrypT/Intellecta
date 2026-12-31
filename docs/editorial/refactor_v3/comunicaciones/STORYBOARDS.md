# Comunicaciones digitales — EP097, EP098, EP099 y CS036

Previsualizaciones completas **silenciosas**, en formato vertical, para revisión editorial. No constituyen publicaciones. La narración propuesta se corta por escenas; las fórmulas y los ejemplos conservan los valores del paquete aprobado. Los gráficos son señales, fasores y constelaciones de naturaleza plana; no se agrega 3D que altere el modelo.

## EP097 — Modulación digital: ASK, FSK y PSK
1. **Gancho:** tres ondas sincronizadas con los mismos cuatro bits; barrido temporal continuo. «¿Cómo viajan los mismos cuatro bits en tres ondas tan distintas? La respuesta depende de qué parámetro de la portadora modificamos».
2. **Modulación y recepción:** flujo moduladora/portadora local → modulador → canal → demodulador. «El modulador combina datos con una portadora sinusoidal. El canal transmite la onda y el receptor estima sus símbolos».
3. **ASK / OOK:** traza analítica y cursor. «En ASK cambiamos la amplitud. En el ejemplo OOK, uno transmite la portadora de cuatro kilohertz y cero la suprime. Cada símbolo dura un milisegundo».
4. **FSK:** traza analítica con cuatro o dos ciclos por símbolo. «Aquí ambos bits conservan la amplitud, pero uno usa cuatro kilohertz y cero usa dos. Es modulación por desplazamiento de frecuencia».
5. **PSK:** fases contrapuestas de la misma portadora, sin unir falsamente extremos discontinuos. «El tercer caso modifica exclusivamente la fase: cero recibe cero grados y uno, ciento ochenta grados. En BPSK, la portadora se invierte».
6. **Respuesta:** se estiman los mismos bits 1011 en canal ideal; «El receptor devuelve las etiquetas de los símbolos decididos. La forma de onda es distinta; la información representada es la misma. En un canal real, el ruido y la separación de los estados influyen en los errores».

## EP098 — Constelaciones: QPSK y 16-QAM
1. **Gancho:** QPSK vs 16-QAM simultáneas, puntos con selección animada. «¿Podemos enviar el doble de bits por símbolo? A un megabaud, QPSK transmite dos megabits brutos por segundo y 16-QAM cuatro. Pero la distancia entre los estados cambia».
2. **I/Q:** «Un símbolo se representa por un número complejo, con una parte en fase I y otra en cuadratura Q. Este ejemplo tiene I igual a tres y Q igual a dos».
3. **QPSK:** selección de cuatro fasores y etiquetas Gray originales. «QPSK tiene cuatro fases y el mismo módulo en cada símbolo. Dos bits identifican el símbolo y los vecinos Gray difieren en un bit».
4. **16-QAM:** recorrido por símbolos discretos: no representa una trayectoria física continua. «En 16-QAM cambian amplitud y fase. Los cuatro niveles de cada eje generan dieciséis estados, cuatro bits por símbolo. Normalizamos su energía media a uno».
5. **Tasas:** «La tasa bruta de bits es la tasa de símbolos por el logaritmo en base dos de M. A un megabaud salen las tasas de dos y cuatro megabits por segundo respectivamente, sin sobrecarga ni FEC».
6. **Regancho/respuesta:** comparación a escala común, d mínima. «La contrapartida es que, para la misma energía media, los vecinos de 16-QAM están más próximos: raíz de dos en QPSK frente a dos sobre raíz de diez en 16-QAM. El aumento de bits por símbolo no garantiza igual BER ni igual ancho de banda».

## EP099 — BER: simulación QPSK frente a 16-QAM
1. **Gancho:** comparación cuantitativa publicada en el episodio, simulada. «¿Cuál es el costo de duplicar bits por símbolo? A seis decibeles de E_b/N₀, las tasas de error obtenidas son cero coma cero cero dos cuatro ocho y aproximadamente cero coma cero dos ocho. No es una medición de hardware».
2. **Estimador BER:** «La tasa de error experimental cuenta bits incorrectos respecto del total. Veinticinco entre diez mil da cero coma dos cinco por ciento».
3. **AWGN:** muestra de los primeros 128 símbolos de cada simulación original a 6 dB, ejes de igual escala; una decisión errónea ilustrada con el envío, recepción y vecino efectivamente elegido. «El ruido gaussiano independiente desplaza las componentes I y Q. Un punto recibido puede caer en la región de decisión de otro símbolo».
4. **Normalización:** «Comparamos a igual energía de bit respecto del ruido, no energía de símbolo respecto del ruido. Con energía media de símbolo normalizada a uno, E_b es uno sobre k. Por eso la varianza de ruido cambia con k aunque fijemos la relación E_b/N₀».
5. **Simulación:** «Generamos doscientos mil símbolos por esquema, reutilizados en cada punto de E_b/N₀, y añadimos ruido independiente. Decidimos por distancia al vecino más próximo y comparamos las etiquetas Gray. El código usa una semilla fija».
6. **Resultados:** «Las cinco mediciones simuladas por esquema se reproducen exactamente. La fórmula teórica de QPSK sirve de contraste. Bajo estas hipótesis ideales, 16-QAM tiene mayor BER en todo el intervalo mostrado. No garantiza el desempeño de un enlace real».

## CS036
- 01: fórmulas originales ASK/OOK, BFSK, BPSK y ejemplo de las señales.
- 02: constelaciones y etiquetas originales, energía normalizada, tasa y unidades.
- 03: BER, AWGN complejo, normalización de energía de bit y densidad de ruido.
- 04: decisión coherente por distancia, QPSK teórica y expresión exacta Gray 16-QAM; condiciones de simulación y resultado a 6 dB.

## Fuentes contrastadas
- MIT 6.02, *Digital Communication Systems*, capítulo 10, [Models for Physical Communication Channels](https://ocw.mit.edu/courses/6-02-introduction-to-eecs-ii-digital-communication-systems-fall-2012/6fb1d88aaf5f8d2e9e7655158d1c4408_MIT6_02F12_chap10.pdf). Se utiliza para modulación, OOK, FSK y recepción. El borrador tiene una errata puntual al describir BPSK (π/2), por lo que se utiliza la documentación oficial independiente y la identidad trigonométrica para confirmar π = 180°.
- MathWorks Communications Toolbox, [BPSK Modulator Baseband](https://www.mathworks.com/help/comm/ref/bpskmodulatorbaseband.html), define valores de salida opuestos.
- MathWorks, [Analytical Expressions Used in berawgn](https://www.mathworks.com/help/comm/ug/analytical-expressions-used-in-berawgn-function-and-bit-error-rate-analysis-app.html) y [Mathematical Expressions and Notations Used in BER Analysis](https://www.mathworks.com/help/comm/ug/mathematical-expressions-and-notations-used-in-ber-analysis.html), fórmulas teóricas y normalización.
- MathWorks, [Examine 16-QAM Using MATLAB](https://www.mathworks.com/help/comm/ug/examine-16-qam-using-matlab.html), constelación, código Gray, ejemplo de BER en AWGN.
- Archivo original de QA y placas aprobadas del ciclo: mc_ber_original.json y fuente comms.py.

## Límites temporales finales de las seis escenas por episodio (segundos)
- EP097: 0.000 · 5.875 · 12.458 · 19.417 · 26.375 · 33.333 · 41.667
- EP098: 0.000 · 5.667 · 12.542 · 18.792 · 26.542 · 33.333 · 40.458
- EP099: 0.000 · 5.625 · 11.333 · 17.333 · 22.917 · 30.292 · 39.458
