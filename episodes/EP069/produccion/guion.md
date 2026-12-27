# BENCHMARK CPU VS GPU

## Escena 1: Multiplicación de matrices

Comparemos una operación real: multiplicación de matrices. Cada entrada de la matriz resultado se calcula mediante productos y sumas. Para matrices cuadradas grandes, hay mucho trabajo que se puede distribuir.

## Escena 2: Mismo cálculo; dos bibliotecas

Generamos las matrices una sola vez, con los mismos datos y el mismo tipo. NumPy realiza el producto en CPU y CuPy el producto en GPU. Las bibliotecas optimizadas hacen la comparación más útil que un bucle Python ingenuo.

## Escena 3: Medí el tiempo correctamente

El reloj de CPU no sabe cuándo termina una operación asíncrona de GPU. Sincronizamos antes y después de la medición, descartamos el calentamiento y repetimos siete veces. El reloj mide tiempo de pared con datos residentes, no solo tiempo interno del kernel. Medimos además el flujo completo.

## Escena 4: Mediciones publicadas: 465 × 465

Un estudio de Lykov y colaboradores reportó dieciséis milisegundos con NumPy en CPU y cero coma tres milisegundos con CuPy en una V100 para matrices complejas de cuatrocientos sesenta y cinco por cuatrocientos sesenta y cinco. Con esos tiempos redondeados, la división da cincuenta y tres coma tres; los autores informan una aceleración cercana a cincuenta veces. Son mediciones publicadas, no nuestras.

## Escena 5: Una matriz pequeña puede perder

En ese mismo estudio, cuando la matriz es de diez por diez, NumPy tarda cinco coma ocho microsegundos y el mejor backend GPU, PyTorch, veintisiete. No es CuPy en esa segunda medición. El caso ilustra el costo fijo de usar una GPU en problemas pequeños.

## Escena 6: Cómputo frente a tiempo total

Distinguimos el cálculo con arrays residentes del flujo completo. Si las etapas no se solapan, sus duraciones se suman; en presencia de solapamiento medimos directamente el tiempo total de pared. Si necesitamos copiar de ida y vuelta cada vez, podemos perder toda la aceleración.

## Escena 7: Repetí el benchmark vos mismo

El benchmark reproducible compara distintos tamaños, usa los mismos datos, verifica el error y reporta ambos tiempos de GPU. No hay un factor de aceleración universal. Elegí el computador que minimiza el tiempo real para tu problema.
