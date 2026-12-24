# EP009 · PWM: pulsos y control de cargas
| Escena | Narración |
|---|---|
| 1 | ¿Cómo regula un microcontrolador la energía que entrega si su salida es digital? Puede usar modulación por ancho de pulso, o PWM. |
| 2 | El período es el tiempo de una repetición. El ciclo de trabajo corresponde a la fracción durante la cual la salida permanece en alto. |
| 3 | Con cinco voltios y una frecuencia fija, cambiamos el ciclo entre veinticinco, cincuenta y setenta y cinco por ciento. La amplitud no cambia, pero la media sí. |
| 4 | Un temporizador produce estos pulsos. En Arduino se puede usar analogWrite en pines compatibles. Para cargas de potencia usamos una etapa de manejo adecuada. |
| 5 | Si filtramos los pulsos con un circuito RC cuya constante de tiempo supera ampliamente el período, obtenemos una tensión más suave, con un pequeño rizado. |
| 6 | Cuidado: tensión media y eficaz no son lo mismo. La energía entregada depende de la carga. Así PWM permite regular sistemas sin convertir toda la señal en una tensión analógica. |
