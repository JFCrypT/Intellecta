# EP050 · Guion v3.0

| Escena | Narración |
|---|---|
| 1 | ¿Cómo integra un Arduino el error de un controlador PID? No recibe una función continua, sino muestras. Usaremos una señal lineal en radianes. |
| 2 | La integral acumula área con signo. Multiplicada por la ganancia integral produce la acción de control, por ejemplo en voltios. |
| 3 | Con rectángulo izquierdo, multiplicamos el error anterior por el período de muestreo. En un segundo obtenemos uno coma tres siete cinco radián segundos. |
| 4 | Con trapecios promediamos el error anterior y actual. No necesitamos medir un punto intermedio, solo una suma adicional. |
| 5 | En el código, inicializamos la integral en cero y el error anterior en uno. El temporizador micros guarda el instante inicial. Usamos una señal simulada. |
| 6 | En cada ciclo medimos el tiempo transcurrido en segundos. Esta línea suma el área del trapecio. Guardamos el error y enviamos al puerto serie la acción integral. |
| 7 | Para un segundo exacto, el trapecio da uno coma cinco radián segundos; la acción vale tres voltios. En una planta real hay que contemplar saturación y antiwindup. |
