# EP089 v1.1 — cotejo posterior a aprobación visual 28/12/2026

**PASS teórico y numérico condicionado a la ejecución documentada en QA_POST_V1_1.json; no equivale a QA final audiovisual.** Se preservan 5 fotogramas aprobados y se reproduce exactamente el final de cada escena. Guion oral mantiene conceptos y límites; no se añadieron afirmaciones externas nuevas.

| Escena | Cotejo | Evidencia / límite |
|---|---|---|
| 1 | DPR §3, representación densa; IIR cap.6.3. | Mismo espacio vectorial; consulta/fragmentos manuales. |
| 2 | IIR §6.3.2, similitud normalizada. | Coseno del ángulo, no ángulo/probabilidad; 3/√10=0,948683. |
| 3 | IIR cap.7, recuperación top K exacta/inexacta. | Ranking 0,948683;0,316228;0. No garantiza relevancia. |
| 4 | IIR cap.6–7, normalización y orden. | Código exacto NumPy y 500 vectores independientes. |
| 5 | IIR §8.3–8.4, relevancia y precision@k. | Recall=1; precision@2=0,5 según corpus ilustrativo. |

## Fuentes primarias/autor y documentación oficial reconsultadas
- Lewis et al. (NeurIPS 2020), [RAG](https://arxiv.org/pdf/2005.11401#page=2), §2, Fig.1.
- Karpukhin et al. (EMNLP 2020), [DPR](https://arxiv.org/pdf/2004.04906), §3.
- Manning/Raghavan/Schütze (2008), [Introduction to Information Retrieval, cosine](https://nlp.stanford.edu/IR-book/essir2011/pdf/vspace.pdf#page=82), [ranked retrieval](https://nlp.stanford.edu/IR-book/html/htmledition/inexact-top-k-document-retrieval-1.html), [precision/recall](https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html), [precision@k](https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html).
- Gao et al. (EMNLP 2023), [ALCE](https://arxiv.org/abs/2305.14627), evaluación de respaldo de citas.
- Yao et al. (ICLR 2023), [ReAct](https://arxiv.org/abs/2210.03629), §2.
