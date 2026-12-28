# CONSTELACIONES: QPSK Y 16-QAM

## Escena 1: ¿Qué es una constelación?

Una constelación representa cada símbolo mediante dos coordenadas: en fase y en cuadratura. Podemos escribirlas como las partes real e imaginaria de un número complejo. Un símbolo puede representar varios bits.

## Escena 2: QPSK: cuatro fases

Con cuatro fases distintas y amplitud constante, cada símbolo lleva dos bits. Estos cuatro puntos tienen energía unitaria. El código Gray asigna etiquetas vecinas que difieren en un solo bit.

## Escena 3: 16-QAM: amplitud y fase

Con dieciséis puntos en cuadrícula, cada símbolo representa cuatro bits. Usamos cuatro niveles por eje. Dividimos por raíz de diez para normalizar la energía media a uno. Las etiquetas por eje siguen el orden Gray que ves en pantalla.

## Escena 4: Bits, símbolos y velocidad

La tasa binaria bruta es la tasa de símbolos por la cantidad de bits por símbolo. Con un millón de símbolos por segundo, obtenemos dos millones de bits. En dieciséis estados, cuatro millones de bits por segundo. No contamos sobrecarga ni codificación adicional.

## Escena 5: La contrapartida: distancia

A igual energía media de símbolo, los dieciséis puntos tienen menor distancia mínima. Eso no garantiza igual tasa de error, ni igual ancho de banda. Ahora podemos comparar ambas opciones bajo ruido.
