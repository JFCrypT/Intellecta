# MD06 — Árbol recubridor mínimo · Prim · Kruskal
**Prototipos silenciosos-Manim** (540×960, 24 FPS) y cuatro láminas CS042 estáticas. Se conserva exactamente el grafo del dossier MD06 v1.1, cinco vértices A–E y ocho aristas con pesos: AB4, AC3, BC2, BD5, CD6, CE7, DE1, BE8. Las líneas cruzadas CD/BE no implican vértice adicional. Las fichas se mantienen en cuatro placas de referencia, con tablas y grafos.

## EP115 — Árbol recubridor de peso mínimo
- Gancho “¿Cómo conectar todo gastando menos?”. Dos recubridores dibujados sobre el mismo grafo: AB, BC, BD, DE → 12; AB, AC, CE, DE →15. El contador solo suma una vez aceptada cada arista.
- Regancho: red óptima de cuatro aristas, DE1 + BC2 + AC3 + BD5 = 11. Árbol recubridor: contiene n vértices, n−1 aristas, sin ciclos y conexo. Minimizar la suma de pesos globales.
- No es un árbol de rutas mínimas: se anima A–C–B dentro del MST (3+2=5) frente a AB directo (4) en G. El mismo ejemplo original de Dijkstra vs. MST.
- Otro grafo desconectado ABC | DE, forest mínimo por componentes; no existe un árbol recubridor global.
- No confundir red mínima con ruta mínima. El contador y colores permiten seguir el razonamiento sin sustituirlo por fórmula.

## EP116 — Prim
- Gancho “¿Por qué Prim no elige siempre el menor costo?”. Desde A, la arista global mínima DE:1 no cruza el corte; AC:3 sí y es la menor candidata sobre ese corte.
- Inicio clásico S={A}. Marcar exactamente aristas del corte S,V∖S en cian; elegir la de peso mínimo, mover marcador hacia extremo externo, colorear arista y nodo añadido, actualizar conjunto y costo. No se suma el costo de rutas desde origen.
- Recorrido comprobado: AC3, BC2, BD5, DE1; costos acumulados 3,5,10,11. Cada arista incorpora un nodo; no crea ciclo.
- Variante de inicio de Clase 3 (p.67): comenzar con DE:1, luego BD:5, BC:2, AC:3; resultado idéntico en este grafo. Ambas inicializaciones respetan el criterio de corte. Con empates, diferentes MST pueden compartir el mínimo.
- Cierre: propiedad de corte, arista mínima segura de un corte compatible con las elegidas; costo total 11.

## EP117 — Kruskal
- Gancho “¿Por qué rechazamos una conexión barata?”. Adelanto visual del ciclo A–B–C–A: AB:4 no se acepta. El título “adelanto” identifica el estado parcial para no aparentar que el algoritmo inicia con aristas.
- Reiniciar desde cinco componentes aisladas. Mostrar fila en orden no decreciente DE1, BC2, AC3, AB4, BD5, CD6, CE7, BE8.
- Aceptar si find(u)≠find(v), unir componentes (union-find); mostrar las particiones reales después de cada paso y el costo acumulado.
- Aceptar DE1, BC2, AC3. Rechazar AB4 por conectividad previa A–C–B y aparición del ciclo. Aceptar BD5. Detener al alcanzar n−1=4 aristas.
- Una componente final: costo 11, mismo MST que Prim en este caso. Prim crece una componente; Kruskal une varias por orden global. Empates admitidos.

## CS042
1. Definición de recubridor/MST; visual del grafo y árbol óptimo; contraste A–B y bosque.
2. Prim, corte y regla; mismo ejemplo con estados y costos; variante de inicialización de Clase 3.
3. Kruskal, orden, componentes, ciclo, regla union-find e idéntica secuencia.
4. Comparación gráfica, propiedad de corte y condiciones de pesos: positivos, ceros o negativos, empates permitidos.

## Producción posterior
Guardar la pregunta conductora y el regancho narrados. Mantener la rigurosidad, sin añadir música al prototipo. Las piezas esperarán aprobación de las nuevas animaciones y fichas antes de publicación, y luego pasan QA de voz/subtítulos/audio/licencia synthwave y exportación final.
