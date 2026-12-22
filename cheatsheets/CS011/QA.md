# CS011 – Interfaces UART, SPI, I²C y CAN (versión candidata 1)

**Estado:** original generada por código, QA técnico y visual de preentrega, pendiente de aprobación visual. Cuatro PNG 1080 × 1350 (4:5), orden 01 UART, 02 SPI, 03 I²C, 04 CAN.

## Fuentes primarias verificadas
- Microchip, [TB3156 UART on 8-bit PIC MCUs](https://www.microchip.com/content/dam/mchp/documents/OTH/ApplicationNotes/ApplicationNotes/TB3156-Univ-Asynchronous-Receiver-Transmitter-on-8bit-PIC-90003156A.pdf), configuración 8N1.
- Microchip, [UART Asynchronous Modes](https://onlinedocs.microchip.com/oxy/GUID-7313BBAE-5F7D-4CE1-8B2F-52F1DDC55DEF-en-US-21/GUID-F37FDF72-1D87-438A-A2F1-D70FD2AC07AC.html), datos LSB primero, inicio/parada; [Getting Started with USART](https://onlinedocs.microchip.com/oxy/GUID-78D70ED6-D060-4984-8F25-B119A2A89ABB-en-US-3/GUID-BA123D56-04C4-40CB-93D5-644DF3FD9C1D.html), cálculo baud/10 para 8N1 sin pausas.
- Microchip, [SPI Introduction](https://developerhelp.microchip.com/xwiki/bin/view/applications/SPI/): interfaz síncrona y dúplex completo; [SPI Peripheral](https://www.microchip.com/en-us/products/microcontrollers/8-bit-mcus/peripherals/communication-connectivity/spi), selección de periféricos.
- NXP, [UM10204 I2C-bus specification and user manual](https://www.nxp.com/docs/en/user-guide/UM10204.pdf), bus de drenador abierto, direccionamiento, START/STOP/ACK, pull-up y sincronismo. Contraste [AN10216-01 I2C manual](https://www.nxp.com/docs/en/application-note/AN10216.pdf), y [Microchip I2C peripherals](https://www.microchip.com/en-us/products/microcontrollers/8-bit-mcus/peripherals/communication-connectivity/i2c).
- CAN in Automation (CiA), [CAN HS transmission](https://www.can-cia.org/can-knowledge/can-hs-transmission), CAN_H/CAN_L diferencial y terminación de 120 Ω en ambos extremos; [CAN CC](https://www.can-cia.org/can-knowledge/can-cc), trama arbitraje e identificación, error; [physical layer options](https://www.can-cia.org/can-knowledge/physical-layer-options), transceptor e ISO 11898.

## Comprobaciones
- UART lógico punto a punto: TX de A a RX de B y viceversa, referencia común; no hay línea de reloj. 0xA5 produce b0..b7 = 1,0,1,0,0,1,0,1; inicio 0 y fin 1, 9600/(1+8+1) = 960 bytes/s sin pausas. Script comprueba inversión del orden de bits y tasa. Diferencia niveles UART de lógica local versus RS-232.
- SPI: SCLK/MOSI/CS_n del controlador al periférico, MISO en sentido inverso, GND. Ejemplo CPOL=0, CPHA=0: reloj parte bajo y las muestras ocurren en flancos ascendentes mientras MOSI está estable. CS activo bajo; el intercambio de bits es simultáneo. No se confunde selección de SPI con dirección de I²C; esquema simplificado de cuatro bits solo para ilustrar modo 0, no trama SPI universal.
- I²C: dos redes independientes SDA/SCL, cada una con Rp a VDD y tres nodos conectados. Cruces sin dot no unidos, GND común omitido de modo explícito. W=0, ACK es confirmación, START y STOP excepciones a estabilidad de datos con SCL alto. Direcciones 0x48/0x50 son ejemplos de 7 bits, no asignación universal. SCL/SDA no son push-pull en el bus I²C clásico.
- CAN HS: dos redes diferenciales, dos resistencias 120 Ω entre ellas solo en extremos; tres transceptores representados dentro de nodos. Cruce sin unión. Comparación calculada MSB primero de 0x120 = 00100100000 y 0x128 = 00100101000; misma clase de trama estándar, primera diferencia bit 3 desde LSB (índice 7 desde MSB), gana 0 dominante. Comprobación del código; no se generaliza cada tipo de arbitraje CAN ni se afirma direccionamiento de nodo.
- Inspección de las cuatro láminas a tamaño real y contacto, colores coherentes con señales, jerarquía y legibilidad; se corrigió posición del pull-up SCL y sus cruces, ajustada separación de borde y etiquetas. No se incluyen gráficos, marcas ni texto copiados de terceros.

## Reproducción
Desde `cheat-sheets-reserva/`: `python CS011/generar.py`. Esquemas didácticos; sin prueba de hardware. Ver `MANIFEST.json`.
