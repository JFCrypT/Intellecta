# EP042 · Cómo AES cifra mensajes completos
| Escena | Narración |
|---|---|
| 1 | AES cifra bloques de ciento veintiocho bits. ¿Qué sucede cuando un mensaje contiene varios bloques? El modo de operación determina cómo se relacionan. |
| 2 | En ECB cada bloque se cifra por separado. Dos bloques iguales, con la misma clave, producen el mismo criptograma. Así se revelan patrones. |
| 3 | CBC combina cada bloque mediante XOR con el criptograma anterior, antes de cifrar. El primero usa un vector de inicialización imprevisible. |
| 4 | CFB cambia el orden. Cifra el vector de inicialización, hace XOR con el mensaje, y realimenta el criptograma. Vemos la versión de bloque completo. |
| 5 | OFB realimenta la salida de AES, no el criptograma. Genera una secuencia independiente del mensaje, con un vector de inicialización único. |
| 6 | CTR cifra contadores distintos y combina sus salidas mediante XOR. Puede procesar bloques en paralelo. Nunca debe repetirse un contador bajo la misma clave. |
| 7 | Pero ocultar los datos no basta. GCM combina cifrado por contador con autenticación. El receptor comprueba una etiqueta antes de aceptar los datos. |
| 8 | Estos valores de inicialización no son ruido agregado al mensaje. Respetá sus requisitos. En aplicaciones nuevas, preferí cifrado autenticado y bibliotecas verificadas. |
