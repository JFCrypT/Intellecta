# Preproducción de los diez ciclos prioritarios – v1.0

27/12/2026, 23:28 AR. **Pendiente aprobación visual conjunta expresa.** Los diez PDF se entregaron al propietario, 208 PNG (168 fotogramas videos, 40 láminas), 40 piezas. NO sintetizar voz, música ni montar antes de aprobación. Después de ella, auditoría teórica consciente por escena/placa, fuentes primarias y material de estudio aplicable, pruebas independientes y QA final. Si hay corrección material, nueva aprobación de esa revisión. Conservar orden absoluto hasta cierre CS036.

[Manifiesto SHA-256 por archivo](MANIFIESTO_FOTOGRAMAS_PRIORITARIOS_v1.0.json). Los PNG 1080×1920 (videos) y 1080×1350 (fichas) y fuentes/guiones/renderers están en paquete privado recuperable, no Git. Verificación de los 208 PNG al manifest de cada ciclo, extracción de imagen PDF pixel-idéntica, y segunda verificación de PDF materializado 208/208. ZIP original 27.435.443 B, SHA-256 `3fb4c0cc62eb085c7bde78dcf0cfa4bd1277b372e64701bf544fb171384f2195`; roundtrip byte a byte. PDF guardado puede incorporar metadatos; píxeles exactos verificados. Manifiesto global del ZIP SHA-256 `03135f45c4e179ed8651fe42f9ac1f94141b22103d2bb0313464fd215dae8a43`. Ubicación privada en checkpoint operativo, no incluir IDs privados en Git.

| Ciclo | EP / CS | PNG | SHA-256 manifiesto de ciclo |
|---:|---|---:|---|
| 1 | EP70–72 / CS27 | 22 | `274660b8673100f04820231ee0c97389b3a669ef631d70f989177a4402170a26` |
| 2 | EP73–75 / CS28 | 22 | `1f3b98ce11943d645e09ecef8a309815d6f591f487dc2c555c8544b6fd76d4e0` |
| 3 | EP76–78 / CS29 | 22 | `cee2007792ae969012c31ed3c57ce9bb40523382a0fa03ab699f7a357820bae3` |
| 4 | EP79–81 / CS30 | 22 | `55f9c2c59bd20705278b8d210c926484d07b41bec3e8b3caa7456f0312c0275c` |
| 5 | EP82–84 / CS31 | 22 | `1b54970a34d611bbd263684e2959608d98a93dcb3481f4872505655bde557cf7` |
| 6 | EP85–87 / CS32 | 22 | `8aecc3d706a46cc30a674a4662ecbb60d31744a3667ca439ee8b0bf61bff942e` |
| 7 | EP88–90 / CS33 | 19 | `246f0300546e12cd40c335e7f7bc49c370f232e818817a98c4597f886c3a3363` |
| 8 | EP91–93 / CS34 | 19 | `05ca332339940fd8ed39eb194cb1b7de9d6f034d50f1975b0a8da16d65773083` |
| 9 | EP94–96 / CS35 | 19 | `32524cada501c553cfb762b2ef974ccf880be87651fe7bd29813b73cfc1c1f76` |
| 10 | EP97–99 / CS36 | 19 | `d95160bb97d26f79c0b3c87e99a42536041184bf017ae1e38227a0f160ead128` |

**Auditoría consciente previa posterior a la entrega (23:54 AR): [dictamen completo](AUDITORIA_TEORICA_PRIORITARIOS_20261227.md).** No recomendar v1.0, preservar originales y esperar corrección/aprobación expresa. QA inicial no equivale al dictamen.

## Validación previa y límites
- LLM: cálculos NumPy de softmax y atención, error de cuantización y memoria nominal; rendimiento GPTQ atribuido a paper, no benchmark propio.
- Embebidos: ADC/ISR host C++ 1024 casos PASS, sin compilación AVR o medición física; PCB conceptual, no ERC/DRC efectuado.
- Agentes: simulación determinista reproducible de herramientas y coordinación/verificador. RAG diferenciado, pequeño corpus sintético, coseno, recuperación y evaluación.
- CAD: FreeCAD 1.0 modelo válido y STL ejecutados; tolerancias y capas calculadas, no impresión física ni ejecución OrcaSlicer.
- Semiconductores: cálculo de CD de Rayleigh con ejemplos DUV/EUV y High-NA; no equiparar con nodo comercial.
- Robótica: brazo 2R educativo, 250 configuraciones/500 ramas IK, Jacobiano contra diferencias centrales, trayectoria civil de 100 puntos.
- Señales: Euler, relaciones Lissajous, identidad de pulsaciones, sonificación numérica.
- Criptografía: Argon2id verificación/rechazo; primitivas ECDSA y ECDHE locales, no autenticador real ni handshake. RFC 9846 (julio 2026) reemplazó RFC 8446; cotejar estándar vigente antes de publicación.
- Comunicaciones: Monte Carlo QPSK/16-QAM Gray AWGN, 200.000 símbolos/punto a igual E_b/N_0; contraste contra BER teórica y resumen de Sistemas de Comunicaciones I del propietario, no diapositivas originales.

No se afirma auditoría posterior ni QA audiovisual. No se produjo voz, sonido o video final, no se publicó, no se archivó en Drive definitivo. 54/134 piezas cerradas; 40 prioritarias nuevas y 40 anteriores pendientes. Reserva publicable 0/8.

**28/12 00:09 AR:** José autorizó corregir todas las observaciones. [Revisión v1.1](REVISION_PRIORITARIOS_20261228_v1.1.md), 76 imágenes corregidas, 132 originales inmutables, 69 observaciones resueltas; aprobación visual de v1.1 pendiente. No producir ni publicar.

**28/12 00:40 AR:** [Aprobación de v1.1](APROBACION_VISUAL_PRIORITARIOS_20261228_v1.1.json), no v1.0. Se habilita la producción autónoma de los 40 prioritarios.
