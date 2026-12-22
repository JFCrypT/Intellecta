# EP029 · PID en un PLC

**Estado:** guion, simulación y fotogramas de revisión técnica. La aprobación visual expresa del propietario es condición previa a narrar y montar; esta revisión no implica aprobación de video ni publicación. Se conserva el [borrador histórico v0.9](../versiones/v0.9/guion.md).

**Guion canónico:** [`guion.srt`](guion.srt), 15 escenas × 6 s = 90 s nominales. Período del controlador simulado, duración del ensayo y duración editorial son distintos. Los 150 s de la planta se muestran acelerados y se estudian tramos diferentes en distintas escenas.

## Modelo y resultados reproducibles

Modelo ideal de horno industrial de primer orden con temperatura ambiente 20 °C, constante de tiempo de 18 s y ganancia de 1 °C por punto porcentual de potencia. Consigna 80 °C; actuador ideal entre 0 % y 100 %. Sin perturbaciones, ruido ni retardos de instrumentación; no se modela refrigeración activa. Estado inicial 20 °C, integral inicial nula, derivada inicial nula. No usar estos valores para ajustar un horno real.

Tasa del controlador: Ts = 0,5 s. Potencia mantenida entre muestras. Con la salida fija u[k], el modelo térmico exacto por intervalo es `T[k+1] = (20 + u[k]) + (T[k] − 20 − u[k]) exp(−Ts/18)`. En la fórmula se sobreentiende la ganancia de 1 °C por punto de potencia.

`P = Kp·e`, `I_c = I + Ki·e·Ts`, `D = −Kd·(T[k]−T[k−1])/Ts`. Ganancias del ensayo exclusivamente didáctico: Kp = 3 puntos %/°C; Ki = 0,25 puntos %/(°C·s); Kd = 1 punto %·s/°C. Derivar la medición evita un salto directo en D ante un cambio de consigna. La integral se congela cuando su incremento propuesto empuja la salida saturada más hacia el límite; puede integrar en sentido contrario. Se limita la suma final a [0,100]. La comparación conserva planta, ganancias, consigna y período; sin anti-windup mantiene el mismo límite de salida pero siempre integra.

Resultados calculados en este caso: pico **80,13 °C** a 47,5 s con integración condicional y **88,76 °C** a 25,5 s sin ella; ambos convergen hacia 80 °C y 60 % de potencia. No es garantía general de estabilidad, sobreimpulso ni seguridad. El ejemplo de control nunca sustituye protecciones térmicas independientes.

[Bloque ST didáctico](PID_Didactico.st) y [redes Ladder ejecutables en el simulador](../../../src/produccion/temas/pid_horno_ld.py): mismas variables, período y orden. En Ladder se muestran redes LD didácticas de inicialización, SUB/MUL/DIV, candidato integral, tres ramas de comparaciones en paralelo (dos comparaciones en serie por rama), MOVE condicional, ADD/LIMIT y MOVE de memoria. ST presenta los mismos pasos, con la condición completa: no hay una bandera sin definir. La tarea se ejecuta para Ts positivo; el proyecto no afirma compilación ni prueba en PLC real. Las etiquetas exactas, habilitaciones de bloques y asociación de E/S dependen del fabricante. La representación no es plano de cableado.

## Storyboard

1. Horno industrial y lazo visual en funcionamiento.
2. Consigna, sensor y pedido de potencia.
3. P frente al error en la muestra actual.
4. I como memoria; corrección de régimen.
5. D sobre la medición y signo de su contribución.
6. Tarea de 0,5 s y retención de la orden: gráfica escalonada de la potencia.
7. Dos respuestas del mismo horno (único cambio: integración condicional).
8. Ladder: comparar Ts > 0, bobina de habilitación y contacto NO, arranque NC y redes aritméticas para E/P/D.
9. Ladder: DeltaI, ICandidato y salida bruta provisional; comparadores con bobinas de límites y signos.
10. Ladder: dos contactos por rama, tres ramas paralelas, bobina PuedeIntegrar y red NO que gobierna MOVE.
11. Ladder: suma, LIMIT y MOVE de PV a memoria.
12. ST: inicialización y asignaciones de E, P y D.
13. ST: comparación de límites y signos, expresión booleana e IF equivalente.
14. ST: LIMIT y persistencia de PV para la próxima muestra.
15. Alcance de la simulación y protecciones independientes.

## Fuentes primarias

- [IEC 61131-3:2025: Structured Text y Ladder Diagram](https://webstore.iec.ch/en/publication/68533).
- [MathWorks: anti-windup por clamping y back-calculation](https://www.mathworks.com/help/simulink/slref/anti-windup-control-using-a-pid-controller.html). El ejemplo de MathWorks tiene retardo; no se atribuye su planta ni sus números a este video.

Validación local: `python -m unittest discover -s tests -p test_ep029_pid_en_plc.py`. Solo preparar fotogramas antes de aprobar la dirección visual; no generar voz ni montar el video. No subir medios al repositorio.
