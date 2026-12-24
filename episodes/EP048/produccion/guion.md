# EP048 · Guion v1.0

| Escena | Narración |
|---|---|
| 1 | ¿Cómo calculamos un área si tenemos solamente muestras? Pensemos en equis al cuadrado entre cero y dos. Acá conocemos el valor exacto: ocho tercios. |
| 2 | Con rectángulos izquierdos usamos la altura de cada muestra y multiplicamos por el paso. La suma queda por debajo porque la función crece. |
| 3 | El trapecio une cada par de puntos con una recta. Promedia sus alturas y multiplica por el paso de muestreo. |
| 4 | Con cuatro intervalos, rectángulos izquierdos estiman uno coma setenta y cinco; los derechos, tres coma setenta y cinco. Trapecios da dos coma setenta y cinco, mucho más cerca en este caso. |
| 5 | Al reducir el paso a la mitad, el error del trapecio se divide por cuatro. Es un resultado de segundo orden para funciones suficientemente suaves. |
| 6 | En un microcontrolador reutilizamos la muestra anterior. El trapecio necesita una suma adicional, sin evaluar la función en puntos intermedios. No siempre garantiza menor error. |
