# LLM: CUANTIZACIÓN Y RENDIMIENTO

## Escena 1: ¿Qué ocupa un modelo?

Los pesos ocupan memoria. Multiplicá el número de parámetros por los bits por peso y dividí por ocho. El resultado está en bytes y no incluye la memoria auxiliar.

## Escena 2: FP16, INT8 e INT4

Con siete mil millones de pesos, dieciséis bits por peso ocupan catorce gigabytes ideales. Ocho bits ocupan siete gigabytes. Cuatro bits ocupan tres coma cinco gigabytes. La memoria total incluye escalas, metadatos, caché y activaciones.

## Escena 3: De un real a un entero

En este ejemplo simétrico dividimos cada peso por una escala de cero coma uno. Redondeamos y saturamos entre menos siete y siete. Multiplicando por la escala reconstruimos el peso.

## Escena 4: ¿Cuánto error agrega?

Con el código calculamos los errores de cuatro pesos de ejemplo. Sin saturación el error de redondeo no supera media escala. El último peso satura.

## Escena 5: Una comparación publicada

El estudio GPTQ midió latencia por token en el modelo OPT de ciento setenta y cinco mil millones de pesos. Con cinco GPU A100 de ochenta gigabytes, FP16 tardó doscientos treinta milisegundos por token. Con una GPU A100 y pesos de tres bits, tardó setenta y uno. Cociente: tres coma veinticuatro. Es un dato publicado, con configuraciones distintas, lote de uno y ciento veintiocho tokens generados.

## Escena 6: Qué comparar en tu equipo

Medí memoria, latencia, velocidad y calidad bajo condiciones comparables; no extrapoles el estudio a cuatro bits. La cuantización no garantiza aceleración ni preserva toda la calidad.
