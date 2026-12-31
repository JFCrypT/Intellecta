# ES003 v4 — ¿Mismo texto, dos respuestas?
**Preliminar silenciosa; no aprobación ni publicación.** Nueva estrategia de José (13:40 ART): no alcanza mostrar un número, hace falta provocar curiosidad y mostrar la contradicción. La comparación usa exactamente el mismo modelo, pesos y texto, cambiando solo la regla de decodificación. El texto didáctico adaptado «¿Es digital?» consta de cuatro fragmentos e IDs compactos ficticios; no corresponde a la tokenización de un chatbot real. Los pesos son elegidos a mano, no entrenados; no se pretende que la respuesta de este toy sea semánticamente correcta. El cálculo permanece idéntico al toy numérico de ES003 v3. Los storyboards originales de EP070–072 se conservan íntegros en `source_repo`: en particular, el ejemplo original de fragmentos Electró/nica/[esp]digital/. y sus IDs ficticios [17,8,23,5] no se presentan como la tokenización real del nuevo texto.

## Secuencia narrativa
1. **Contradicción ya en el primer plano:** dos terminales idénticas con el mismo texto, aparecen «sí» y «no», en simultáneo. Solo se distingue máximo y muestreo. Una única barra revela que las probabilidades son iguales: sí 62,9%, no 23,1%, otros 14,0%. ¿Cómo salió no si sí ganaba?
2. La caja se abre: cuatro fragmentos, IDs compactos, embedding más posición, vectores de 2 componentes. Vectores exactos animados en el plano; W y P fijos de ejemplo.
3. Consulta final Q4 en movimiento hacia las cuatro K; las claves se asocian a sus piezas. Productos internos escalados por raíz de 2. Q,K,V tienen dimensiones 4×2.
4. Una consulta que se mueve de 1→4 desbloquea posiciones; las compuertas indican 0/−∞ y las barras cambian a los pesos **reales** A de cada fila. Futuro pesa 0, cada fila suma 1. Visualización del efecto de la máscara, no solo una tabla.
5. Valores V y multiplicadores A4j se convierten en suma vectorial real, flechas sucesivas cabeza-cola, escala común. Resultado O4=[1,718;1,710].
6. Dos rutas residuales visibles, pulsos recorren cada conexión. Atención, LayerNorm y MLP se muestran con sus valores reales. Es single-head post-norm didáctico; arquitectura de LLM real puede diferir.
7. Proyección de h4 al vocabulario de seis logits; los segmentos negativos y positivos se convierten en barras de probabilidades con softmax. Resultado exacto redondeado: «sí» 62,9%, «no» 23,1%; resto candidatos se muestra.
8. Regreso al problema inicial: misma distribución acumulada. Greedy elige máximo; u=0,85 de muestra ilustrada cae en «no», CDF hasta «sí» ≈0,769. Solo cambió la regla de selección.
9. Dos nuevos prefijos posibles; únicamente se añadió el token elegido. Ambos posibles prefijos llegan nuevamente al nodo del modelo; repetición con el prefijo elegido, nunca retorno al prefijo viejo. No hay afirmación sobre la siguiente palabra.

## Fuentes primarias y concordancia
- Vaswani et al., *Attention Is All You Need*, NeurIPS 2017, https://arxiv.org/abs/1706.03762 (secciones 3.1–3.5: residual, LayerNorm, atención escalada, máscara de decoder, feed-forward y codificación posicional). Modelo original encoder-decoder; aquí solo un bloque causal post-norm de juguete.
- Radford et al., *Improving Language Understanding by Generative Pre-Training*, 2018, https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf (modelado autoregresivo y decoder Transformer).
- GPT-2 código fuente oficial, https://github.com/openai/gpt-2/blob/master/src/model.py (máscara causal y bloques pre-norm auténticos; no confundir con este ejemplo post-norm).
- OpenAI tiktoken, https://github.com/openai/tiktoken (tokenización BPE; los índices de nuestra demostración son ficticios, no de tiktoken).
- C01 EP070–072 storyboards originales de Intellecta con hashes en `source_repo/blob_manifest.json`. Se preserva enfoque de tokenización, embeddings, atención y generación, sin desviar a RAG/agentes. No se trata rendimiento/cuantización porque la pregunta de este especial es la producción del siguiente token.

## QA
33 comprobaciones independientes: matrices escalares, causalidad/prefix invariance, softmax por fila, suma ponderada, residual+LN+MLP, logits, CDF y elección, glifos; ejemplos originales 3 clases y 2 claves segregados. El cambio de etiquetas del toy no cambia matrices ni pesos. Visualizaciones se generan a partir del código `toy_llm_v4.py`, no números inventados. Las animaciones no son imágenes fijas; se construyen en Manim.

## Borrador de locución por secuencia (sin render, ajustar a duración al aprobar)
1. «Mismo texto. Misma red. Dos respuestas distintas. ¿Cómo salió no si sí tenía más probabilidad?»
2. «Primero, troceamos el texto en tokens. Cada índice selecciona un vector; agregamos información de posición. Usaremos pesos e índices ficticios.»
3. «La consulta del último token se compara con las claves de su contexto.»
4. «La máscara causal impide mirar el futuro. Softmax convierte las puntuaciones en pesos.»
5. «Multiplicamos los valores por esos pesos, y sumamos vectorialmente.»
6. «La atención se combina con conexiones residuales, normalización y una red no lineal. Nuestro bloque es un modelo de juguete.»
7. «Proyectamos el último vector al vocabulario y obtenemos probabilidades.»
8. «Greedy elige el máximo. Pero al muestrear de esa misma distribución, puede salir otro token.»
9. «Se anexa el elegido al texto y el proceso se repite.»
