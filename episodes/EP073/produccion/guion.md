# EP073 v1.1

## Escena 1 — ¿Qué hay dentro de un equipo?
Un sistema embebido cumple una función específica dentro de otro equipo, como un termómetro o un controlador. La alimentación suministra energía; no es la salida del flujo de datos.

## Escena 2 — CPU, MCU y SBC
La CPU ejecuta instrucciones. Un microcontrolador integra CPU, memoria y periféricos. Una computadora de placa única reúne un sistema capaz de ejecutar un sistema operativo.

## Escena 3 — Arduino UNO R3
Arduino UNO R3 usa un ATmega trescientos veintiocho P, de ocho bits y dieciséis megahertz. Catorce pines digitales, seis analógicos, treinta y dos kilobytes de Flash y dos de SRAM.

## Escena 4 — ESP32 DevKitC
ESP32 DevKitC clásico incorpora dos núcleos, conectividad inalámbrica y lógica de tres coma tres volts. El módulo WROOM treinta y dos no se recomienda para diseños nuevos. No extrapoles a toda la familia.

## Escena 5 — Raspberry Pi 5
Raspberry Pi cinco tiene cuatro núcleos de sesenta y cuatro bits, a dos coma cuatro gigahertz. Ejecuta Linux, usa lógica de tres coma tres volts y necesita un ADC externo para medir tensión.

## Escena 6 — ¿Cuál elegir?
UNO para un lazo simple; ESP32 para un nodo conectado; Raspberry Pi para interfaz y procesamiento. Elegí por tus requisitos, no solo frecuencia. Linux general no garantiza tiempo real estricto.
