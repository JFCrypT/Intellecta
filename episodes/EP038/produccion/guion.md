# EP038 · AES: arquitectura y operaciones internas
Versión visual v1.2, aprobada v1.1 por José con corrección final del alcance: no nombrar modos concretos; video independiente de modos de cifrado. Ejemplo NIST AES-128, primer bloque de AES_Core128.pdf (ECB exclusivamente como vector de prueba; no recomendación de modo). Hexadecimal en todos los bytes. Objetivo: 95–115 s, máximo 120 s.

| Escena | Narración |
|---|---|
| 1 | AES es el estándar de cifrado simétrico por bloques: utiliza la misma clave secreta para cifrar y descifrar. Veamos cómo transforma un bloque completo. |
| 2 | Este es el esquema general para AES de ciento veintiocho bits de clave: una combinación inicial, nueve rondas completas y una décima sin MixColumns. La clave se expande en once subclaves. |
| 3 | El bloque de entrada tiene dieciséis bytes, ordenados por columnas en una matriz de estado. Primero se combina con la subclave inicial mediante XOR. |
| 4 | Comienza la primera ronda. SubBytes introduce no linealidad: sustituye cada byte con una tabla invertible. Cuarenta hexadecimal pasa a cero nueve. |
| 5 | ¿Por qué no alcanza con sustituir? ShiftRows redistribuye los bytes entre columnas, rotando circularmente las filas cero, uno, dos y tres posiciones. |
| 6 | MixColumns multiplica cada columna por una matriz fija. Cada byte de salida depende de los cuatro de entrada. Los productos se calculan en un campo finito y se suman con XOR. |
| 7 | En paralelo, la expansión deriva subclaves por rotación de palabras, sustitución, constantes de ronda y XOR. No son claves independientes. |
| 8 | AddRoundKey incorpora la subclave correspondiente. Así termina la primera ronda: el primer byte es efe dos, y el estado completo alimenta la segunda. |
| 9 | Las operaciones se repiten para difundir los cambios. Las claves de ciento veintiocho, ciento noventa y dos y doscientos cincuenta y seis bits requieren diez, doce y catorce rondas. En la última se omite MixColumns. |
| 10 | Obtenemos el bloque cifrado de NIST. Para descifrar, se aplican las transformaciones inversas en orden inverso. Para cifrar mensajes completos se utiliza un modo de operación. Eso lo veremos en otro video. |

La identificación S₀–S₃ es didáctica de estados intermedios de la primera ronda. La expansión es determinista y se efectúa a partir de K, antes o en paralelo de la ejecución conceptual; no depende del bloque. La implementación educativa no se debe utilizar en producción. Hook: qué es AES y transformación de un bloque; rehook: por qué sustituir por sí solo no alcanza.
