# EP090 v1.1 — cotejo posterior a aprobación visual 28/12/2026

**PASS teórico y numérico condicionado a la ejecución documentada en QA_POST_V1_1.json; no equivale a QA final audiovisual.** Se preservan 5 fotogramas aprobados y se reproduce exactamente el final de cada escena. Guion oral mantiene conceptos y límites; no se añadieron afirmaciones externas nuevas.

| Escena | Cotejo | Evidencia / límite |
|---|---|---|
| 1 | Lewis fig.1; Yao et al. ReAct §2. | Arquitectura conceptual; regla no ejecuta LLM. |
| 2 | Gao et al. ALCE evalúa respaldo de citas. | D1 solo acredita umbral de alarma térmica 35 °C; no límite físico. |
| 3 | ALCE; validez de respaldo y citas; no umbral universal. | Presión no documentada; abstención válida. |
| 4 | Regla propia, tres hechos ficticios; no recuperación/generación. | Prueba literal de código y campos esperados. |
| 5 | Prueba de lógica sobre 3 consultas explícitas. | No benchmark; corpus/consultas independientes al evaluar un modelo. |

## Fuentes primarias/autor y documentación oficial reconsultadas
- Lewis et al. (NeurIPS 2020), [RAG](https://arxiv.org/pdf/2005.11401#page=2), §2, Fig.1.
- Karpukhin et al. (EMNLP 2020), [DPR](https://arxiv.org/pdf/2004.04906), §3.
- Manning/Raghavan/Schütze (2008), [Introduction to Information Retrieval, cosine](https://nlp.stanford.edu/IR-book/essir2011/pdf/vspace.pdf#page=82), [ranked retrieval](https://nlp.stanford.edu/IR-book/html/htmledition/inexact-top-k-document-retrieval-1.html), [precision/recall](https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html), [precision@k](https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html).
- Gao et al. (EMNLP 2023), [ALCE](https://arxiv.org/abs/2305.14627), evaluación de respaldo de citas.
- Yao et al. (ICLR 2023), [ReAct](https://arxiv.org/abs/2210.03629), §2.
