- 100000 muestras centradas por período, D=0,25/0,5/0,75 verificadas: media = 5D, RMS = 5√D. RC ideal de tau=10 ms solución exponencial por intervalo, estacionaria periódica, medias coinciden <1e-7 V; ripple calculado 0,093734/0,124972/0,093734 Vpp. No confundir amplitud con ancho del pulso ni media con RMS. Potencia indicada para R ideal. El 1 kHz es ejemplo, no frecuencia específica Arduino.
- 6/6 PNG 1080x1920 exactos y movimiento; 152 palabras, 15 cues, 66,244 s estimados. Sin voz ni montaje, pendiente aprobación.

## Revisión didáctica (pendiente nueva aprobación)
- Definición PWM completa, período, frecuencia, duty fracción y porcentaje diferenciados, media por integral, 3 ejemplos, temporizador/analogWrite aproximado, EDO del RC y rizado, RMS y potencia media en resistencia ideal. Ejemplo adicional calculado sobre R=100 Ω, V_H=5 V y D=0,5: V_RMS=3,5355 V y P=0,125 W. Modelo previo reejecutado PASS; rizado RC 0,1249715 V.
- MathText analizó 5/5 fórmulas. Diagramas y modelo originales conservados.

## Revisión v3
Toda aparición visible de ancho de pulso lleva t_ON o subíndice matemático. La llave de t_ON se trasladó dentro del recorte efectivo del compositor. Visual comprobado a 1080×1920. Model.py verifica media y RMS de pulsos 25/50/75 % y media del RC; rizado 0,1249715 Vpp para D=0,5 y τ=10 ms. Cotejo con material de comunicaciones ya registrado en CS010 y conversación de apuntes de modulación (PWM/PDM: duración variable, amplitud/posición fijas; uso digital a período fijo). Arduino: ejemplo 8 bits sólo en pin PWM compatible; no confundir 1 kHz del modelo ideal con frecuencia de placa.
