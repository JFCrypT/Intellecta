# Un PID ejecutado por un PLC

**Gancho visual:** Un horno virtual alcanza su temperatura objetivo.

## Narración propuesta

¿Cómo mantiene un horno la temperatura que le pedís? Un sensor mide la temperatura y el PLC calcula la diferencia con la consigna. La acción proporcional responde al error actual, la integral acumula error y la derivativa responde a su cambio. En el programa, el cálculo se repite con un período definido. La potencia se limita entre cero y cien por ciento y el anti-windup evita acumulaciones indebidas. Ladder puede invocar un bloque PID y texto estructurado expresar el algoritmo. Todo esto debe ajustarse y probarse antes de controlar una máquina real.

## Animación

Horno virtual, gráfica de consigna y temperatura, potencia, bloque Ladder y ST; usar simulación existente y no declarar compilación real.

## Estado

Borrador editorial; requiere revisión científica, storyboard, voz, mezcla, render y QA. No es un video final.
