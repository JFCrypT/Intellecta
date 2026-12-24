# EP047 · Guion v1.0

| Escena | Narración |
|---|---|
| 1 | Un MOSFET puede actuar como interruptor electrónico. En apagado prácticamente no conduce y en encendido presenta una resistencia pequeña. Pero las pérdidas no son cero. |
| 2 | En este ejemplo ideal, un MOSFET de canal N controla una carga resistiva de seis ohmios alimentada con doce voltios. El driver controla la tensión de puerta respecto de fuente. |
| 3 | Supongamos una resistencia en conducción de cincuenta miliohmios. La corriente se aproxima a dos amperios y la pérdida de conducción es casi dos décimas de vatio. Con un ciclo de trabajo del cincuenta por ciento, el promedio es la mitad. |
| 4 | El umbral no asegura plena conducción. El driver debe cargar la puerta y las capacitancias, y eso lleva un tiempo. Durante ese intervalo conviven corriente y tensión. |
| 5 | La potencia instantánea es el producto de tensión drenador fuente y corriente. Integrar esa potencia en la transición da la energía perdida, que se transforma en calor. |
| 6 | Multiplicamos las energías por ciclo por la frecuencia de conmutación. En un diseño real debemos consultar la hoja de datos, temperatura, condición de puerta y límites de corriente y tensión. |
