# MD02 · Representaciones y redes · v3.0

Preliminares visuales completas sin narración ni música, no destinadas a publicación todavía. Manim 540×960 / 24 fps; CS estáticos 1080×1350. Portadas = fotograma inicial. El diseño 2D es deliberado: la representación de grafos y sus matrices requiere que el espectador siga con precisión las conexiones y los índices; una perspectiva 3D introduciría cruces ambiguos.

## EP103 Adyacencia y potencias
- Gancho inmediato: ¿una matriz cuenta paseos? Dibujar el grafo completo de la clase y destacar (A²)₁₁=2. Dos pulsos de luz recorren 1→2→1 y 1→3→1.
- Lista: iluminar sucesivamente los cinco nodos y las aristas que determinan sus listas exactas.
- Matriz: cada arista del grafo activa simultáneamente las entradas correspondientes. Lazo 5–5: un 1 diagonal. Orden explícito 1,2,3,4,5.
- Regancho: el mismo grafo orientado de la clase. Se ve que 1→3 existe y que 3→1 no; fila = origen y columna = destino; grados de salida/entrada en digrafo.
- Regancho matemático: volver a A no dirigida, elevarla al cuadrado, seguir paseos en movimiento y destacar el resultado por entrada. Distinguir paseo de camino simple. Incluye el lazo.
- Resolución: R=I+A+A²+A³+A⁴, todos los pares alcanzables; I incluye longitud cero. Un pulso recorre 1→3→4→5, verificando alcanzabilidad.

## EP104 Representación por incidencia
- Gancho: ¿qué conecta cada arista? Grafo completo etiquetado con e1–e6, matriz 5×6. Desde el primer plano se ve la correspondencia entre e1 y los vértices 1 y 3.
- Cada arista incidente y su registro en la lista se iluminan mientras se recorren los cinco nodos.
- Incidencia no orientada: matriz binaria, conectividad física exacta de columnas; lazo e6 contiene un 1 pero cuenta dos para el grado.
- Regancho: −1 al salir, +1 al llegar. Las flechas recorren el arco y activan entradas; lazo orientado: −1+1=0. Se conserva como columna cero para documentar la existencia de e6.
- Suma de filas (0,−2,+1,0,+1) verificada. La convención usada exige entrada menos salida.
- Cierre: contraste n×n vs. n×m, paralelas, orden y lazo.

## EP105 Grafos sociales y centralidad
- Gancho: ¿quién conecta dos mundos? Se animan dos recorridos entre los grupos; ambos pasan por el único puente.
- Modelo de grafo social: actores, vínculos, reciprocidad.
- Centralidad de grado: conteos de cada nodo, normalización por n−1.
- Regancho: intermediación no equivale a cantidad de seguidores. Animar seis geodésicas distintas por C, mediante contador, sin repetir pares. C y D valen 6 sin normalizar.
- Cercanía: cinco recorridos desde C y etiquetas de distancias exactas (1,1,1,2,2). 5/7 para C,D; distinguir red conexa.
- Comunidades: aristas de cada grupo se colorean sucesivamente, se resalta el enlace, se obtiene Q=2[3/7−(7/14)²]=5/14. Concentración relativa al modelo nulo, no umbral universal.

## CS038
Cuatro placas completas: adyacencia/potencias, incidencia no dirigida, incidencia orientada y centralidades. Figuras grandes, índices visibles y fórmulas corregidas, cálculos completos. Sin sonido.
