# CUÁNTICA Y CRIPTOGRAFÍA

## Escena 1: ¿Una computadora cuántica rompe toda la criptografía?

Dos algoritmos cuánticos cambian el panorama criptográfico. Shor amenaza sistemas de clave pública clásicos. Grover, en cambio, acelera la búsqueda exhaustiva de claves. No son equivalentes.

## Escena 2: Shor y la factorización

La seguridad de RSA depende de problemas asociados a factorizar enteros grandes. Multiplicar cinco por siete es fácil. Recuperar los factores de un módulo enorme es difícil clásicamente. Shor hace la factorización en tiempo polinómico.

## Escena 3: Shor: periodicidad e interferencia

La clave conceptual de Shor es hallar períodos de funciones modulares. La transformada de Fourier cuántica permite que la interferencia revele información sobre ese período.

## Escena 4: ¿Y Diffie–Hellman y ECC?

En Diffie Hellman, obtener la potencia modular es fácil, pero recuperar el exponente secreto es difícil. En curvas elípticas ocurre algo similar con la multiplicación escalar. Shor también resuelve estos logaritmos discretos.

## Escena 5: Grover: búsqueda cuadrática

Grover acelera la búsqueda no estructurada de una clave. Si hay dos elevado a k posibilidades, necesita del orden de dos elevado a k sobre dos consultas cuánticas. Es una mejora cuadrática, no la solución polinómica de Shor.

## Escena 6: Algoritmo no equivale a máquina

Pero un algoritmo teórico no implica una ruptura inmediata. Atacar tamaños reales de clave requiere una computadora cuántica suficientemente grande y tolerante a fallos, capaz de ejecutar circuitos muy costosos.

## Escena 7: La respuesta: criptografía poscuántica

Por eso ya existen estándares poscuánticos. ML KEM establece claves; ML DSA y SLH DSA generan firmas. Se ejecutan en computadoras convencionales. El próximo ciclo explica cómo funcionan y por qué son diferentes.
