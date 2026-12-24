# EP006 · Guion v1.0 candidato

| 1 | Imaginá buscar un número en una lista ordenada. La búsqueda binaria no necesita recorrer uno por uno los elementos, porque aprovecha el orden. |
| 2 | Usaremos dieciséis números impares, desde uno hasta treinta y uno, y buscaremos veintinueve. Cada paso compara el elemento central del intervalo todavía posible. |
| 3 | Con índices desde cero, el primer punto medio es siete: el valor es quince. Como veintinueve es mayor, descartamos todo hasta ese punto. |
| 4 | El nuevo medio vale veintitrés. Tenemos que avanzar otra vez a la derecha. Después aparece veintisiete, también menor que el número buscado. |
| 5 | En el cuarto paso encontramos veintinueve, en la posición catorce. Si el intervalo quedara vacío, sabríamos que el elemento no aparece. |
| 6 | En el peor caso el número de comparaciones crece logarítmicamente: para un millón de elementos, como máximo veinte comparaciones de valores. Pero el arreglo ya tiene que estar ordenado. |
