# MD10 · Cifradores clásicos — refactor Manim
Preliminares visuales silenciosas, 540×960/24fps/9:16; seis placas CS046 estáticas 1080×1350. No son montajes narrados/musicalizados finales ni se ha publicado contenido.

## Fuente exacta
- `Intellecta_MD10_v1.1_checkpoint.zip`, SHA256 b652d30c1cd965ba9025fc8aaaebd1d6662d86712b7e099a4bc24f13d8c3cac6. Dossier conserva los ejemplos HOLA con César k=3/HOLA↔KRÑD, Vigenère SOLS/HOLA↔ZDVS y Polybius HOLA↔23 34 31 11.
- `Clase 8 - Introducción a la criptografía y cifradores clásicos(1).pdf`, 51 páginas, SHA256 26a3933f23a2ef2f2319f9d8815b9e337280e0947378e3aed7104e1cb7e1b063. Material privado; no se identifica institución en la publicación.

| Pieza | Páginas | Fidelidad a ejemplos |
|---|---|---|
| EP127 | 37–41 | Alfabeto español de 27 símbolos (A=0, N=13, Ñ=14, O=15, Z=26); CALCO k=16 → RPARE → CALCO, exactamente. Se anima cada desplazamiento angular en la rueda modular; ejemplo aprobado HOLA k=3 → KRÑD → HOLA y vuelta Z→C. |
| EP127 | 9–14 | Dominios/codominios, transformación inversa y principio de diseño de Kerckhoffs. Cifrado clásico reversible, pero no seguro; 27 transformaciones incluido k=0. |
| EP128 | 43–46 | CALCO con palabra DOS repetida DOSDO → FODFD → CALCO, valores de clase exactos. Dossier HOLA con SOL repetida SOLS → ZDVS → HOLA. Repetición de clave y análisis por periodicidad, distinción de OTP. |
| EP129 | 48–49 | Tabla exacta 5×5, A–Z sin Ñ e I/J fusionados. Mensaje original SE ACERCA EL ENEMIGO → 4315 111315421311 1531 15331532242234; las 17 coordenadas se generan una a una mediante marcador de fila y columna. Dossier HOLA → 23 34 31 11 → HOLA, ambigüedad 24 = I/J. |
| CS046 | 4,9–14,20–24,37–49 | Seis placas: panorama, César, Vigenère, tabla Polybius, ejemplo exacto Polybius y contraste de objetivos/límites. |

## Correcciones conceptuales y delimitación
- Cada elemento del alfabeto español se indexa de 0 a 26 y la suma/resta se reduce módulo 27. Se mantiene Ñ; los ejemplos sin signos/acentos son en mayúsculas por legibilidad, corresponden a texto minúsculo original. No aplicar directamente funciones clásicas de SageMath con alfabeto inglés de 26 símbolos, tal como advierte p40: con k16 CALCO daría SQBSE en A–Z, no RPARE. 
- César: cᵢ=(mᵢ+k) mod27, mᵢ=(cᵢ−k) mod27; solamente 27 clases de clave, una identidad (26 no triviales). Período 1; conserva patrones de frecuencia de forma permutada; cualquier persona puede ensayar las pocas claves. César histórico k=3 se identifica como caso particular. No es una defensa para información moderna.
- Vigenère: cᵢ=(mᵢ+kᵢ) mod27, mᵢ=(cᵢ−kᵢ) mod27; kᵢ=clave[i mod t] para índice inicial 0 y palabra no vacía. La misma clave se repite, no se genera un flujo no repetido. Distancias de t comparten desplazamiento y permiten análisis de frecuencia por subcifras. La clave SOL/DOS tiene período fundamental 3; si una clave fuese internamente periódica, el período fundamental podría ser menor que su longitud. Se distingue OTP con clave uniforme, independiente del mensaje, tan larga como el mensaje, secreta y de un solo uso (la longitud por sí sola no lo hace OTP).
- Polybius: se codifica por (fila,columna), cada coordenada ∈{1,…,5}; tabla estándar de la clase es pública. I y J comparten posición 24, por tanto no es una biyección en el alfabeto original de 26 letras, sino entre las 25 clases de símbolos y pares válidos. La decodificación del mensaje exacto de clase es SE ACERCA EL ENEMI/JGO sin contexto, no una reconstrucción unívoca de I/J. Una tabla secreta permutada sigue siendo sustitución clásica; codificación pública no aporta confidencialidad. Se evita afirmación histórica absoluta p48 “primer cifrador”, que no se requiere para la teoría.
- Se dice que César y Vigenère tienen una inversa por clave fija en este alfabeto; no se generaliza “biyección M↔C” a todo cifrado moderno con aleatorización/nonce, ni al Polybius I/J.
- Kerckhoffs: el algoritmo y diseño pueden ser conocidos, manteniendo secreta la clave. La seguridad no depende de ocultar el algoritmo. El mero hecho de ser reversible no implica seguridad, confidencialidad no equivale a integridad o autenticidad. Un hash sin autenticación de su valor de referencia no autentica origen. Simétrico: secreto compartido; asimétrico: par público/privado con roles distintos. No se repite p24 donde DSA aparece como “cifrador asimétrico”: DSA es una firma digital, no algoritmo de cifrado. En el resumen no se confunde roles de DH, firmas, hashes o cifrado.

## Bibliografía y fuentes técnicas confiables consultadas
1. A. Menezes, P. van Oorschot, S. Vanstone, *Handbook of Applied Cryptography*, CRC Press, 1997, cap.1 (definiciones criptográficas), cap.7 §7.3 (sustitución y Vigenère). [Sitio oficial Universidad de Waterloo](https://cacr.uwaterloo.ca/hac/).
2. University of Cambridge, *Cryptography* (notas académicas), [slides sobre Vigenère y frecuencia periódica](https://www.cst.cam.ac.uk/teaching/2122/Crypto/crypto-slides-4up.pdf#page=5). Distingue subcifras monoalfabéticas correspondientes a posiciones múltiplos del período.
3. Stanford University, CS106J, [Cryptography, página 3](https://web.stanford.edu/class/cs106j/assignments/Assignment-05/Cryptography.pdf#page=3). Especifica cuadrado Polybius de 5×5, numeración fila/columna y posición 24 I/J.
4. Carnegie Mellon University, *Lecture Notes on Introduction to Cryptography*, [Caesar y Vigenère](https://www.cs.cmu.edu/~goyal/15356/lecture_notes.pdf#page=9). Cifradores clásicos, extensiones por clave periódica, nociones de seguridad.
5. A. Kerckhoffs, “La cryptographie militaire”, *Journal des sciences militaires*, 1883: principio de que ocultar el sistema no debe ser requisito de seguridad. Se aplica a la concepción técnica, no a las condiciones históricas específicas de transmisión o memorización.

## Storyboard y guía de locución
- EP127: “¿Cómo se transforma CALCO en RPARE?” Rueda de 27 letras completa e índices desde cuadro inicial. Girar el cursor 16 posiciones para cada letra; destacar operación, equivalencia, símbolo de salida. Regancho: invertir sentido, recuperar CALCO, caso HOLA k=3/descifrado. Mostrar Z+3 para explicar el desborde cíclico. Comparar unas pocas de las 27 claves y cerrar Kerckhoffs/reversibilidad.
- EP128: “¿Y si cada posición cambia de desplazamiento?” Texto CALCO y clave DOSDO completa desde cuadro cero; los dos índices entran en el sumador modular y la letra resultante ocupa su casillero. Regancho: la misma clave permite restar y recuperar CALCO. HOLA/SOLS y su inversa. Resaltar posiciones 1,4,7 etc. para que se vea la regularidad. Cierre: diferencia de la clave periódica respecto del OTP.
- EP129: “¿Cómo enviar letras usando solo números?” Tabla completa desde inicio, dos marcadores confluyen sobre celda; ficha de coordenada transita por corredor lateral antes de ocupar lugar de salida, sin superponer coordenadas ya escritas. Se construye frase de clase y luego HOLA, se invierte, se señala I/J, y se cierra con límites de la codificación pública.

## QA y pruebas reproducibles
`new_source/checks.py` produce QA_checks.json: 22 pruebas agrupadas PASS, entre ellas 729 sustituciones César y sus inversas; 729 adiciones modulares Vigenère con inversas; 729 ejercicios de clave periódica de dos letras y mensaje de tres letras, 25 celdas Polybius, todas las salidas de ejemplos y casos de Ñ/I/J. 
`new_source/check_media.py` valida duración, 24fps, 540×960, ausencia de audio, decodificación completa y SHA256; genera contactos.
Las letras y símbolos matemáticos siguen DejaVu Sans normal/negrita; cobertura cmap revisada. Se verifica cuadro inicial completo, legibilidad de las matrices y ausencia de relleno accidental en las trayectorias angulares; las fichas son intencionalmente rellenas con fondo oscuro, no las aristas/trazos. Las transiciones de texto usan fundidos y no transformaciones de glifos. Se realizan preliminares sin audio; no se generan pistas musicales nuevas.

### Control temporal final
Antes de iniciar el movimiento del siguiente carácter, se actualiza el cálculo de Vigenère o la nota de coordenada Polybius; así no coexisten la selección nueva y el cálculo anterior. Se preserva el contraste del marcador mediante un fondo oscuro opaco y dos contornos separados en las fichas de Vigenère. Los resultados viajan por un corredor lateral para mantener libres los rótulos y la salida ya escrita. 
