# CPU Y GPU: PARALELISMO

## Escena 1: ¿Por qué usar una GPU?

Una CPU generalista cuenta con núcleos complejos que optimizan la latencia y ejecutan instrucciones variadas. Una GPU dedica muchos recursos al rendimiento agregado de tareas paralelas. Ambas pueden ejecutar trabajo en paralelo; no son excluyentes.

## Escena 2: Paralelismo de datos

En una suma de vectores, cada posición es independiente. Podemos calcular todas las sumas de manera concurrente. No todo algoritmo permite este tipo de paralelismo.

## Escena 3: Modelo de programación CUDA

CUDA organiza el trabajo en una grilla, compuesta por bloques de hilos. Un kernel es la función que cada hilo ejecuta. Los bloques se asignan a multiprocesadores de flujo, llamados SM.

## Escena 4: Hilos, índices y warps

El índice de un hilo se calcula multiplicando el índice de bloque por su tamaño y sumando su índice local. Los hilos de un bloque se agrupan en warps de treinta y dos. Las ramas divergentes pueden disminuir el aprovechamiento.

## Escena 5: Host y dispositivo

El host, la CPU, prepara los datos y solicita trabajo al dispositivo. Copia los datos a memoria de GPU y lanza el kernel. Recupera el resultado cuando hace falta. El costo de transferencia puede superar la ventaja de una operación pequeña.

## Escena 6: ¿Cuándo conviene cada uno?

La CPU puede convenir para tareas pequeñas, secuenciales o con pocas operaciones. La GPU brilla en matrices grandes, simulaciones paralelizables y procesamiento masivo de datos. La elección debe medirse en cada caso.
