# EP077 v1.1 revisión posterior a aprobación
Fuentes reconsultadas 28/12/2026: [OpenAI Function Calling oficial, How it works, Defining functions, Handling function calls](https://developers.openai.com/api/docs/guides/function-calling); [Anthropic Engineering, Building effective agents, Appendix 2](https://www.anthropic.com/research/building-effective-agents); [ReAct §2](https://arxiv.org/pdf/2210.03629#page=3).

| Escena | Cotejo y evidencia | Dictamen |
|---|---|---|
|1|Solicitud de tool call del modelo y ejecución por aplicación; resultados retornados; ejemplo local, no API.|PASS.|
|2|Instancia JSON diferenciada de esquema, contrato de argumento sensor_id tipo string, requerido enum S1, sin extras. EP077_contrato_schema.json validado y 5 contraejemplos rechazados.|PASS.|
|3|Función local valida ID y retorna lista fija; S2/None/123 rechazados; dispatcher/contrato/permisos generales deben validarse por aplicación previamente.|PASS.|
|4|Cálculo de media exacta 24 y lista vacía ValueError; código visual literal ejecutado.|PASS.|
|5|ReAct §2 observación de resultado/error; reintentos acotados y permisos, no repetir inseguramente. Flujo ilustrativo.|PASS.|
|6|OpenAI vincula llamadas y resultados por ID de llamada; diagrama pareado y comprobación 24 correctos. No confundir declaración con ejecución.|PASS.|

6 PNG exactos y dinámicos comprobados, qa_post.py. No conexión con sensor o modelo. QA audiovisual pendiente.
