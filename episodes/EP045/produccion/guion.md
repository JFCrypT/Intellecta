# EP045 · Guion v1.0

| Escena | Narración |
|---|---|
| 1 | En control digital, las señales se representan por muestras. La transformada Z permite estudiar esas secuencias y sus sistemas mediante una variable compleja. |
| 2 | Partimos de una planta de primer orden con ganancia unitaria. Si la entrada se mantiene constante entre muestras, el modelo discreto tiene un factor exponencial. Elegimos el período para que valga cero coma cinco. |
| 3 | La Z de una secuencia suma sus valores multiplicados por z elevado a menos k. Un retardo de una muestra equivale a multiplicar por z inversa. |
| 4 | Con condiciones iniciales nulas despejamos la función de transferencia. El polo está en cero coma cinco, dentro del círculo unitario; para esta planta causal, el sistema es estable. |
| 5 | La respuesta empieza en cero y sube a cero coma cinco, cero coma setenta y cinco y cero coma ochocientos setenta y cinco. Se acerca a uno. |
| 6 | En el microcontrolador la ecuación en diferencias se implementa de forma directa. La transformada Z conecta el modelo, la estabilidad y el algoritmo que se ejecuta a cada período. |
