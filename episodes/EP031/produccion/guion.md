# EP031 — Filtros activos

Preproducción revisada, sin aprobación, voz ni MP4.

| Escena | Narración |
|---|---|
| 1 | Una señal puede mezclar varias frecuencias. Para diseñar filtros, normalizamos la variable de Laplace dividiendo ese por omega de corte. Así trabajamos con coeficientes adimensionales. |
| 2 | La entrada contiene tres senoidales de igual amplitud, de veinte, cien y quinientos hertz. Cada filtro modifica su amplitud y fase. |
| 3 | Para una célula pasa bajos Sallen Key de segundo orden, la transferencia normalizada vale uno sobre el polinomio con coeficientes a y b. En Butterworth, valen raíz de dos y uno. |
| 4 | El pasa altos se obtiene sustituyendo la variable normalizada por su inversa. Con capacitores iguales y ganancia unitaria, podemos calcular resistencias a partir de los coeficientes. |
| 5 | Con un pasa altos de cincuenta hertz y un pasa bajos de doscientos en cascada, multiplicamos las transferencias. La señal de cien hertz pasa preferentemente. |
| 6 | Para rechazar una banda, conectamos el pasa bajos y el pasa altos en paralelo mediante un sumador. No sumamos módulos, porque cada rama tiene fase. |
| 7 | Dos células de segundo orden forman una rama de cuarto orden. Cuatro células en cascada permiten un pasa banda de octavo orden. Compará Butterworth, máximamente plano, con Chebyshev, de transición más abrupta y rizado. |
