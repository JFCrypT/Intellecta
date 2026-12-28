# RAG: SIMILITUD Y RECUPERACIÓN — v1.1 aprobada

## Escena 1: ¿Qué vector se parece a la consulta?

Convertimos pregunta y fragmentos a vectores de un mismo espacio. En este ejemplo los vectores son manuales, para comprobar los cálculos.

## Escena 2: Similitud coseno

La similitud mide el coseno del ángulo entre vectores no nulos. El producto interno es tres, las normas raíz de dos y raíz de cinco. Dividimos tres por raíz de diez, cerca de cero coma nueve cuatro nueve. No es una probabilidad.

## Escena 3: Ordenar candidatos

El segundo coseno vale cerca de cero coma tres uno seis, el tercero vale cero. Seleccionamos los dos mejores. El segundo no responde la consulta.

## Escena 4: Implementación en NumPy

En Python, normalizamos las filas y la consulta para calcular sus productos. Ordenamos las puntuaciones. La búsqueda aproximada requiere evaluar su exactitud.

## Escena 5: Medir la recuperación

Solo un documento es relevante y lo recuperamos. El recall vale uno. Uno de los dos recuperados es relevante. La precisión vale cero coma cinco.
