# EP021 · Qué es un PLC

**Guion canónico:** [guion.srt](guion.srt), 12 escenas de seis segundos nominales. La narración montada define el tiempo final. No sustituir la voz ni usar este resumen como texto de síntesis.

## Concepto

Un PLC genérico lee la solicitud de llenado (DI0) y el permiso del sensor (DI1 = 1 cuando el agua está por debajo del límite). Abre una electroválvula simulada normalmente cerrada (DO0) únicamente si ambas entradas están activas. Al alcanzar el nivel límite cae el permiso físico; la copia, el valor calculado y la salida se actualizan en los pasos del scan didáctico. Ladder y ST representan la misma lógica sin enclavamiento. No hay cableado real, control cuantitativo del caudal ni función de seguridad.

## Animación

Módulo DIN genérico con CPU, bornes y luces de diagnóstico; los LEDs DI/DO siguen las E/S **físicas**. Separar conexiones de señal y cañería de agua. Mostrar nivel y chorro, scan simplificado, rung, ST y tabla de verdad en momentos complementarios. Ver [procedimiento y fuentes](LEEME.md).
