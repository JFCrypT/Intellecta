# EP029 · PID en un PLC

**Estado:** guion, simulación y fotogramas de revisión técnica. La aprobación visual expresa del propietario es condición previa a narrar y montar; esta revisión no implica aprobación de video ni publicación. Se conserva el [borrador histórico v0.9](../versiones/v0.9/guion.md).

**Guion canónico:** [`guion.srt`](guion.srt), 14 escenas × 6 s = 84 s nominales. Período del controlador simulado, duración del ensayo y duración editorial son distintos. Los 150 s de la planta se muestran acelerados y se estudian tramos diferentes en distintas escenas.

## Modelo y resultados reproducibles

Modelo ideal de horno industrial de primer orden con temperatura ambiente 20 °C, constante de tiempo de 18 s y ganancia de 1 °C por punto porcentual de potencia. Consigna 80 °C; actuador ideal entre 0 % y 100 %. Sin perturbaciones, ruido ni retardos de instrumentación; no se modela refrigeración activa. Estado inicial 20 °C, integral inicial nula, derivada inicial nula. No usar estos valores para ajustar un horno real.

Tasa del controlador: Ts = 0,5 s. Potencia mantenida entre muestras. Con la salida fija u[k], el modelo térmico exacto por intervalo es `T[k+1] = (20 + u[k]) + (T[k] − 20 − u[k]) exp(−Ts/18)`. En la fórmula se sobreentiende la ganancia de 1 °C por punto de potencia.

`P = Kp·e`, `I_c = I + Ki·e·Ts`, `D = −Kd·(T[k]−T[k−1])/Ts`. Ganancias del ensayo exclusivamente didáctico: Kp = 3 puntos %/°C; Ki = 0,25 puntos %/(°C·s); Kd = 1 punto %·s/°C. Derivar la medición evita un salto directo en D ante un cambio de consigna. La integral se congela cuando su incremento propuesto empuja la salida saturada más hacia el límite; puede integrar en sentido contrario. Se limita la suma final a [0,100]. La comparación conserva planta, ganancias, consigna y período; sin anti-windup mantiene el mismo límite de salida pero siempre integra.

Resultados calculados en este caso: pico **80,13 °C** a 47,5 s con integración condicional y **88,76 °C** a 25,5 s sin ella; ambos convergen hacia 80 °C y 60 % de potencia. No es garantía general de estabilidad, sobreimpulso ni seguridad. El ejemplo de control nunca sustituye protecciones térmicas independientes.

### Enfoque elegido: bloque PID integrado

El propietario pidió volver a mostrar la implementación industrial mediante un bloque PID integrado, comparando la misma interfaz en LD y ST. `FB_PID` es un nombre genérico didáctico, no una biblioteca existente; `PID_Horno` es una instancia con memoria entre ejecuciones. En LD, la red 01 reúne el contacto NO `SensorValido` y el NC `Paro` para escribir la bobina normal `HabilitarPID`. La red 02 usa un contacto NO de ese permiso para EN de la instancia. Si no hay permiso, el contacto NC de la red 03 habilita MOVE y escribe cero en Potencia, sin arrastrar la orden anterior. Los pines dedicados transportan números. `U` es una salida REAL asociada a `Potencia`, no una bobina. En ST, `:=` pasa las entradas y `=>` asocia la salida. La rama IF de ST replica la condición y su ELSE ordena cero. Se modela operación normal del bloque habilitado, sin fallos internos; si se omite la llamada, su estado se conserva. El retorno a servicio, los modos, el reset, la transferencia sin salto y el manejo de diagnóstico dependen del PLC y no se validan aquí. Paro es un bit didáctico de mando, no un circuito ni una función de seguridad. Se elige una de las dos llamadas: ejecutar ambas sobre la misma instancia duplicaría el cálculo.

Los pines, formato de ganancias, modo de operación y opciones de anti-windup reales dependen del fabricante. El pin ilustrativo `AntiWindup` activa integración condicional **en este modelo**, sin atribuir ese mecanismo a todos los equipos. Configurar `Ts` no programa la tarea: la tarea debe operar con el mismo período. No se afirma compilación, firmware ni conexión con un PLC real.

Se conserva la implementación manual como antecedente técnico: [ST didáctico](PID_Didactico.st), [redes numéricas simuladas](../../../src/produccion/temas/pid_horno_ld.py) y PR #34–35. No corresponde al enfoque visual actual. Las aprobaciones antiguas no habilitan voz ni montaje para esta versión.

## Storyboard

1. Horno industrial y lazo visual en funcionamiento.
2. Consigna, sensor y pedido de potencia.
3. P frente al error en la muestra actual.
4. I como memoria; corrección de régimen.
5. D sobre la medición y signo de su contribución.
6. Tarea de 0,5 s y retención de la orden: gráfica escalonada de la potencia.
7. Dos respuestas del mismo horno (único cambio: integración condicional).
8. Configurar bloque, ganancias, límites y anti-windup; memoria de instancia.
9. Ladder: dos contactos y bobina de permiso (R1); MOVE a cero sin permiso (R3).
10. Ladder: contacto NO de permiso habilita el bloque integrado (R2); potencia REAL por U.
11. ST: mismo permiso y llamada con los mismos pines por nombre.
12. ST: salida U a Potencia y alternativa ELSE para ordenar cero.
13. Contrapunto LD/ST: una llamada por muestra, no ambas; mismo cálculo.
14. Alcance de la simulación y protecciones independientes.

## Fuentes primarias

- [IEC 61131-3:2025: Structured Text y Ladder Diagram](https://webstore.iec.ch/en/publication/68533).
- [MathWorks: anti-windup por clamping y back-calculation](https://www.mathworks.com/help/simulink/slref/anti-windup-control-using-a-pid-controller.html). El ejemplo de MathWorks tiene retardo; no se atribuye su planta ni sus números a este video.

Validación local: `python -m unittest discover -s tests -p test_ep029_pid_en_plc.py`. Solo preparar fotogramas antes de aprobar la dirección visual; no generar voz ni montar el video. No subir medios al repositorio.
