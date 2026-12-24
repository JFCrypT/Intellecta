# EP004 — Filtro de Kalman

Preproducción v1.0, sin aprobación, sin voz ni MP4.

| Escena | Narración |
|---|---|
| 1 | Imaginá un depósito cuyo nivel real es aproximadamente constante, pero el sensor oscila. ¿Cómo podés estimar el nivel sin seguir cada fluctuación de la medición? |
| 2 | El modelo escalar supone una evolución aleatoria lenta del nivel. La medición agrega ruido. Las varianzas Q y R representan incertidumbre del modelo y del sensor. |
| 3 | Antes de incorporar la medición, se predice el nivel con el modelo. La incertidumbre aumenta con la varianza del proceso. |
| 4 | La ganancia de Kalman pondera la innovación, que es la medición menos la predicción. Si el sensor es muy incierto, la ganancia disminuye. |
| 5 | El ciclo se repite con cada dato. En este ejemplo sintético la estimación resulta más cercana al nivel real que las mediciones individuales, sin usar datos futuros. |
| 6 | La corrección reduce la covarianza de error. La calidad depende del modelo y las varianzas elegidas; con hipótesis equivocadas no podemos garantizar la estimación. |
