# EP009 PWM · producción v3.0

25/12/2026. Aprobación v3.0 del propietario 24/12 23:32 AR. 6/6 fotogramas exactos y movimiento explicativo 6/6: trazado de pulsos, variación de ancho, respuesta RC, flujo del temporizador a etapa de manejo y comparación de potencias. Subíndice t_ON preservado. Inspección de contacto completa.

QA matemático: modelo de 0–5 V, período 1 ms y tau=10 ms; 100000 muestras por período, media 5D y RMS 5√D, solución periódica RC contra solve_ivp independiente (1001 puntos por caso) y continuidad, 0,12497 Vpp a D=.5, potencia resistiva 100 ohm 0,125 W. Véase QA_MODELO_v3.json. No afirmar que frecuencia de ejemplo sea de Arduino. Cotejo [Arduino Help Center](https://support.arduino.cc/hc/en-us/articles/9350537961500-Use-PWM-output-with-Arduino): analogWrite, resolución 8 bits por defecto y pines compatibles; cátedra Comunicación I PWM/PDM (material registrado en QA_PREPRODUCCION/CS010). El video ilustra evolución y filtrado, CS010 conserva tablas y fórmulas como referencia, no repetir contenido.

Voz Orpheus Rioplatense 1795 male, música ya autorizada Nowhere Land 95–132 y Voltaic 0–15,174–196 (según duración final); intervalos inéditos, no descargar música externa. No publicar hasta QA final y registrar archivo Drive tras verificación nativa.
