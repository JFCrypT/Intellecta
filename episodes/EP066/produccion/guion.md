# SLH-DSA: FIRMAS HASH

## Escena 1: ¿Firmar solamente con hashes?

SLH-DSA es una alternativa poscuántica basada en hash, derivada de SPHINCS más. No necesita llevar un contador persistente de índices entre firmas; sigue teniendo una clave privada.

## Escena 2: Árbol de Merkle

Un árbol de Merkle combina pares de nodos mediante una función hash. Cuatro hojas producen dos nodos internos y finalmente una raíz. Esta raíz compromete el conjunto de hojas.

## Escena 3: Camino de autenticación

Si queremos comprobar la hoja cero, no necesitamos descargar todo el árbol. Conocemos su hermano, la hoja uno, y el nodo del otro subárbol. Aplicando los hashes en el orden correcto reconstruimos la raíz.

## Escena 4: Construcción SLH-DSA

SLH-DSA combina un conjunto de árboles FORS con un hipertree de XMSS. Cada capa utiliza firmas WOTS más. El verificador reconstruye la raíz final y la compara con la clave pública.

## Escena 5: Tamaño frente a velocidad

Para SHA dos ciento veintiocho, la variante ese produce firmas de siete mil ochocientos cincuenta y seis bytes; la variante efe, de diecisiete mil ochenta y ocho. Las claves públicas tienen treinta y dos bytes. Elegir depende del ancho de banda y del tiempo de firma.
