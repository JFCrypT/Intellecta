# EP050 · Guion v1.0

| Escena | Narración |
|---|---|
| 1 | ¿Cómo integra un Arduino el error de un controlador PID? No recibe la función continua, sino una muestra de error en cada período. Supondremos un error lineal ilustrativo, medido en radianes. |
| 2 | La integral es un estado que acumula área con signo. Multiplicada por la ganancia integral, produce una acción de control; por ejemplo, en voltios. Las unidades de la ganancia dependen de entrada y salida. |
| 3 | Con rectángulo izquierdo, sumamos el producto del error anterior por el período de muestreo. En un segundo obtenemos uno coma tres siete cinco radián segundos. |
| 4 | Con trapecios usamos también la muestra actual. El promedio de ambas alturas multiplicado por el período da el área aproximada. No evaluamos un punto intermedio. |
| 5 | En Arduino, precalculamos la mitad del período. A cada nueva muestra sumamos el trapecio y actualizamos el error anterior. La diferencia computacional respecto al rectángulo es pequeña. |
| 6 | La referencia analítica es uno coma cinco radián segundos. Aquí el trapecio es exacto porque el error es lineal. Un controlador real debe contemplar tiempo de muestreo y antiwindup si el actuador satura. |
