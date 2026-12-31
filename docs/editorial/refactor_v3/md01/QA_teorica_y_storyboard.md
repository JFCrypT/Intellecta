# MD01 · Fundamentos de teoría de grafos — refactor Manim
**Estado:** preliminares visuales silenciosas (no locución/música final). No publicación. Aprobación visual/teórica del usuario y QA audiovisual definitivo siguen como puertas del montaje final.

## Fidelidad a los ejemplos de clase
Fuente de trabajo: `Clase 1 - Fundamentos de teoría de grafos.pdf`, números de página física indicados. Se redibujaron las topologías y los rótulos, no se reprodujeron las diapositivas. La posición de vértices se adaptó a 9:16. Las rutas tomadas de la clase se calcularon de nuevo.

| Pieza | Página | Ejemplo original empleado |
|---|---|---|
| EP100 | 20 | Grafo simple con 10 vértices y 13 aristas; v1 de grado 5 y v10 aislado. |
| EP100 | 23 | Multigrafo original 7 vértices y 12 aristas: 3 aristas u1–u3, 2 u2–u6, lazo en u4, gr(u4)=5. |
| EP100 | 25 | Digrafo de 6 vértices y 9 arcos, incluido lazo en v3 y arcos v2→v5/v5→v2. |
| EP100 | 47,48,53 | Grafo 2-regular de dos componentes, K5 y K4,3 con rótulos de clase. Reemplazan el cuadrado con diagonal, cubo y K3,2 de una adaptación anterior; mismos conceptos, mayor fidelidad. |
| EP101 | 30–32 | Grafo de 8 vértices; cinco rutas C1–C5 originales y d(v1,v3)=3. |
| EP101 | 36–40 | Grafos a y b de clase: 2 y 4 impares; ruta Euler exacta v5–v1–v2–v3–v4–v1–v3. Caso 0 impares ilustrado por subgrafo C5 de p.31, explícitamente identificado. |
| EP102 | 42–43 | Grafo dodecaédrico numerado de SageMath, 20 vértices, 30 aristas, ciclo y camino exactos de salida de p.43. |
| EP102 | 37,39,44–45 | Sobre los grafos originales de Euler se muestra diferencia aristas/vértices. Contraejemplo de articulación es una ilustración adicional de la condición necesaria, NO identificado como ejemplo de clase. K5 (p.48) ilustra Dirac. |
| CS037 | 20–53 | Seis placas estáticas silenciosas: grados, tipos, familias, caminos, Euler, Hamilton. |

## Verificación teórica y precisión terminológica
- Se mantuvo “camino” según la definición amplia de clase (paseo/walk; permite repeticiones), “recorrido” como trail sin repetir aristas, “camino simple” como path, “circuito” como recorrido cerrado y “ciclo” como camino simple cerrado. En un ciclo se repite solo el vértice inicial al cerrar. Longitud = cantidad de aristas; distancia no ponderada = mínimo.
- Para grafos simples se usa G=(V,E); si hay aristas paralelas, cada arista es una entidad diferenciada y se especifica incidencia (la clase usa G=(V,E,φ)). La suma de grados cuenta lazos dos veces; en digrafos el lazo aporta uno a entrada y uno a salida.
- Euler: 0 impares/circuito, 2 impares/camino abierto, 4 impares/imposible; además todas las aristas deben pertenecer a una componente conexa (equivalente a conectividad sin aislados para los ejemplos de clase). Para digrafos, circuito euleriano con vértices incidentes a aristas débilmente conexos y grados balanceados. La formulación del CS supone que no hay aislados fuera de dicha componente.
- Hamilton: un ciclo implica conexidad y grado mínimo ≥2; esas condiciones no bastan. El teorema de Dirac requiere grafo simple, n≥3 y δ≥n/2. Es suficiente y no necesario; el dodecaedro original con δ=3<10 exhibe un ciclo explícito. Se evita la frase absoluta de p.44 “no existen condiciones necesarias y suficientes”: no se conoce un criterio general sencillo análogo a Euler; la decisión hamiltoniana es NP-completa. No se afirma que no exista ningún criterio/general algoritmo.
- 3D no se incorporó artificialmente: la visualización plana conserva las etiquetas y aristas tal como la clase; no se precisa modelar un poliedro físico para resolver la cuestión hamiltoniana.

## Bibliografía
1. E. Lehman, F. T. Leighton y A. R. Meyer, *Mathematics for Computer Science*, MIT OCW 6.042J, ed. 2015. [Texto oficial](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf). Cap. 9, problema 9.9 (Euler digrafo débilmente conexo y balanceado), cap.11, lema 11.2.1 y problema 11.44 (grados, Euler, distinción Hamilton). 
2. R. Diestel, *Graph Theory*, 5.ª ed., GTM 173, Springer, 2017, capítulos 1 y 10. [DOI y ficha editorial oficial](https://doi.org/10.1007/978-3-662-53622-3).
3. G. A. Dirac, “Some Theorems on Abstract Graphs”, *Proceedings of the London Mathematical Society*, s3-2 (1952), pp. 69–81. [Publicación original](https://doi.org/10.1112/plms/s3-2.1.69). Teorema de Dirac también en Diestel, cap.10.1, y [edición académica consultable](https://www.prip.tuwien.ac.at/staffpages/yll/docs/graph_theory_book_diestel.pdf).
4. Las páginas de clase constituyen referencia privada de fidelidad editorial, no crédito institucional en la pieza pública.

## Storyboard y propuesta de narración (no grabada)
EP100 — **¿Qué cuenta realmente un grado?** Arranque con vértices que se conectan; al poco de comenzar aparece el grado de v1. Regancho: “¿y si la misma pareja se conecta varias veces?” Explicar los dos aportes del lazo, entrada/salida de un digrafo, grado regular incluso en un grafo desconectado, luego completos y bipartitos. Cierre: contar incidencias, no solo vecinos. Narración definitiva deberá expandir esta guía y sincronizar con render definitivo.
EP101 — **¿Podés recorrer un dibujo sin repetir aristas?** El marcador recorre físicamente las seis aristas del grafo original durante los primeros segundos. Regancho: comparar C1/C2/C3, destacar arista repetida en rojo, completar C4/C5 y camino mínimo. Contrastar 2/4/0 impares y conectividad. Cierre: “La paridad y la conectividad deciden si existe un trazo de Euler.”
EP102 — **¿Podés visitar todos los vértices exactamente una vez?** El marcador recorre el ciclo del dodecaedro y luego la ruta abierta de la clase. Regancho: repetir una arista no es el problema de Hamilton: el objetivo son los vértices. Contraste con Euler en el mismo grafo, ejemplo con cuatro impares pero Hamilton, articulación y garantía de Dirac. Cierre: el dodecaedro cumple Hamilton aun sin satisfacer Dirac.
CS037 — seis placas de consulta rápida con ejemplos originales, notación, condiciones y advertencias.

## Pruebas independientes
Ejecutar `python new_source/checks.py`. Archivo `QA_checks.json`; verifica grados, tamaños, multiplicidades, BFS, cada adyacencia de las rutas, ausencia/presencia de repetición, conectividad, ciclo Hamilton, contraejemplo de articulación y diferencia entre condición suficiente/no necesaria (29 pruebas).
Los videos preliminares no llevan voz ni música. En edición definitiva usar pistas autorizadas de base synthwave y QA independiente; no crear música. El contenido es visual de revisión, no ritmo de locución final.

## Control visual reproducible
Se comprobó el cmap de DejaVu Sans con FontTools para todos los caracteres no ASCII usados en ambos scripts (acentos, Σ, δ, →, ⇒, −, ≥): ningún glifo faltante. Se sustituyeron transiciones de transformación entre textos diferentes por fundidos de salida/entrada no simultáneos, sin glifos deformados. Los grafos usan coordenadas explícitas y un marcador que sigue la trayectoria realmente dibujada; la segunda pasada por una arista se colorea en rojo. Se inspeccionaron contactos con cuadro inicial y muestras intermedias y se corrigieron lazo de u4, arista u5–u7 y curva v1–v5/v6–v4 para que no simularan incidencias con vértices intermedios.
`new_source/check_media.py` valida resolución, fps, ausencia de audio, decodificación integral con FFmpeg y SHA256 de cada entrega; genera los contactos visuales. Estos controles no sustituyen la aprobación humana ni la auditoría del montaje narrado final.

### Corrección editorial de cuadros iniciales
En la revisión final se confirmó el requisito de mostrar el grafo material completo desde el fotograma 0. El dibujo incluye todas las aristas atenuadas, vértices y rótulos iniciales; luego se iluminan las aristas y progresa el marcador. Verificación programática sobre el primer fotograma decodificado, tomando tres muestras de cada segmento: EP100 13/13, EP101 6/6 y EP102 30/30 aristas visibles, además de inspección de los tres primeros cuadros en PNG. Este control se reproduce mediante `new_source/check_first_frame.py`, y los detalles están en `QA_first_frame.json`. Las seis placas CS037 permanecieron intactas.

### Corrección de trazos curvos (post revisión de cubierta)
La opacidad general de Manim puede introducir relleno en trayectorias no cerradas. Se cambió a opacidad del trazo exclusivamente y se fijó relleno cero en todas las trayectorias; las puntas de flecha de los arcos dirigidos conservan su relleno. Se verificaron 81 trayectorias en cinco estados (construcción, atenuación, iluminación, destacado, desactivación) sin aparición de relleno mediante `new_source/check_edge_style.py` y `QA_edge_style.json`. Se regeneraron EP100 y EP101. Se inspeccionaron específicamente EP100 a 9,4 s y EP101 a 8, 13 y 18 s, guardados en `qa_samples/`: los lazos y aristas curvas son trazos sin superficies llenas. Se comprobó nuevamente cada MP4 completo y se mantuvo EP102 y CS037 sin cambios.
