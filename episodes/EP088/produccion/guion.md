# RAG: PREPARAR DOCUMENTOS — v1.1 aprobada

## Escena 1: ¿Cómo consulta una IA tus documentos?

RAG combina recuperación de información externa con generación. Los fragmentos condicionan la respuesta, pero no garantizan su verdad. Podemos actualizar el índice sin reentrenar el modelo.

## Escena 2: Fragmentar documentos

Dividimos documentos en fragmentos y conservamos su origen y versión. Con cien tokens por ventana y veinte de solapamiento, avanzamos ochenta. El solapamiento debe ser menor que la ventana. El corpus es inventado.

## Escena 3: Embeddings: texto a vector

Un embedding representa texto mediante un vector numérico. Estos tres componentes son ejemplos manuales, no salidas de un modelo.

## Escena 4: Indexar: vector + metadatos

Cada fila del índice reúne un vector con su identificador y fragmento. Podemos comparar todos los vectores o usar búsqueda aproximada, con sus límites.

## Escena 5: Preparación reproducible

El código construye un índice con tres vectores de tres componentes. Consultas y documentos requieren representaciones compatibles, no solo igual dimensión.
