# EP074 v1.1 — revisión posterior a aprobación visual (28/12/2026)

**PASS teórico y numérico.** Fotogramas aprobados preservados; se coteja contenido de cada escena/lámina contra fuente primaria y ejemplo. La auditoría independiente previa se conserva en auditoria_previa.json.

| Escena/lámina | Fuente/ubicación | Dictamen y evidencia |
|---|---|---|
| 1 | [Arduino Analog Input](https://docs.arduino.cc/tutorials/uno-rev3/AnalogInput) conexión potenciómetro/LED | PASS: Pot 10 kΩ entre 5 V y GND, cursor A0, D13 LED integrado. GND común. |
| 2 | [Microchip ATmega328P, 7810D](https://ww1.microchip.com/downloads/en/DeviceDoc/Atmel-7810-Automotive-Microcontrollers-ATmega328P_Datasheet.pdf) §13 I/O ports; [Arduino UNO R3](https://docs.arduino.cc/hardware/uno-rev3/) | PASS: INPUT_PULLUP activo bajo; LED D13. No confundir pin input con analogRead. |
| 3 | [Microchip ATmega328P, 7810D](https://ww1.microchip.com/downloads/en/DeviceDoc/Atmel-7810-Automotive-Microcontrollers-ATmega328P_Datasheet.pdf) §23 conversión ADC, p.213 y p.215 | PASS: 2^10=1024 códigos, 5/1024=4,8828125 mV; primera transición ideal a 0,5 LSB. Resolución no es exactitud. |
| 4 | [Arduino Analog Input](https://docs.arduino.cc/tutorials/uno-rev3/AnalogInput); [Microchip ATmega328P, 7810D](https://ww1.microchip.com/downloads/en/DeviceDoc/Atmel-7810-Automotive-Microcontrollers-ATmega328P_Datasheet.pdf) §23 | PASS: 512*5/1024=2,50 V ideal; 1023 representa 4,9951171875 V, no 5 V exactos. Calibrar Vref. |
| 5 | [Arduino attachInterrupt](https://docs.arduino.cc/language-reference/en/functions/external-interrupts/attachInterrupt) tabla UNO R3 D2/D3; [avr-libc atomic](https://avrdudes.github.io/avr-libc/avr-libc-user-manual/group__util__atomic.html) Detailed Description | PASS: volatile no asegura acceso atómico a 32 bits en AVR. Copia protegida en loop, entra con IRQ habilitada; contador módulo 2^32 y riesgos de pérdida de flancos. |
| 6 | [Arduino Analog Input](https://docs.arduino.cc/tutorials/uno-rev3/AnalogInput); [Arduino attachInterrupt](https://docs.arduino.cc/language-reference/en/functions/external-interrupts/attachInterrupt) | PASS: Sketch completo, host 1024 valores, IRQ mock y overflow PASS; pausa 100 ms además de ejecución, no periodo fijo; señales compatibles, sin afirmar hardware. |

Procedimiento: cotejo de símbolos/unidades, hipótesis, límites y expresiones, cálculo independiente, comparación de SHA-256 con los 4/6 PNG aprobados y extremo del renderer. qa_post.py reproduce las verificaciones.
No recuperé documento de cátedra concreto de José para estas escenas. No se da por verificada concordancia exacta con la cátedra. No se fabricaron placas, no se hicieron ensayos físicos, ni se verificó control de motores ni se ejecutó ERC/DRC sobre un proyecto KiCad real. QA audiovisual pendiente, no publicación.
