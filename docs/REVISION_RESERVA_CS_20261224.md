# Reserva de fichas: revisión de concordancia y reproducibilidad

24/12/2026, revisión previa a autonomía. Los recursos ya publicados no se modifican. Se cotejó la reserva con la auditoría de cátedra y los materiales/ejercicios identificados en ella; los alcances parciales se mantienen explícitos. Se regeneraron las diez fichas inalteradas en una copia separada, contrastando cada PNG con su manifiesto: **51/51 SHA-256 exactos**. No se cambió su aprobación histórica. CS010 v1.3 sustituye solamente la candidata PWM anterior y necesita OK explícito.

| Ficha | Placas exactas | Verificación |
|---|---:|---|
| CS006 PID/Nichols | 3 | Métodos 1 y 2; SciPy, tangencia, ganancias, Routh, raíces, conversiones. Ogata §8-2, tablas 8-1/8-2; material y ejemplo del propietario. |
| CS007 PLC | 3 | 8/8 transiciones LD/ST, prioridad del nivel máximo. IEC 61131-3, CODESYS, ejemplo aprobado. No se afirma correspondencia con examen. |
| CS008 Lógica | 3 | 24/24 valores, universalidad NAND/NOR; material de funciones lógicas unidad 2 p.6; hojas de datos TI. |
| CS009 RC/RL/RLC | 6 | 4 casos EDO (2,83e-12 error máx.), 4 RLC (1,53e-14), 3 polos paralelo; guías de transitorios y circuitos. |
| CS011 Interfaces | 4 | UART/RS-232 según material de comunicaciones; SPI/I²C/CAN extensiones técnicas, sin atribuirlas al examen. NXP UM10204, Microchip y CiA. |
| CS012 Criptografía | 4 | DH, AES-GCM, RSA-OAEP, SHA/HMAC, Ed25519, HKDF: pruebas ejecutadas PASS. Clase de criptografía y RFC/NIST. |
| CS013 TCP/IP | 4 | Capas/encapsulación y direccionamiento de ejemplo, RFC 1122/9293/768; preguntas de comunicaciones. |
| CS014 Activaciones | 4 | Diferencias finitas, softmax, Jacobiano; PyTorch y publicación GELU. Ampliación técnica, no cátedra confirmada. |
| CS015 BJT | 10 | Equivalentes, configuraciones y 270 verificaciones numéricas PASS; diapositivas pequeñas señales y ejercicios. |
| CS016 FET | 10 | Equivalentes, configuraciones, Thévenin y 216 verificaciones numéricas PASS; material de pequeña señal y ejercicios. |

Referencias adicionales reconsultadas: [RFC1122](https://www.rfc-editor.org/rfc/rfc1122.html), [RFC9293](https://www.rfc-editor.org/rfc/rfc9293.html), [NXP UM10204](https://www.nxp.com/docs/en/user-guide/UM10204.pdf), [CODESYS contacto](https://content.helpme-codesys.com/en/CODESYS%20Ladder/_ld_cmd_insert_contact.html), [TI SN74HC08](https://www.ti.com/product/SN74HC08), [TI SN74HC86](https://www.ti.com/product/SN74HC86), [PyTorch activaciones](https://docs.pytorch.org/cppdocs/api/nn/activation.html). Ver auditorías de cada pieza y [AUDITORIA_CATEDRA](../cheatsheets/AUDITORIA_CATEDRA.md). No confundir reproducibilidad y cálculos con experimento físico o validación de una planta.
