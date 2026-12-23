# Auditoría final de corrección teórica — 23/12/2026

Se revisaron las 83 láminas de las 16 piezas, sus esquemas, ecuaciones, signos, dimensiones, condiciones de validez y ejemplos. Se ejecutaron pruebas matemáticas independientes además de los verificadores existentes y la comprobación visual de los resultados. No se afirma validación en prototipos físicos, aprobación del propietario ni garantía absoluta de ausencia de errores.

| Pieza | Controles y resultado |
| --- | --- |
| CS001 Filtros activos | 35 contrastes de respuesta compleja sobre mallas de frecuencia; además 300 contrastes nodales independientes y seis controles de normalización de Chebyshev con error máximo nodal 9,99×10⁻¹⁶. Pasa banda en cascada, rechazo en paralelo con sumador, orden 4/8 mediante células de 2º; no se modifica. |
| CS002 Operacionales | 160 contrastes nodales (máx. error relativo 1,00005×10⁻⁸), 4 signos de comparador y 6 controles de compensación de corriente de polarización en CC. Precisiones en láminas 2, 5 y 7. |
| CS003 Laplace | 20 evaluaciones numéricas de pares y propiedades (máximo error 9,18×10⁻¹⁶), 4 controles simbólicos del ejemplo diferencial y límites. Sin cambios. |
| CS004 Álgebra de bloques | 12 identidades simbólicas y ejemplo de lazo, polo −2 y ganancia estática 1. Sin cambios. |
| CS005 Modelos | Primer orden contrastado analíticamente y cuatro regímenes de segundo orden (error máximo 1,23×10⁻¹⁴); polos, ωd, tp, MO y aproximaciones declaradas de ts. Sin cambios. |
| CS006 PID/ZN | Métodos independientes; curva de reacción, tangente, Routh, polos, oscilación y ganancias/ conversiones exactas. Verificador existente PASS. Sin cambios. |
| CS007 PLC | 8/8 combinaciones LD/ST y tabla; 6 pasos de secuencia, prioridad de nivel alto. Sin cambios. |
| CS008 Compuertas | 24/24 resultados, NOT, complementos, universalidad NAND/NOR; símbolos IEC/contorno. Sin cambios. |
| CS009 RC/RL/RLC | 4 contrastes EDO, 4 curvas RLC, 3 casos de polos paralelo; 400 comprobaciones independientes de traza/determinante en modelos serie y paralelo. Precisión de condiciones del régimen final en lámina 6. |
| CS010 PWM | Período, frecuencia, duty y tres valores medios (1,25; 2,5; 3,75 V). Sin cambios. |
| CS011 Interfaces | UART 8N1/LSB y 960 bytes/s ideal; I²C y terminación/arbitraje CAN comprobados. Se completó flanco final de reloj SPI modo 0 (lámina 2). |
| CS012 Criptografía | Ejemplo DH modular y contraste de primitivas AES-GCM, RSA-OAEP, SHA/HMAC, firma Ed25519, HKDF con vectores; secreto distinto de clave derivada y autenticación. Sin cambios. |
| CS013 TCP/IP | Correspondencia funcional OSI/Internet, encapsulación 100→120→140→158 B, rutas, subredes y cabeceras mínimas. Sin cambios. |
| CS014 Activaciones | Derivadas numéricas independientes de 6 funciones en 6 puntos, 9 entradas del jacobiano softmax y normalización. Sin cambios. |
| CS015 BJT | 270 comprobaciones originales y 500 independientes por KCL (CE, CB, CC, ro finito, ganancia e impedancias). Se explicitó aproximación βac≈βdc en láminas 1 y 2. |
| CS016 FET | 216 comprobaciones originales y 400 independientes por KCL/Thévenin (incluida cascada JFET–BJT). Precisiones de región de validez, fuentes ideales y carga en láminas 1, 6 y 7. |

Resultado: 11 piezas sin cambios y 5 piezas con 10 láminas afinadas (73 PNG de las 16 piezas conservan exactamente su hash), no se cambió el número de páginas, orden editorial ni las arquitecturas solicitadas. Se mantienen límites explícitos de los modelos ideales. Los verificadores propios se ejecutaron; QA_control.py ahora comprueba el índice vigente sin sobrescribir evidencias. Las 83 imágenes se validaron contra sus manifiestos exactos. Queda el visto bueno visual de la versión vigente.

## Reproducibilidad
- python QA_control.py
- python qa_transistores_independiente.py
- Ejecutar los verificadores individuales según QA.md sobre copia de trabajo (algunos escriben informes).
- python validar_reserva.py
- python -m unittest -v test_reserva.py
