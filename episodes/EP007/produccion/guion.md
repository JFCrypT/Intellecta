# EP007 · Guion v1.0 candidato

| 1 | Al entrenar un modelo queremos reducir una función de pérdida. El descenso por gradiente actualiza sus parámetros usando la dirección en la que la pérdida disminuye localmente. |
| 2 | Consideremos una pérdida muy sencilla, el cuadrado de la diferencia entre el parámetro y dos. Su mínimo vale cero y se alcanza cuando el parámetro vale dos. |
| 3 | La derivada vale dos por el parámetro menos dos. Restamos esa derivada multiplicada por una tasa de aprendizaje. En varias dimensiones usamos el vector gradiente. |
| 4 | Empezamos en menos uno con tasa cero coma dos. Primero llegamos a cero coma dos, después a cero coma noventa y dos. Las iteraciones se acercan al mínimo. |
| 5 | Pero un paso demasiado grande puede sobrepasarlo. Con cero coma nueve, la trayectoria oscila y converge lentamente. Con uno coma uno, se aleja cada vez más. |
| 6 | En este ejemplo la condición de convergencia es una tasa estrictamente entre cero y uno. Para problemas reales esa condición depende de la superficie de pérdida. |
