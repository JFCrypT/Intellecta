# Revisión teórica y visual de los diez ciclos prioritarios — v1.1

28/12/2026, Argentina. El propietario autorizó corregir todo y presentar v1.1 a las 00:09 AR, **no autorizó producción de la tanda revisada todavía**.

Se resolvieron las 25 correcciones imprescindibles (21 materiales y 4 visuales) y los 44 matices del [dictamen v1.0](AUDITORIA_TEORICA_PRIORITARIOS_20261227.md). Se modificaron 76 de 208 imágenes: 25 correcciones, 43 matices y 8 ajustes adicionales de coherencia/claridad. El matiz EP074/06 se corrigió únicamente en el guion: se realiza una pausa de 100 ms además del tiempo de ejecución. Las 132 imágenes restantes mantienen sus bytes originales.

| Ciclo | Tema | Total | Corregidas | Idénticas |
|---:|---|---:|---:|---:|
| 1 | LLM por dentro | 22 | 5 | 17 |
| 2 | Sistemas embebidos | 22 | 9 | 13 |
| 3 | Agentes de IA | 22 | 10 | 12 |
| 4 | CAD, IA e impresión 3D | 22 | 4 | 18 |
| 5 | Semiconductores | 22 | 4 | 18 |
| 6 | Robótica matemática | 22 | 4 | 18 |
| 7 | Agentes de IA y RAG | 19 | 12 | 7 |
| 8 | Señales y osciloscopio | 19 | 10 | 9 |
| 9 | Autenticación y criptografía | 19 | 12 | 7 |
| 10 | Comunicaciones digitales | 19 | 6 | 13 |
| **Total** | | **208** | **76** | **132** |

## Pruebas y alcance
- LLM: tokenización ilustrativa reversible, ID correcto, softmax/atención y escalas, barras proporcionales al 100%, GPTQ 5 GPU vs 1 GPU, batch y longitud declarados; sin benchmark local.
- Embebidos: g++ C++17 host y 1024 casos de ADC, copia/overflow de contador; sin hardware o toolchain AVR. Esquema y PCB conceptuales, sin ERC/DRC físico.
- Agentes: schema exacto, 4 argumentos incorrectos rechazados; verificador de formas/tipos/valores no finitos, 10 informes y 6 entradas malformadas rechazados. Simulación determinista, no LLM.
- CAD: FreeCAD ejecutado con diámetro 8 y 10, sólidos y STL temporal, holguras nominales; sin impresión ni OrcaSlicer real. Semiconductores: Rayleigh y corriente/electrones en nMOS, DUV/EUV y BEOL con alcance explícito.
- Robótica: 250 configuraciones/500 ramas, error FK máximo 1,495e-16 m, Jacobiano 6,564e-11, trayectoria 100 muestras, 6,939e-17 m, mínimo det J 0,026816; sin dinámica/control real.
- RAG: ejemplos exactos de código, 300 vectores; cosenos 0,94868 / 0,31623 / 0, recall@2=1 y precisión@2=0,5. Corpus sintético, sin LLM/encoder real.
- Señales: 8000 muestras y período común 20 ms, fasores/Lissajous/pulsaciones correctos. Sonificación numérica sin audio final.
- Autenticación: Argon2id RFC 9106 vector conocido, contraseñas incorrectas rechazadas; WebAuthn UP obligatorio, UV cuando corresponda, BE/BS coherencia, rechazo de siete casos sintéticos; TLS RFC 9846 CertificateVerify firma contexto/hash y Finished HMAC; 16 pares ECDHE, no ceremonia ni handshake real.
- Comunicaciones: diagramas en paralelo, normalización Es=1 e igual Eb/N0 explícita, BER Monte Carlo 200.000 símbolos/punto reproducido y segunda prueba raíz 400.000 por punto; QPSK y 16-QAM Gray AWGN. Cotejo con resumen de estudio, no diapositivas originales.
- Controles raíz: 28 PASS independientes; 145/148 tests repositorio PASS, 3 omitidos. Verificación SHA-256 de 208/208 PNG y 10/10 manifiestos de ciclo, comparación RGB sin pérdida de los 208 fotogramas completos y 76 corregidos en los PDF.

## Integridad y estado
[Manifiesto global v1.1](MANIFIESTO_FOTOGRAMAS_PRIORITARIOS_v1.1.json): e3a5d36504af722d22d826d74f610627919c12d6942cad06ca7db9af4a216a91.
Paquete privado recuperable (sin medios en Git): 29173727 B, SHA-256 `1ed7b23bb6f1b45b577ce36aaecabe1d57ff45e40d2c75a3b8abe6a549a2d67c`. La matriz por escena conserva hash anterior, actual y resolución. La aprobación visual explícita sigue pendiente. Después de aprobación repetir cotejo de teoría/fuentes y QA por pieza; no publicar antes de PASS.

No hubo síntesis de voz, música, montaje, publicaciones ni archivo Drive definitivo. 54/134 cerradas, 40 prioritarias y 40 anteriores pendientes; no intercalar backlog antiguo ni GPU.

**28/12 00:40 AR:** José aprobó expresamente los diez ciclos revisados. [Registro de aprobación](APROBACION_VISUAL_PRIORITARIOS_20261228_v1.1.json). Se habilita producción autónoma por pieza con nueva comprobación teórica y QA; no repetir aprobación salvo corrección material.
