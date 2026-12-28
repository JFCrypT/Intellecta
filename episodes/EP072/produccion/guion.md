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

**Ajuste de locución no material, cue 10:** «El estudio midió el tiempo por token. El modelo tenía ciento setenta y cinco mil millones de pesos.». Se conserva el fotograma aprobado con GPTQ, OPT-175B, latencia por token y fuente Tabla 6. La primera síntesis no confirmó términos en ASR; reformulación conserva el sentido técnico y evita siglas confusas.

**Ajuste de locución no material, cues 11–12:** «La configuración FP16 usó cinco GPU. Tardó doscientos treinta milisegundos por token. Con una sola GPU del mismo tipo y pesos de tres bits, tardó setenta y uno. Cociente: tres coma veinticuatro.». El primer intento de voz confundió A100 de 80 GB como 180 GB en ambos ASR; se mantienen explícitos modelo A100 y 80 GB en el fotograma, cinco frente a una GPU del mismo tipo y precisiones, las dos latencias y cociente siguen en narración. Sin modificación visual ni teórica.

**Retomas AAC no materiales:** cue4 expresa exactamente la misma memoria en bytes decimales (7 GB=7×10⁹ B; 3,5 GB=3,5×10⁹ B), para eliminar ambigüedad de ASR entre GB y Gb. Cue12 mantiene 71 ms, tres bits, una GPU y razón 3,24, reemplaza “cociente” por “relación” debido a ASR en AAC. Fotogramas, valores y fuentes sin cambios.

**Cue12, segunda retoma:** se sustituye la sigla oral GPU por “tarjeta gráfica del mismo tipo”, porque ambos ASR confundían GPU con CPU. Se mantiene exactamente el contraste de 5 frente a 1 GPU según la tabla, mismos valores y fuente, ninguna modificación de imagen.
