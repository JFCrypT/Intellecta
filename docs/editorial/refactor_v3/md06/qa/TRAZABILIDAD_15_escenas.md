# Trazabilidad MD06 v1.1 → v3
Comparación exhaustiva con source/cycles/md06.py, source/output/MD06/QA_TEORICA.json, 15 escenas y 4 placas originales:

| Escena original | Ejemplo / concepto | Representación v3 |
|---|---|---|
| EP115/1 | árbol válido de costo 12, 5 nodos, 4 aristas | Primer recorrido, AB4 BC2 BD5 DE1 |
| EP115/2 | recubridor válido costo 15 y suma global | Segundo recorrido, AB4 AC3 CE7 DE1 |
| EP115/3 | MST costo 11 y n−1 | Animación DE1 BC2 AC3 BD5 |
| EP115/4 | A→B en MST cuesta 5, en G 4; SPT≠MST | Rutas comparadas explícitamente sobre grafo |
| EP115/5 | grafo desconectado y bosque | ABC separado de DE, sin recubridor global |
| EP116/1 | Prim inicia en A, S={A} | Estado inicial; clase 3 también inicia por DE1 |
| EP116/2 | AC3 frente a AB4 | Corte cian, AC mínimo |
| EP116/3 | corte desde {A,C}; BC2 | lista de aristas reales y adición B |
| EP116/4 | BD5, DE1, costo 11 | acumulados 3,5,10,11; conjunto crece |
| EP116/5 | corte seguro, empates posibles | resumen n−1 y variante curso, costo 11 |
| EP117/1 | componentes aisladas, orden pesos | estado inicial y fila ordenada |
| EP117/2 | DE1, BC2, AC3; unión | particiones y aceptaciones exactas |
| EP117/3 | AB4 rechazado, ciclo | adelanto + paso real, A–C–B ya conectado |
| EP117/4 | BD5 termina, costo 11 | una componente, n−1 aristas |
| EP117/5 | dos estrategias, mismo objetivo | comparación final, empates |
| CS042 01–04 | definiciones, Prim, Kruskal, comparación; pesos negativos/empates | cuatro nuevas placas analíticas, todos los datos esenciales |

Fidelidad a todas las escenas y láminas aprobadas. Se añadió la variante de Prim de la cátedra como aclaración complementaria, no como reemplazo del ejemplo original.
