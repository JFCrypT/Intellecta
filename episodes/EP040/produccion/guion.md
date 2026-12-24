# EP040 · Euler vs Runge–Kutta 4
| Escena | Narración |
|---|---|
| 1 | ¿Cómo aproximamos la evolución de un sistema cuando no tenemos una solución exacta? Comparamos Euler y Runge Kutta de cuarto orden. |
| 2 | Usamos la ecuación diferencial y prima igual a menos y, con condición inicial uno. Como conocemos la solución exponencial exacta, podemos medir el error. |
| 3 | Euler evalúa la pendiente inicial y avanza una distancia proporcional al paso. Con medio segundo, el primer resultado es cero coma cinco. |
| 4 | Runge Kutta usa cuatro pendientes: al inicio, dos estimaciones intermedias y al final. Las combina con pesos uno, dos, dos y uno. |
| 5 | Mismo paso, distinta precisión. La curva verde sigue mucho mejor a la exacta. Al segundo dos, el error de Runge Kutta es mucho menor. |
| 6 | Reducir el paso reduce el error global: típicamente, Euler tiene orden uno y Runge Kutta orden cuatro, bajo condiciones de suavidad. |
| 7 | Pero Runge Kutta evalúa cuatro veces la función por paso. La elección depende de precisión, estabilidad y costo computacional. |
