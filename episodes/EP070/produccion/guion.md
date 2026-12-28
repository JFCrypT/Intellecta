# LLM: TOKENS Y EMBEDDINGS

## Escena 1: ¿Cómo genera texto un LLM?

Un modelo autorregresivo estima probabilidades para el siguiente token. Elige uno, lo agrega al contexto y repite. No es una búsqueda literal de frases, aunque puede reproducir fragmentos memorizados.

## Escena 2: Tokenizar no es contar palabras

Un token puede representar una palabra, fragmento, espacio o puntuación. Partimos de Electrónica digital, con punto. Mostramos el espacio explícitamente. Los identificadores son inventados y dependen del tokenizador; la siguiente tabla representa otro vocabulario didáctico.

## Escena 3: Cada ID busca un vector

En otro vocabulario ilustrativo, la tabla de embeddings asigna un vector aprendido a cada índice, entre cero y tres. El token dos recupera la tercera fila, destacada. Estos componentes no son propiedades semánticas explícitas.

## Escena 4: Del contexto a los logits

Los embeddings pasan por capas del modelo, que combinan información del contexto. Una proyección final produce logits, una puntuación para cada posible token.

## Escena 5: Softmax: de logits a probabilidades

Con estos tres logits, softmax eleva cada puntuación como exponencial y normaliza. El token sí tiene cerca del sesenta y seis coma cinco por ciento. La selección voraz elige el más probable. Elegir al azar según las probabilidades puede dar otro.

## Escena 6: Probá la predicción en Python

Podemos calcular esta distribución con NumPy. Si a cada puntuación le restás el máximo, evitás exponenciales enormes. La generación voraz elige sí. El modelo amplía el contexto y calcula otra distribución. Puede terminar al emitir el token de cierre.
