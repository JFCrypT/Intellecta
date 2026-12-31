# ES003 v7 · ¿Mismo texto, dos respuestas?
Preliminar visual silenciosa, no máster ni publicación. Se conserva estética, cámaras, secuencia y duración de la apertura aprobada, con el texto corregido a «¿Tomamos café?» a solicitud expresa de José. Es una nueva versión exacta todavía pendiente de aprobación. Se continúa con ocho escenas Manim 3D nativas; los planos matemáticos de dimensión 2 se conservan planos en una cámara 3D. El túnel y flujo son metáforas visuales, no arquitectura física ni dimensiones de un LLM.

## Guion visual / locución orientativa sin grabar
| Escena | Acción visual | Locución |
|---|---|---|
| Apertura exacta | Túnel y núcleo únicos, dos reglas, resultados opuestos, distribución común. | Mismo texto y mismos pesos. ¿Por qué salió no, si sí era más probable? |
| S01 | Cuatro fragmentos ficticios «¿», «Tomamos», « café», «?» entran a compuertas, emergen vectores 2D; flechas X1=X4. | Abramos un decoder causal de juguete. A cada embedding agregamos información posicional. El tercer token es « café»: el espacio inicial es parte del fragmento. |
| S02 | La consulta final alcanza cuatro claves por haces con scores calculados. | La consulta del último token se compara con las claves de su prefijo. |
| S03 | Cuatro compuertas de máscara se abren progresivamente; barras de pesos reales. | Una máscara impide mirar el futuro. Softmax da pesos que suman uno. |
| S04 | Suma head-to-tail de valores ponderados en plano 2D. | Esos pesos multiplican valores, no claves. Sumamos las contribuciones. |
| S05 | Pulsos recorren dos caminos residuales, LN y MLP. | En este bloque didáctico, después de atención hay residual y normalización. Luego una red no lineal, otra residual y normalización. |
| S06 | Seis barras signed de logits pasan a seis probabilidades. | Proyectamos el último vector al vocabulario, y softmax transforma puntuaciones en probabilidades. |
| S07 | Anillo de seis intervalos emite pulsos a la CDF; max y cursor u=0,85. | Greedy elige el máximo. Muestrear la misma distribución puede dar otro token. Aquí el valor cero coma ochenta y cinco cae en no. |
| S08 | Dos prefijos alternativos visibles; solo el elegido «no» llega al nodo modelo en el ejemplo. | Se anexa el token elegido y se vuelve a calcular. Un token a la vez. |

## QA teórica
Decoder causal sintético, una cabeza, un bloque post-LN, d_model=d_k=d_v=2, seis tokens ficticios y pesos elegidos a mano. No LLM entrenado, no tokenizador GPT real, no comprensión humana. Arquitectura Transformer original encoder-decoder post-LN; el toy solo contiene un bloque causal. GPT-2 es autoregresivo decoder pre-LN; no universalizar el orden del toy. El material C01 EP070–072 original permanece en `source_repo/` con ejemplos originales de 3 clases y 2 claves segregados. No se desvía hacia RAG/agentes/cuantización.

Fuentes primarias reabiertas el 31/12/2026: Vaswani et al., *Attention Is All You Need*, NeurIPS 2017, [arXiv HTML](https://arxiv.org/html/1706.03762), §3.1–3.5: residual + LayerNorm, producto escalar escalado, máscara antes de softmax, Q/K/V, suma de valores, MLP, embeddings/posición. Radford et al., 2018, [Improving Language Understanding by Generative Pre-Training](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf): objetivo autoregresivo. OpenAI [GPT-2 model.py](https://github.com/openai/gpt-2/blob/master/src/model.py) pre-LN, causalidad y proyección, [sample.py](https://github.com/openai/gpt-2/blob/master/src/sample.py) muestreo categórico y repetición. [OpenAI tiktoken](https://github.com/openai/tiktoken) ejemplo de tokenizer BPE real, no ejecutado para este toy. El ejemplo del cursor uniforme en [0,1) y CDF es matemáticamente equivalente a muestreo categórico a temperatura 1, sin top-k/top-p.

Valores: X=[[1,0],[0,1],[1,1],[1,0]], W_Q=W_K=I, W_V=diag(2,4), W_O=I. S=QKᵀ/√2, M=0 si j<=i, −∞ si j>i. A=softmax por fila(S+M), fila 4≈[0,28628;0,14116;0,28628;0,28628]; O4≈[1,71769;1,70975]. H1=LN(X+O), MLP=ReLU(H1W1)W2 con W1=I y W2=0,5I; H2=LN(H1+MLP(H1)); epsilon 10^-5, h4≈[1,-1]. Logits ≈[-2,-1,-2,0,2,1]. p aproximadas: [0,011521983617047357; 0,03131999869402266; 0,011521983617047357; 0,0851365833173228; 0,6290749639711373; 0,23142448678342264]. Suma 1; CDF acumulada hasta sí=0,7685755132165774. Greedy elige sí, u=0,85 elige no, resto=0,13950054924544017. 53 comprobaciones independientes de todos estos resultados/glifos en qa_numeric_v7.py. La entrada se relabeló de «¿Es digital?» a «¿Tomamos café?». Son 4 tokens compactos ficticios; se muestra «café» en el gráfico para leerlo de manera natural, y el tercer token realmente es « café», con espacio inicial incluido.


Los pesos y cada valor numérico de v6 están congelados; v7 cambia únicamente las etiquetas visibles a una pregunta conversacional familiar. Las respuestas «sí»/«no» son posibles continuaciones sintéticas, no inferencia factual ni comprensión humana. Se conserva el espacio inicial en los tokens de salida « sí» y « no».

## Cronología exacta de la preliminar
| Escena | Inicio s | Fin s | Fotogramas |
|---|---:|---:|---:|
| ES003v7Apertura | 0.000 | 8.750 | 210 |
| S01Embed | 8.750 | 14.208 | 131 |
| S02Query | 14.208 | 18.792 | 110 |
| S03Mask | 18.792 | 25.125 | 152 |
| S04Values | 25.125 | 30.875 | 138 |
| S05Block | 30.875 | 36.375 | 132 |
| S06Logits | 36.375 | 41.833 | 131 |
| S07Choose | 41.833 | 47.042 | 125 |
| S08Repeat | 47.042 | 51.042 | 96 |
