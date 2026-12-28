# EP071 v1.1 — examen posterior a aprobación visual 28/12/2026
**PASS teórico y numérico.** Fotogramas (seis PNG v1.0 intactos en el conjunto aprobado v1.1) y contenido preservados. Guion oral ajustado para claridad, mismos conceptos y cálculos.

| Escena | Cotejo independiente | Resultado |
|---|---|---|
| 1 | Vaswani et al., [Attention Is All You Need](https://arxiv.org/pdf/1706.03762#page=4) §3.2, pp.3–4, asignación de compatibilidad búsqueda-clave y suma ponderada de valores; Jurafsky/Martin [SLP cap.7](https://web.stanford.edu/~jurafsky/slp3/7.pdf), §7.1. | PASS: autoatención, información contextual. |
| 2 | Vaswani §3.2.2, proyecciones aprendidas y dimensiones d_k, d_v. | PASS: Q=XW_Q, K=XW_K, V=XW_V; ejemplo dos tokens, no suponer d_v=d_k en general. |
| 3 | Vaswani §3.2.1, ecuación (1), productos internos escalados por raíz de d_k. | PASS: [1,0] vs [1,0],[0,1] -> [1/raíz2,0] = [0,707...,0]. |
| 4 | Vaswani eq.(1), normalizar por fila y multiplicar por V. | PASS: 0,6697615 y 0,3302385; [1,3395231;1,3209538] -> [1,340;1,321]. |
| 5 | Vaswani §3.1 decoder y §3.2.3, máscara sobre puntuaciones futuras; Jurafsky/Martin cap.7. | PASS: M_ij=0 si j≤i, −∞ si j>i, pesos futuros cero. Ejemplo de última consulta sin futuro. |
| 6 | Vaswani §3.2.1–3.2.2, concatenación/proyección multicabeza y §3.3, FFN. | PASS: ejecución exacta NumPy y pruebas independientes; ninguna ejecución modelo real. |

Fuentes primarias abiertas y comparadas. No se reproducen sus figuras. Pruebas en qa_post.py; no afirmación de QA audiovisual todavía.
