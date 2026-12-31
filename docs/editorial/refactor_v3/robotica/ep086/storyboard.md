# EP086 — Cinemática inversa de un brazo 2R

Previsualización silente Manim; no constituye pieza final de publicación. La narración propuesta conserva el punto didáctico del episodio aprobado, con nuevo orden expositivo. Modelo plano 2R ideal con L₁=0,20 m, L₂=0,15 m y destino P=(0,20;0,15) m. Se asume giro libre, sin obstáculos ni límites articulares. Los ángulos están en radianes internamente; resultados en grados.

| Escena | Diseño visual | Locución propuesta |
|---|---|---|
| 1 | Gancho: dos brazos de colores con mismo extremo; movimiento articular hacia las soluciones | ¿Cómo puede un robot llegar al mismo punto de dos formas? Este brazo mide veinte y quince centímetros. La cinemática inversa calcula los ángulos que debe adoptar para llegar al destino. |
| 2 | Regancho: corona alcanzable, punto radial que sale por ambos límites | Pero no todos los destinos tienen solución. Con giro libre ideal, el radio debe estar entre cinco y treinta y cinco centímetros. Fuera de esa corona, el punto no es alcanzable. |
| 3 | Triángulo, radio y fórmula progresiva | Aplicamos la ley de cosenos. Para nuestro punto, c dos vale cero. El segundo ángulo puede ser más noventa o menos noventa grados. |
| 4 | Arcos y diferencia angular, fórmula de atan2 | El primer ángulo es la dirección del destino menos la orientación del triángulo. Aten dos conserva los cuadrantes. Usamos la misma rama del segundo ángulo. |
| 5 | Ambas ramas recorren dinámicamente un arco coincidente y regresan al punto | En el interior del alcance, ambas ramas llegan al mismo punto: cero y noventa grados, o setenta y tres coma setenta y cuatro y menos noventa. En los límites, las dos ramas coinciden módulo una vuelta. |
| 6 | Código original verificable mediante fk del EP085, salida común | Finalmente, comprobamos las dos soluciones aplicando cinemática directa. Ambas devuelven los mismos veinte y quince centímetros. Distintas coordenadas articulares, mismo destino. |

Fuente bibliográfica principal: Kevin M. Lynch y Frank C. Park, *Modern Robotics: Mechanics, Planning, and Control*, Cambridge University Press, 2017, capítulo 6. [Material oficial de los autores](https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/).

Fidelidad: se preservan las seis piezas conceptuales de EP086, datos, operación matemática, las dos ramas, supuestos de validez y código de las placas de revisión originales. El desplazamiento radial de la escena 2 es una demostración del caso general; no reemplaza el destino del ejemplo. La trayectoria de la escena 5 es ilustrativa y cinemáticamente consistente. No se afirma que el caso plano sea 3D.

## Límites temporales del montaje Manim (50,75 s)
- 00:00.00–00:08.04: gancho y destino.
- 00:08.04–00:16.62: alcance de la corona.
- 00:16.62–00:24.12: ley de cosenos / q₂.
- 00:24.12–00:32.08: atan2 / q₁.
- 00:32.08–00:39.58: dos ramas dinámicas.
- 00:39.58–00:50.75: código y verificación.
