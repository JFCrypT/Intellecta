# EP070 v1.1 — examen posterior a aprobación visual (28/12/2026)
**PASS teórico y numérico, no equivale a QA audiovisual.** José aprobó la tanda v1.1 a las 00:40 AR. Inspección de los seis PNG y del storyboard autorizado; ninguna modificación visual.

| Escena | Cotejo fuente primaria / manual de referencia | Resultado |
|---|---|---|
| 01 | Jurafsky y Martin, *Speech and Language Processing* (19/08/2026), [cap.7 p.1 y §7.6](https://web.stanford.edu/~jurafsky/slp3/7.pdf), decoder causal y siguiente token; [Carlini et al. USENIX Security 2021 pp.2633–2650](https://www.usenix.org/conference/usenixsecurity21/presentation/carlini-extracting), abstract: puede reproducir ejemplos memorizados. | PASS: distribución condicionada a prefijo; no recuperación literal garantizada. |
| 02 | Jurafsky/Martin [cap.2 pp.1–2, sección BPE](https://web.stanford.edu/~jurafsky/slp3/2.pdf). Sennrich et al. 2016 §3.2. | PASS: segmentación e IDs ficticios explícitos; reconstrucción exacta del texto con el espacio. |
| 03 | Jurafsky/Martin cap.7 p.1, matriz E; [Vaswani et al. §3.4](https://arxiv.org/pdf/1706.03762#page=5). | PASS: tercer renglón ID2, 4×3; índice base cero; tabla didáctica separada, no atributos semánticos explícitos. |
| 04 | Jurafsky/Martin cap.7 pp.1–2, figuras 7.1–7.2; Vaswani §3.3–3.4. | PASS: transformación contextual, proyección lineal/afín, logits previos a softmax. |
| 05 | Jurafsky/Martin cap.7 §7.6; Vaswani §3.4. | PASS: tres logits [2,1,0], pesos normalizados y redondeos, barras sobre 100%. Greedy no es muestreo. |
| 06 | Jurafsky/Martin cap.7 §7.6, generación iterativa y decodificación; código ejecutado exacto desde storyboard. | PASS: resta del máximo por invariancia a desplazamientos, token 'sí' y distribución. Ejemplo sintético, no ejecución de un LLM real. |

Control numérico independiente en qa_post.py, SHA 6/6 exactos y recomposición pixel-idéntica de los PNG aprobados al estado final. Las fuentes citadas se abrieron y leyeron; no se copiaron figuras. 

Retake no material de locución en escena 5 para evitar pronunciación deficiente de «muestreo». La voz ahora explicita la selección aleatoria según probabilidades, equivalente a la distinción greedy/muestreo de la lámina. Los seis PNG aprobados permanecen intactos.

Escena 6: «token de cierre» conserva el significado de token de fin y evita confusión acústica. No cambia PNG ni expresión.

Escena 6: retake de la instrucción de softmax estable (aplicar la resta a cada puntuación) para impedir que ASR AAC confunda la acción «restar». No se modifica fórmula ni fotograma.
