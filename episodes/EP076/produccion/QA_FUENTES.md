# EP076 v1.1 revisión posterior a aprobación
Fuentes primarias revisadas 28/12/2026, [ReAct, Yao et al., ICLR 2023 §2](https://arxiv.org/pdf/2210.03629#page=3) y [Anthropic Engineering, Building effective agents, What are agents?, Agents y Summary](https://www.anthropic.com/research/building-effective-agents). Los ejemplos numéricos son propios, no benchmark.

| Escena | Cotejo y evidencia | Dictamen |
|---|---|---|
|1|Modelo genera texto y el agente integra objetivo, estado y política. ReAct §2 y Anthropic distingue workflows de agents. Agentes no requieren todos un LLM.|PASS.|
|2|Objetivo y cierre comprobables según patrón agentic de Anthropic; ejemplo simulado propio, alerta estrictamente >25 °C.|PASS.|
|3|ReAct usa historial/contexto que permite elegir acciones; nuestra tabla es de nueva información, no estado que pierde muestras. Prueba acumulativa independiente.|PASS.|
|4|ReAct §2 intercalación acciones/razonamiento; a_t=π(s_t), s_{t+1}=U(s_t,a_t,o_t) es notación propia y no pretende ser ecuación del paper. Diagrama incluye feedback y cierre.|PASS.|
|5|Aritmética exacta (22+24+26)/3=24, máximo 26>25; caso de frontera igual a 25 no dispara alerta.|PASS.|
|6|Anthropic Agents, Summary; presupuesto, herramientas limitadas, control de acciones y criterio de parada. Bloqueo no equivale a éxito.|PASS.|

6 PNG del manifiesto exactos y dinámica verificada; pruebas en qa_post.py. Sin sensor real, sin LLM ejecutado, no se afirma benchmark. QA audiovisual pendiente.
