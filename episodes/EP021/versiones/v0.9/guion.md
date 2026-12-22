# EP021 — ¿Qué es un PLC y cómo se programa?

Estado: guion técnico, sin narración ni render. Objetivo 65–90 s, sujeto a la voz real.

| Escena | Narración | Animación |
|---|---|---|
| 1 | ¿Cómo sabe una máquina industrial cuándo arrancar, detenerse o regular su velocidad? | Cinta transportadora, sensor y motor. |
| 2 | Un PLC es un controlador lógico programable, diseñado para automatizar procesos físicos. | PLC modular, fuente, CPU, entradas y salidas. |
| 3 | Lee sensores, ejecuta un programa y actualiza sus salidas. Este ciclo se repite. | Ciclo típico; reloj y señales. No todos los PLC usan una única tarea cíclica. |
| 4 | Las entradas pueden ser digitales, como un pulsador, o analógicas, como una medición de temperatura. | Comparación 0/1 y señal analógica escalada. |
| 5 | En Ladder, la lógica se dibuja con contactos y bobinas, como un circuito de relés. | Peldaño de permiso de marcha y bobina. |
| 6 | En texto estructurado, la misma lógica se expresa mediante instrucciones de programación. | ST y LD equivalentes, activación sincronizada. |
| 7 | También puede ejecutar algoritmos de control, como un PID, para regular una temperatura. | Consigna, sensor, PID, potencia y horno simulado. |
| 8 | El programa se ejecuta en el controlador, no en la computadora que lo programó. | Descargar programa, desconectar PC, PLC sigue ejecutando. |
| 9 | Los PLC son una pieza fundamental de la automatización industrial. | PLC, HMI, SCADA y proceso; distinguir supervisión y control local. |

Ejemplo LD didáctico: `|--[ Permiso ]--[ Marcha ]--( Motor )--|`.
ST equivalente: `Motor := Permiso AND Marcha;`.
No representa un circuito de parada de emergencia certificado ni una lógica de enclavamiento real.

Fuente: IEC 61131-3:2025 (LD, ST, FBD y SFC); documentación ISA: https://www.isa.org/web/acom/article/how-programming-standards-improve-automation-and-controls .
