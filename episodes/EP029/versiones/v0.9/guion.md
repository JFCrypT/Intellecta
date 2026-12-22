# EP029 — PID en un PLC: Ladder y Structured Text

Estado: guion y ejemplo ST didáctico; sin compilación en hardware, voz ni render.

Ejemplo: horno eléctrico simulado, consigna 80 °C, sensor de temperatura, salida de potencia 0–100 %. El PLC ejecuta el bloque en una tarea periódica. Ts = 0,1 s en la simulación. Las ganancias tienen unidades %/°C, %/(°C·s) y %·s/°C. La derivada actúa sobre la medición para evitar el salto derivativo al cambiar la consigna; no se incluye filtro derivativo, necesario evaluar ruido en una aplicación real.

| Escena | Narración | Animación |
|---|---|---|
| 1 | ¿Cómo mantiene un PLC la temperatura de un horno? | Horno, sensor, potencia y consigna. |
| 2 | El sensor informa la temperatura y el controlador calcula el error. | SP − PV, termómetro. |
| 3 | El PID combina tres acciones: proporcional, integral y derivativa. | P, I, D y ecuación discreta. |
| 4 | Como el PLC trabaja en instantes discretos, la integral se acumula y la derivada se aproxima mediante diferencias. | Ts, suma acumulada y pendiente. |
| 5 | En Ladder podemos llamar un bloque PID con entradas y salidas conectadas. | Bloque de función con SP, PV, Ts y U; interfaz ilustrativa, no universal. |
| 6 | En texto estructurado podemos programar el algoritmo directamente. | Código ST, resaltar cálculo de P, I y D. |
| 7 | La salida se limita entre cero y cien por ciento, y evitamos que la integral siga creciendo durante la saturación. | Saturación y anti-windup. |
| 8 | Mirá cómo la temperatura se acerca a la consigna en esta simulación. | Gráficas de temperatura y potencia sincronizadas. |
| 9 | El control real también requiere protecciones, diagnóstico y una puesta en servicio segura. | Protección independiente de sobretemperatura; no mostrar el PID como protección de seguridad. |

Ladder: llamada al mismo bloque de función `PID_Didactico` en un peldaño siempre habilitado durante la tarea periódica. Pines SP, PV, Kp, Ki, Kd, Ts y salida U. No es un bloque PID estándar universal: cada fabricante tiene su interfaz. ST completo en `PID.st`. No se presenta como programa listo para controlar maquinaria real.

Referencia: https://www.isa.org/web/acom/article/how-programming-standards-improve-automation-and-controls ; https://infosys.beckhoff.com/content/1033/tcquickstart/5281654411.html .
