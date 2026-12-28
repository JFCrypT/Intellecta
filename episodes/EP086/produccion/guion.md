# EP086 v1.1

## Escena 1 — ¿Qué ángulos alcanzan un punto?
La cinemática inversa busca los ángulos que ubican la punta en el punto deseado. Puede haber varias soluciones.

## Escena 2 — ¿Existe una solución?
El radio mínimo es la diferencia absoluta de longitudes y el máximo, su suma. Sin topes ni obstáculos, el alcance es una corona entre cinco y treinta y cinco centímetros.

## Escena 3 — Resolvé el segundo ángulo
Por ley del coseno obtenemos el coseno del segundo ángulo. Debe estar entre menos uno y uno. Aquí vale cero: las ramas son noventa y menos noventa grados.

## Escena 4 — Resolvé el primer ángulo
Para el primer ángulo, restamos al ángulo del objetivo el ángulo interno formado por los eslabones. Usamos atan dos para distinguir cuadrantes. La rama condiciona ese primer ángulo.

## Escena 5 — Dos configuraciones posibles
Una solución es cero y noventa grados; la otra, setenta y tres coma setenta y cuatro y menos noventa. La posición de la punta coincide, pero cambia la orientación final.

## Escena 6 — Verificá ambas ramas
El código NumPy valida el alcance y el signo, más uno o menos uno, de cada rama. Verificamos ambas soluciones por cinemática directa. Las restricciones mecánicas reales se comprueban aparte.
