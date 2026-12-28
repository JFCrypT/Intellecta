# EP088 v1.1 — cotejo posterior a aprobación visual 28/12/2026

**PASS teórico y numérico condicionado a la ejecución documentada en QA_POST_V1_1.json; no equivale a QA final audiovisual.** Se preservan 5 fotogramas aprobados y se reproduce exactamente el final de cada escena. Guion oral mantiene conceptos y límites; no se añadieron afirmaciones externas nuevas.

| Escena | Cotejo | Evidencia / límite |
|---|---|---|
| 1 | Lewis §2, Fig.1: recuperación condiciona generación; memoria paramétrica y externa. | No garantiza verdad; agregar documentos al índice sin reentrenar como diseño. |
| 2 | DPR §3 usa pasajes; ventana superpuesta es una elección propia. | 100−20=80, L/O enteros 0≤O<L; corpus ficticio, umbral de alarma. |
| 3 | DPR §3 ec.1, encoder de preguntas y pasajes. | Vectores manuales, no resultados de encoder. Espacio compatible. |
| 4 | Lewis §2.1, índice y búsqueda. | E de tres filas, ID metadatos; aproximación no garantiza top-k exacto. |
| 5 | DPR §3, dos encoders comparables. | Código ejecutado literal; misma dimensión no basta. |

## Fuentes primarias/autor y documentación oficial reconsultadas
- Lewis et al. (NeurIPS 2020), [RAG](https://arxiv.org/pdf/2005.11401#page=2), §2, Fig.1.
- Karpukhin et al. (EMNLP 2020), [DPR](https://arxiv.org/pdf/2004.04906), §3.
- Manning/Raghavan/Schütze (2008), [Introduction to Information Retrieval, cosine](https://nlp.stanford.edu/IR-book/essir2011/pdf/vspace.pdf#page=82), [ranked retrieval](https://nlp.stanford.edu/IR-book/html/htmledition/inexact-top-k-document-retrieval-1.html), [precision/recall](https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html), [precision@k](https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html).
- Gao et al. (EMNLP 2023), [ALCE](https://arxiv.org/abs/2305.14627), evaluación de respaldo de citas.
- Yao et al. (ICLR 2023), [ReAct](https://arxiv.org/abs/2210.03629), §2.
