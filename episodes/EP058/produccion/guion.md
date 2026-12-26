# Linealización en espacio de estados — narración final

## Escena 1

¿Cómo obtenemos un modelo lineal de un sistema no lineal? La dinámica depende de los estados y de la entrada.

## Escena 2

Buscamos un equilibrio para una entrada constante, donde las derivadas valen cero. Usamos perturbaciones respecto de ese punto.

## Escena 3

La matriz A contiene las derivadas parciales respecto de los estados. La matriz B contiene las derivadas respecto de las entradas.

## Escena 4

La primera derivada de estado es igual al segundo estado. La segunda es menos el cuadrado del primero, menos dos veces el segundo, más la entrada. En este ejemplo, el equilibrio es uno, cero, con entrada uno. La derivada del término cuadrático negativo vale menos dos en ese punto. La primera fila de A es cero, uno. La segunda es menos dos, menos dos. La matriz B es una columna con cero y uno.

## Escena 5

Para la salida también calculamos derivadas parciales. Si la salida es el primer estado, la derivada respecto de él vale uno. Las demás valen cero. La matriz de estados multiplica la perturbación de estado. La matriz de entradas multiplica la de entrada. La suma da la derivada de la perturbación de estado. La perturbación de salida coincide con la del primer estado. El modelo describe perturbaciones pequeñas alrededor del equilibrio.
