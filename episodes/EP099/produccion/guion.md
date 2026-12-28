# BER: SIMULACIÓN QPSK VS 16-QAM

## Escena 1: Medir el error de bit

La tasa de error de bit es el cociente entre bits incorrectos y total transmitido. Veinticinco errores en diez mil bits equivalen a cero coma veinticinco por ciento.

## Escena 2: Un canal con ruido gaussiano

En nuestro modelo, al símbolo enviado le sumamos ruido gaussiano blanco complejo. Las dos componentes del ruido son independientes. Cada una tiene varianza igual a la mitad de la densidad de ruido. Suponemos recepción coherente, sincronización ideal y ausencia de codificación correctora.

## Escena 3: Igual relación energía de bit / ruido

Normalizamos la energía media por símbolo a uno. La energía por bit depende de cuántos bits lleva cada símbolo. Fijamos la relación energía de bit a densidad de ruido. No la energía por símbolo respecto al ruido. Por eso la varianza de ruido depende del esquema que estamos comparando.

## Escena 4: Simulá y decidí por distancia

El código genera ruido, recibe símbolos y decide por mínima distancia euclídea. Después compara las etiquetas Gray enviadas y recibidas. Simulamos doscientos mil símbolos por esquema y punto.

## Escena 5: Resultados Monte Carlo

En este intervalo, la constelación de cuatro puntos tiene menor tasa de error. A seis decibeles estimamos cerca de cero coma veinticinco por ciento. La otra opción da dos coma ocho por ciento. Son resultados de una simulación controlada, no una medición de un enlace físico.
