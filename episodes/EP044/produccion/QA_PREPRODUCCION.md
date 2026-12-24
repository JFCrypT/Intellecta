# QA de preproducción EP044
- 6 escenas; duración provisional 72.25s, 18 cues.
- Cálculos reproducibles: ejecutar model.py.
- Sin voz, música ni video; sujeto a aprobación visual.
- Fuente y límites en FUENTES.md.
- Imagen original del circuito NPN en emisor común. Modelo exponencial: VCQ=5V, gm=38,685 mS, Av=-193,424 V/V, vC entre 4,598 y 5,372 V, derivada central PASS. 6 PNG 1080×1920 y movimiento 6/6, inspección visual.

## Revisión didáctica (24/12/2026)
Seis escenas con identificador de amplificador de emisor común, punto de operación, transconductancia, modelo de pequeña señal, ganancia y límites. ICQ=1 mA, RC=5 kΩ, VCC=10 V, VT=25,85 mV: VCQ=5 V, gm=38,6847 mS, Av=−193,4236 V/V sin carga y sin efecto Early; una entrada de 2 mV da magnitud pico lineal 0,386847 V. Con el modelo exponencial, vC entre 4,59779 y 5,37226 V (asimetría no lineal leve). Pendiente numérica centrada y modelo g_mR_C: PASS. Se diferencia pequeña señal de la región de corte/saturación y no se extrapola el modelo exponencial al funcionamiento saturado. Pendiente aprobación visual.
