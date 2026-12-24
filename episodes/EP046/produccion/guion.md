# EP046 · ML-KEM y criptografía poscuántica
| Escena | Narración |
|---|---|
| 1 | Una computadora cuántica suficientemente potente amenazaría varios algoritmos actuales. ML-KEM es un mecanismo estandarizado para establecer claves, con resistencia cuántica esperada. |
| 2 | El receptor crea una clave pública y otra privada. El emisor encapsula un secreto con la pública y transmite un criptograma. El receptor lo decapsula. |
| 3 | La dificultad matemática está relacionada con aprender secretos a partir de ecuaciones modulares con pequeños errores. Aquí vemos un ejemplo diminuto, que no es seguro. |
| 4 | ML-KEM extiende esta idea a vectores y matrices de polinomios en un anillo de coeficientes modulares. No es simplemente una matriz de enteros. |
| 5 | Durante la encapsulación, la clave pública y valores aleatorios permiten generar un secreto compartido junto con el encapsulado. Solo se transmite este último. |
| 6 | La decapsulación comprueba internamente el criptograma. Si está modificado, genera un secreto sustituto: rechazo implícito, no un mensaje de error que revele detalles. |
| 7 | El estándar define tres conjuntos de parámetros. A mayor nivel, aumenta el tamaño de las claves y del encapsulado. Los secretos miden siempre treinta y dos bytes. |
| 8 | ML-KEM no autentica identidades por sí solo. Hay que integrarlo en un protocolo autenticado y usar las claves derivadas con un cifrado simétrico. |
