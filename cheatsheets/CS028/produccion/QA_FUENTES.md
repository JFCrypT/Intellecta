# CS028 v1.1 — revisión posterior a aprobación visual (28/12/2026)

**PASS teórico y numérico.** Fotogramas aprobados preservados; se coteja contenido de cada escena/lámina contra fuente primaria y ejemplo. La auditoría independiente previa se conserva en auditoria_previa.json.

| Escena/lámina | Fuente/ubicación | Dictamen y evidencia |
|---|---|---|
| 1 | [Arduino UNO R3](https://docs.arduino.cc/hardware/uno-rev3/); [Espressif ESP32-WROOM-32 v3.8](https://documentation.espressif.com/esp32-wroom-32_datasheet_en.pdf#page=2); [Raspberry Pi 5 Product Brief](https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-008348-DS-10-raspberry-pi-5-product-brief.pdf?disposition=inline#page=3) | PASS: Comparación exacta de boards, GPIO 5 V vs 3,3 V, NRND módulo histórico. |
| 2 | [Microchip ATmega328P, 7810D](https://ww1.microchip.com/downloads/en/DeviceDoc/Atmel-7810-Automotive-Microcontrollers-ATmega328P_Datasheet.pdf) §23; [Arduino Analog Input](https://docs.arduino.cc/tutorials/uno-rev3/AnalogInput) | PASS: N=10, Vref ideal 5 V, 4,8828125 mV por LSB; 512→2,50 V. |
| 3 | [Arduino attachInterrupt](https://docs.arduino.cc/language-reference/en/functions/external-interrupts/attachInterrupt); [avr-libc atomic](https://avrdudes.github.io/avr-libc/avr-libc-user-manual/group__util__atomic.html) | PASS: GPIO, ISR breve, copia atómica de contador volatile. Limitaciones host, no hardware. |
| 4 | [KiCad 9.0 Getting Started](https://docs.kicad.org/9.0/en/getting_started_in_kicad/getting_started_in_kicad.html) Tutorial 2–3 | PASS: Workflow esquemático→PCB; ERC/DRC y archivos de fabricación no equivalen a validar circuito. |

Procedimiento: cotejo de símbolos/unidades, hipótesis, límites y expresiones, cálculo independiente, comparación de SHA-256 con los 4/6 PNG aprobados y extremo del renderer. qa_post.py reproduce las verificaciones.
No recuperé documento de cátedra concreto de José para estas escenas. No se da por verificada concordancia exacta con la cátedra. No se fabricaron placas, no se hicieron ensayos físicos, ni se verificó control de motores ni se ejecutó ERC/DRC sobre un proyecto KiCad real. QA audiovisual pendiente, no publicación.
Cuatro láminas exactas; sin audio/música. Caption espejo en CAPTION.txt.
