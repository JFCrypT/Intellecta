# EP087 v1.1

## Escena 1 — ¿Cómo se mueve la punta?
El Jacobiano de posición contiene las derivadas parciales horizontal y vertical respecto a los ángulos. Al multiplicarlo por las velocidades articulares obtenemos la velocidad de la punta.

## Escena 2 — Construí el Jacobiano
La primera fila contiene derivadas de equis; la segunda, de ye. Cada columna indica el aporte de una articulación al movimiento de la punta.

## Escena 3 — Ejemplo de velocidad
Con velocidades de cero coma uno y cero coma dos radianes por segundo, el ejemplo da dos componentes. Menos cero coma cero cuarenta y cinco en equis y cero coma cero veinte en ye, metros por segundo.

## Escena 4 — ¿Cuándo es singular?
El determinante es el producto de longitudes por el seno del segundo ángulo. Vale cero si el brazo está extendido o plegado. Se pierde una dirección instantánea de movimiento.

## Escena 5 — Trayectoria cartesiana interior
Elegimos un segmento interior al alcance de un brazo de mesa. El parámetro ese, de cero a uno, no es un tiempo físico. Usamos una misma rama y revisamos que ninguna de cien muestras sea singular.

## Escena 6 — Validá la simulación
Aplicamos la inversa y luego la directa a cien puntos del segmento. El error es la distancia entre punto pedido y calculado. Es error geométrico numérico, no una medida de seguimiento ni restricciones físicas.
