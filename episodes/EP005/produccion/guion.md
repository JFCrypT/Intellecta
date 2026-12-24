# EP005 — Muestreo y aliasing

Preproducción v1.0, sin aprobación, sin voz ni MP4.

| Escena | Narración |
|---|---|
| 1 | Un microcontrolador recibe señales físicas en instantes discretos. Si medís demasiado lentamente, una frecuencia alta puede parecer otra frecuencia distinta. Veámoslo. |
| 2 | Tomamos doce muestras por segundo de una señal senoidal de tres hertz. La secuencia conserva información suficiente para reconstruirla bajo las condiciones ideales del teorema de muestreo. |
| 3 | Pero si la frecuencia sube a quince hertz, obtenemos exactamente las mismas muestras. La razón es que quince menos doce es tres. |
| 4 | La frecuencia observable se pliega al intervalo entre cero y la mitad de la frecuencia de muestreo. Aumentar la frecuencia física no garantiza que la secuencia cambie. |
| 5 | Para reconstrucción ideal de una señal limitada en banda, el muestreo debe superar el doble de su máxima frecuencia. Un filtro antialias analógico atenúa componentes fuera de banda. |
| 6 | En control, el filtro puede introducir desfase y alterar la estabilidad. Hay que comprobar el lazo completo. Muestreo y filtrado no se eligen de manera aislada. |
