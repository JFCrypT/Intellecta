# CS029 revisión posterior a aprobación v1.1, 28/12/2026
- Lámina 1: ReAct, Yao et al. [§2](https://arxiv.org/pdf/2210.03629#page=3); Anthropic [What are agents?](https://www.anthropic.com/research/building-effective-agents). LLM genera tokens; agente añade política, objetivo, estado y acciones; no todo agente requiere LLM.
- Lámina 2: ReAct §2 intercalación de razonamiento, acción y observaciones. a_t=π(s_t), s_{t+1}=U(s_t,a_t,o_t) notación ilustrativa, no ecuación original ReAct; criterios de cierre, limites y permiso.
- Lámina 3: OpenAI [Function calling, How it works/Defining functions/Handling function calls](https://developers.openai.com/api/docs/guides/function-calling). Propuesta no es ejecución. Contrato y parámetros, ejemplo leer_sensor S1; schema comprobado. Media (22+24+26)/3=24.
- Lámina 4: Wu et al. [AutoGen §§2.1–2.2](https://arxiv.org/pdf/2308.08155#page=3), Anthropic [Evaluator-optimizer](https://www.anthropic.com/research/building-effective-agents). Referencia recalculada desde los datos originales e independiente del informe; error 1 al proponer 25 frente a 24. Tasa propia de tareas aceptadas/evaluadas, denominador positivo. Comparar costo y latencia, no superioridad universal.

4 PNG RGB exactos aprobados, pruebas qa_post.py; ficha sin narración ni música.
