# ES002 v4: Paradoja del cumpleaños
Estado: reconstrucción visual silenciosa, para revisión de José. No se reusa el MP4 r2, ni se inicia audio/publicación.

## Diferencial narrativo del segundo análisis
El espectador resuelve una incógnita desde el primer fotograma: una multitud de 23 fechas distintas salvo un par que comparte 14/05. Las fechas entran en pantalla, el par se separa y amplía, y aparece el resultado del modelo, 50,73%, antes del segundo 7. El ejemplo es ilustrativo, no un estimador.
Luego, comparación controlada con dos grupos de idéntico tamaño y distribución visual: solo pares con una persona de referencia (22) vs todos los pares (253), visualizando el aumento de conexiones. Resultado 5,86% vs 50,73%. Se propone multiplicar pares y el triángulo A=B, B=C obliga A=C, mostrando por qué no es una colección de 253 ensayos mutuamente independientes. La siguiente recompensa es el método correcto: una rejilla de 365 fechas, las personas ocupan celdas distintas, cada factor y la barra de probabilidad del complemento decrecen a medida que crece n. La curva se dibuja con marcador de valor y cruza 50% exactamente entre 22 y 23 personas; 57 alcanza 99,01%. Cierre visual por palomar: se llenan 365 fechas, una persona 366 debe repetir alguna, principio general. La geometría de calendario/grafo/curva es 2D; no se añade 3D ornamental.

## Guion de locución propuesto para sincronización después de aprobación
1. «Te muestro 23 personas. ¿Encontrás dos con el mismo día y mes de nacimiento? Ahí están. En este grupo hipotético observamos una coincidencia. Pero ¿qué probabilidad había de que ocurriera? En un modelo ideal, más del cincuenta por ciento.»
2. «¿Cómo puede ser? Cambiemos una sola cosa. A la izquierda comparamos los cumpleaños de todos con el tuyo: veintidós pares. A la derecha cualquiera puede coincidir con cualquiera. Son veintidós, más veintiuno, hasta uno: doscientos cincuenta y tres. El primer evento es apenas 5,86 por ciento; el segundo, 50,73 por ciento.»
3. «Pero los pares no son mutuamente independientes. Si A y B comparten cumpleaños, y B y C también, entonces A coincide con C. No podemos multiplicar 253 ensayos independientes.»
4. «Calculemos lo contrario: que todos tengan fechas distintas. La primera persona tiene 365 posibilidades de 365, la segunda 364, la tercera 363, y así. Cada factor supone que las anteriores no coincidieron. Para 23 personas, el producto da 49,27 por ciento. Al restar de uno, obtenemos 50,73 por ciento.»
5. «El modelo supone 365 fechas equiprobables e independientes y no contempla el 29 de febrero. Veintidós personas quedan debajo del cincuenta; veintitrés lo superan. Con cincuenta y siete llegamos al 99,01 por ciento.»
6. «Si hay 365 fechas y 366 personas, alguna fecha debe repetirse. Es el principio del palomar. Y esta última garantía no necesita independencia ni equiprobabilidad.»

## Teoría y evidencia
Las fórmulas y ejemplos se comprobaron desde fracciones exactas y enumeración directa; QA_checks.json recoge 17 grupos de pruebas, 366 comparaciones factoriales, 34.637 asignaciones enumeradas.
Para 1≤n≤365, fechas IID uniformes, P(no hay coincidencias)=∏_{i=0}^{n−1}(365−i)/365 y P(al menos una coincidencia)=1−P(no coincidencias). Para n=0, P=0. Para n>365, P=1 incluso sin uniformidad ni independencia. Para 23 personas y una referencia fija dentro del grupo, P=1−(364/365)^22=0,05857132526434334, no P(cualquier par)=0,5072972343239854. P22=0,47569530766255006; P57=0,9901224593411699. Los 253 pares son no ordenados; indicadores de igual fecha son independientes dos a dos, pero no mutuamente. A=B y B=C implican A=C, con prob. condicional 1 frente a no condicional 1/365. Para n=365, existe posibilidad estrictamente positiva de que todos sean distintos; la garantía llega en n=366. Ilustración reproducible: asignaciones EX del modelo, permutadas semilla 420, tiene precisamente un par (14/05, índice ordinal 134). Grid exacto de 365 celdas y muestra hipotética condicionada sin colisión de 23 asignaciones distintas. Valores incorporados en los fotogramas a partir de las funciones p_any/p_fixed y redondeo decimal.

## Fuentes
- MIT 6.436J Fundamentals of Probability, Fall 2018, Lecture 5, Example 3: https://ocw.mit.edu/courses/6-436j-fundamentals-of-probability-fall-2018/491fa11552c94413806e5a09a9d6c237_MIT6_436JF18_lec05.pdf
- Lehman, Leighton & Meyer, MIT 6.042J Mathematics for Computer Science, ch. 16, §16.5: https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/9907ae0740731964bce45d8fc06989d2_MIT6_042JF10_chap16.pdf
- Mahajan, The Art of Insight in Science and Engineering (MIT Press), §4.4: https://live.ocw.mit.edu/courses/res-6-011-the-art-of-insight-in-science-and-engineering-mastering-complexity-fall-2014/3bca850386a3005c22134fa62fb3bad5_MITRES_6-011F14_art_insfin.pdf
- MIT 6.1200J Mathematics for Computer Science Spring 2024 Lecture 20: https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/mit6_1200j_s24_lec20.pdf

## Corrección visual r2
Tras examinar 31 fotogramas de r1 se reemplazan transiciones que interpolaban letras/números por texto estable y fundidos; primer cuadro presenta las 23 fechas completas y ripple de tarjetas, no una pantalla mayormente vacía; se separa mejor resultado de las tarjetas; las hipótesis indican cumpleaños independientes y fechas equiprobables; la conclusión de dependencia aparece explícita y el contador de ocupación se sincroniza exactamente con el número de celdas rellenas. Referencias MIT 6.436J (p. 2, Example 3) y 6.042J (def. 16.3.1) reabiertas y contrastadas con las fórmulas.

## Corrección visual r3
R2 verificó todos los glifos estables, pero en el cambio de titular/pie aún convivían dos líneas durante un breve fundido. R3 reemplaza por cortes limpios y entrada del valor; el valor final en barra complementaria también entra luego de retirar la expresión. No cambia teoría, duración nominal ni diseño.

### Locución compacta orientativa (adaptar a tiempo real de máster, después de aprobación)
- 0–6 s: «Encontrá dos cumpleaños iguales. Son veintitrés personas. La probabilidad de un par supera el cincuenta por ciento.»
- 6–13 s: «Compartir cumpleaños con vos son veintidós pares. Cualquiera con cualquiera son doscientos cincuenta y tres. ¡Qué diferencia!»
- 13–16 s: «No son mutuamente independientes: dos igualdades obligan una tercera.»
- 16–24 s: «Calculemos lo contrario: todos distintos. Cada cumpleaños elimina una fecha disponible. Multiplicamos factores condicionales.»
- 24–29 s: «Restamos de uno. Modelo: fechas equiprobables y cumpleaños independientes.»
- 29–38 s: «Veintidós personas quedan debajo de la mitad. Veintitrés la superan. Con cincuenta y siete llegamos al noventa y nueve por ciento.»
- 38–45 s: «Con trescientas sesenta y seis personas y trescientas sesenta y cinco fechas, la coincidencia es segura.»

## QA visual final r3: PASS
Duración 45,041667 s, 1081 cuadros a 24 FPS, resolución 540×960 nativa Manim Cairo, sin pista de audio. Decodificación íntegra sin errores; 35 fotogramas muestreados a lo largo de toda la secuencia revisados visualmente. Primer frame presenta 23 fechas, el reto se comprende sin audio; revelación destacada de 14/05 y 50,73% completamente legible a 4,45 s. Primeros segundos sin texto fundido simultáneo. El reenganche conserva exactamente el mismo n y distribución circular, con pares que evolucionan, valores y dependencia correctos. Productos condicionales con rejilla y barra; concluye con 366. Se mantiene la hipótesis explícita y se corrige nomenclatura; no hay textos permanentes superpuestos ni glifos cuadrados. Preliminar exacta pendiente de aprobación, no máster.
