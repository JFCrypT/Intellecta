# Integración numérica — EP048, EP049, EP050 y CS020

Previsualizaciones completas y silenciosas de un ciclo de divulgación, no piezas finales/publicadas. Se mantuvieron los tres ejemplos originales y las cinco placas de CS020. El gráfico usa coordenadas de las funciones analíticas y polígonos/curvas de aproximación exactos para los nodos definidos. No requiere una representación 3D, pues se trata de áreas y funciones de una variable.

## EP048 — Rectángulos y trapecios
1. **Gancho:** dos gráficos iguales con cuatro intervalos; rectángulo izquierdo y trapecio. «¿La misma malla, menos error? En este ejemplo, con idénticas muestras, los trapecios aproximan notablemente mejor el área».
2. **Integral exacta:** «La integración numérica aproxima el área con signo. Para x al cuadrado, entre cero y dos, el valor exacto es ocho tercios. Dividimos el intervalo en cuatro pasos de medio».
3. **Rectángulos:** construcción sucesiva de cada celda. «Cada rectángulo izquierdo usa la altura inicial. Multiplicamos cero coma cinco por la suma de las cuatro muestras izquierdas: obtenemos uno coma setenta y cinco. Con las derechas, tres coma setenta y cinco».
4. **Trapecios:** unión de cada par de nodos. «En cambio, el trapecio toma el promedio de ambas alturas. Con exactamente los mismos nodos, obtenemos dos coma setenta y cinco».
5. **Regancho/error:** barras a escala real de error absoluto. «Comparamos contra el valor exacto: los errores son cero coma novecientos diecisiete, uno coma cero ocho tres y cero coma cero ochenta y tres tres. Aquí el trapecio es mucho más preciso».
6. **Refinamiento:** cambio de cuatro a ocho trapecios y cota. «Al reducir el paso a la mitad, para esta función el error baja cuatro veces. Con segunda derivada continua, el método compuesto tiene error de orden cuadrático en el paso».
7. **Respuesta aplicada:** alternativas para actualizar un acumulador. «En un microcontrolador, el rectángulo usa el error anterior. El trapecio suma el actual y el anterior, multiplicados por la mitad del paso. Con paso fijo, precalculamos esa mitad. Solo añade una suma, sin evaluar muestras intermedias».

## EP049 — Simpson 1/3
1. **Gancho:** comparación gráfica sobre x⁴; evidencia numérica. «¿Una parábola aproxima mejor el área? Con cinco nodos en el mismo intervalo, Simpson produce seis coma cuatro uno seis siete, frente a siete coma cero seis dos cinco de trapecios. El valor exacto es seis coma cuatro».
2. **Integral exacta:** «Integramos x a la cuarta entre cero y dos; dividimos el intervalo en cuatro pasos iguales de medio».
3. **Interpolación:** «Simpson aproxima cada par de intervalos con una parábola que coincide con tres nodos equidistantes. No coincide en toda la curva. Los valores del primer grupo son cero, cero coma cero seis dos cinco y uno».
4. **Regla simple:** zoom del primer par, pesos 1,4,1. «El nodo central recibe peso cuatro. Multiplicamos la suma ponderada por h sobre tres, obteniendo cinco veinticuatroavos. La parábola puede cruzar el eje; la integral es un área con signo».
5. **Compuesta:** muestra cinco nodos y pesos exactos. «Para cuatro intervalos, los pesos son uno, cuatro, dos, cuatro, uno. n debe ser par y h uniforme. El resultado de Simpson es seis coma cuatro uno seis siete».
6. **Regancho:** barras de error. «Compará los errores: cero coma seis seis dos cinco y cero coma cero uno seis siete. Simpson es exacto para polinomios hasta grado tres. Con cuarta derivada continua, tenemos esta cota de error».
7. **Respuesta:** «Trapecios procesa cada intervalo, Simpson requiere pares. Para x a la cuarta, reducir el paso a la mitad divide el error de Simpson por dieciséis. Ambos reutilizan muestras; si hay ruido o discontinuidades, no se garantiza la mejora».

## EP050 — Integración digital del PID en Arduino
1. **Gancho:** dos áreas comparables con la misma señal lineal. «¿Podés integrar mejor en Arduino? Con un error sintético lineal y cuatro pasos de un cuarto de segundo, el rectángulo produce uno coma tres siete cinco y el trapecio uno coma cinco radianes segundo».
2. **Qué integra:** «El error es la diferencia entre la referencia y la salida. El microcontrolador recibe muestras; este ejemplo supone el error ideal uno más t».
3. **Término integral:** «El estado acumulado representa la integral del error. Si medimos el error en radianes, el acumulador se expresa en radianes segundo. La ganancia integral convierte el estado a la unidad de la acción».
4. **Rectángulo:** «Usamos el error anterior. En el primer paso el área vale cero coma veinticinco; al cuarto, uno coma tres siete cinco».
5. **Trapecio:** «Promediamos los errores anterior y actual. El primer paso da cero coma dos ocho uno dos cinco. Al cuarto paso, uno coma cinco».
6. **Código parte 1/2:** «Este sketch independiente inicializa el acumulador y el error previo. micros guarda el instante inicial. La señal es sintética, no acciona un motor».
7. **Código parte 2/2:** «El bucle espera el intervalo mínimo, mide el tiempo real en microsegundos y lo convierte a segundos. Actualiza el error sintético, acumula el trapecio y guarda la muestra anterior. Serial imprime el término integral».
8. **Resultado y limitación:** «Para un segundo ideal, la ganancia dos produce tres voltios. El trapecio es exacto aquí por tratarse de una función lineal. El tiempo real de ejecución puede variar y este código no fija exactamente el instante final. En un controlador real, considerá antiwindup cuando el actuador satura».

## CS020 — cinco placas
1. Rectángulos izquierdo/derecho: fórmulas simple/compuesta, índices, ejemplo x², orden.
2. Trapecios: interpolación lineal, fórmulas simple/compuesta, suma interior y ejemplo x².
3. Simpson 1/3: regla simple y compuesta, pesos, paridad, exactitud, ejemplo x².
4. Cotas del error absoluto de los tres métodos, hipótesis de suavidad, errores del ejemplo.
5. Estado integral PID con algoritmos discretos, unidades, saturación/antiwindup, costo y ejemplo lineal.

## Bibliografía y fuentes técnicas contrastadas
- NIST Digital Library of Mathematical Functions, [§3.5: Quadrature](https://dlmf.nist.gov/3.5), fórmulas y términos de error de trapecios/Simpson.
- Gilbert Strang y Edwin «Jed» Herman, *Calculus Volume 2*, OpenStax, [§3.6 Numerical Integration](https://openstax.org/books/calculus-volume-2/pages/3-6-numerical-integration), reglas de cuadratura, cotas y convergencia.
- Arduino, [micros()](https://docs.arduino.cc/language-reference/en/functions/time/micros), unidad temporal, valor unsigned long, retorno de tiempo transcurrido.
- MathWorks, [PID Controller](https://www.mathworks.com/help/simulink/slref/pidcontroller.html), acción integral y discretización; [Anti-Windup Control Using PID Controller Block](https://www.mathworks.com/help/simulink/slref/anti-windup-control-using-a-pid-controller.html), importancia de limitar windup con actuadores saturados.
- Originales aprobados: integration.py y las 19 placas de EP048/049/050 (6+6+7); cinco placas originales CS020. El sketch ejemplo_pid_integral.ino se transcribió de las dos placas originales, sin cambiar lógica ni parámetros; fue contrastado mediante harness C++ de escritorio.

## Límites temporales (segundos)
- EP048: 0.000 · 5.708 · 10.625 · 17.000 · 23.292 · 29.500 · 35.417 · 41.750
- EP049: 0.000 · 5.625 · 10.375 · 16.667 · 22.292 · 28.083 · 34.250 · 40.708
- EP050: 0.000 · 5.333 · 9.958 · 16.292 · 22.542 · 28.792 · 35.792 · 42.792 · 50.000
