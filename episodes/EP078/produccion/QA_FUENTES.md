# EP078 v1.1 revisión posterior a aprobación
Fuentes reconsultadas 28/12/2026: [Wu et al., AutoGen, §§2.1–2.2, 3 y 4](https://arxiv.org/pdf/2308.08155#page=3); [Anthropic Engineering, Building effective agents, Evaluator-optimizer, Workflows y When and when not to use agents](https://www.anthropic.com/research/building-effective-agents). Casos e índices propios; simulación determinista y no ejecución de agentes reales.

| Escena | Cotejo y evidencia | Dictamen |
|---|---|---|
|1|AutoGen §2 describe roles configurables y coordinación, no arquitectura universal; nuestra simulación de funciones no pretende ser un benchmark.|PASS.|
|2|Patrón evaluador/optimizador: referencia independiente del informe, recálculo sobre muestras originales, media y máximo.|PASS.|
|3|Prueba independiente: propuesta de media 25, referencia 24, error 1 > 10⁻⁶; rechazo aunque aviso y máximo sean correctos.|PASS.|
|4|Código visual literal con guardas estrictas para lista/tupla no vacía, numéricos finitos y tupla de 3 campos con booleano. 7 muestras inválidas y 10 informes malformados/errados rechazados, sin excepciones no controladas, frontera 25 correcta.|PASS.|
|5|Feedback con máximo de dos propuestas predefinidas; primera falla y segunda pasa; dos fallidas generan FALLO. No se ejecuta LLM, no inferencia sobre superioridad.|PASS.|
|6|AutoGen evaluación y Anthropic When (and when not) to use agents: coste/latencia/calidad contra referencia. Métrica propia N aceptadas tras verificar/N evaluadas>0, no benchmark estándar.|PASS.|

6 PNG exactos y dinámicos comprobados, pruebas reproducibles qa_post.py. QA audiovisual pendiente.
