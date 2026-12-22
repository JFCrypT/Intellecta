# EP029 · PID en un PLC

**Estado:** guion, simulación y fotogramas de revisión técnica. La aprobación visual expresa del propietario es condición previa a narrar y montar; esta revisión no implica aprobación de video ni publicación. Se conserva el [borrador histórico v0.9](../versiones/v0.9/guion.md).

**Guion canónico:** [`guion.srt`](guion.srt), 12 escenas × 6 s = 72 s nominales. Período del controlador simulado, duración del ensayo y duración editorial son distintos. Los 150 s de la planta se muestran acelerados y se estudian tramos diferentes en distintas escenas.

## Modelo y resultados reproducibles

Modelo ideal de horno industrial de primer orden con temperatura ambiente 20 °C, constante de tiempo de 18 s y ganancia de 1 °C por punto porcentual de potencia. Consigna 80 °C; actuador ideal entre 0 % y 100 %. Sin perturbaciones, ruido ni retardos de instrumentación; no se modela refrigeración activa. Estado inicial 20 °C, integral inicial nula, derivada inicial nula. No usar estos valores para ajustar un horno real.

Tasa del controlador: Ts = 0,5 s. Potencia mantenida entre muestras. Con la salida fija u[k], el modelo térmico exacto por intervalo es `T[k+1] = (20 + u[k]) + (T[k] − 20 − u[k]) exp(−Ts/18)`. En la fórmula se sobreentiende la ganancia de 1 °C por punto de potencia.

`P = Kp·e`, `I_c = I + Ki·e·Ts`, `D = −Kd·(T[k]−T[k−1])/Ts`. Ganancias del ensayo exclusivamente didáctico: Kp = 3 puntos %/°C; Ki = 0,25 puntos %/(°C·s); Kd = 1 punto %·s/°C. Derivar la medición evita un salto directo en D ante un cambio de consigna. La integral se congela cuando su incremento propuesto empuja la salida saturada más hacia el límite; puede integrar en sentido contrario. Se limita la suma final a [0,100]. La comparación conserva planta, ganancias, consigna y período; sin anti-windup mantiene el mismo límite de salida pero siempre integra.

Resultados calculados en este caso: pico **80,13 °C** a 47,5 s con integración condicional y **88,76 °C** a 25,5 s sin ella; ambos convergen hacia 80 °C y 60 % de potencia. No es garantía general de estabilidad, sobreimpulso ni seguridad. El ejemplo de control nunca sustituye protecciones térmicas independientes.

[Bloque ST didáctico](PID_Didactico.st): mismas constantes y operaciones del controlador simulado; `puede_integrar` en el fotograma es abreviatura visual para su condición completa. No se compiló ni probó en hardware. Ladder ilustra una llamada simbólica; parámetros, mapeo y función cambian por fabricante. El PLC y el horno dibujados son genéricos, no son un plano de cableado.

## Storyboard

1. Horno industrial y lazo visual en funcionamiento.
2. Consigna, sensor y pedido de potencia.
3. P frente al error en la muestra actual.
4. I como memoria; corrección de régimen.
5. D sobre la medición y signo de su contribución.
6. Tarea de 0,5 s y retención de la orden: gráfica escalonada de la potencia.
7. Saturación de la salida entre cero y cien.
8. Cuándo se congela la integral y cuándo se permite liberarla.
9. Dos respuestas simuladas del mismo caso, con y sin anti-windup.
10. Bloque Ladder didáctico, entradas SP/PV y salida U.
11. Resumen de ST y referencia al bloque de ejemplo reproducible.
12. Alcance del modelo y requisito de protecciones independientes.

## Fuentes primarias

- [IEC 61131-3:2025: Structured Text y Ladder Diagram](https://webstore.iec.ch/en/publication/68533).
- [MathWorks: anti-windup por clamping y back-calculation](https://www.mathworks.com/help/simulink/slref/anti-windup-control-using-a-pid-controller.html). El ejemplo de MathWorks tiene retardo; no se atribuye su planta ni sus números a este video.

Validación local: `python -m unittest discover -s tests -p test_ep029_pid_en_plc.py`. Solo preparar fotogramas antes de aprobar la dirección visual; no generar voz ni montar el video. No subir medios al repositorio.
