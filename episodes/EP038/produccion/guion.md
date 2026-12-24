# EP038 · AES por dentro
Versión visual v1.0 · pendiente de aprobación explícita. Ejemplo NIST AES-128, primer bloque de AES_Core128.pdf (ECB exclusivamente como vector de prueba; no recomendación de modo). Objetivo: 85–100 s, hasta 120 s justificado por las operaciones internas. Hexadecimal en todos los bytes.

| Escena | Narración |
|---|---|
| 1 | ¿Qué les pasa a dieciséis bytes cuando los cifrás con AES? Veamos las operaciones internas con un ejemplo oficial. |
| 2 | El bloque ocupa ciento veintiocho bits. Se ordena por columnas en una matriz de cuatro por cuatro, y se combina con la clave mediante XOR. |
| 3 | SubBytes reemplaza cada byte usando una tabla no lineal. Por ejemplo, cuarenta hexadecimal se transforma en cero nueve. |
| 4 | ShiftRows desplaza circularmente cada fila a la izquierda, cero, uno, dos y tres lugares. |
| 5 | Pero acá está lo interesante: MixColumns multiplica cada columna por una matriz fija en un campo finito. Se combinan productos mediante XOR, reduciendo con un polinomio de grado ocho. |
| 6 | La clave original se expande con rotación de palabras, sustitución y constantes de ronda. Así se generan las subclaves. |
| 7 | AddRoundKey combina cada byte del estado con su correspondiente byte de la subclave, mediante XOR. |
| 8 | AES usa diez, doce o catorce rondas según la longitud de clave: ciento veintiocho, ciento noventa y dos o doscientos cincuenta y seis bits. La última omite MixColumns. |
| 9 | El bloque obtenido coincide con el resultado de NIST. Para proteger mensajes reales, usá un modo autenticado como GCM, con un nonce único por clave. |

La última ronda y todos los estados intermedios se prueban; no usar la implementación educativa en producción. Hook: 16 bytes. Rehook: aritmética de MixColumns.
