# Catálogo de videos e itinerario de producción

**VIGENTE 29/12/2026 23:33 AR:** C01 y C02 cerrados; 63 publicaciones por red (62 educativas), 139 archivos Drive privados verificados. José reordenó los 18 ciclos pendientes (54 videos + 18 fichas) de mayor a menor potencial visual en Manim, integrando los ocho prioritarios pendientes y diez originales. Robótica matemática comienza el 30/12 a las 09:00 AR con EP085; fecha objetivo 16/01/2027. Los videos nuevos (desde el siguiente, cualquiera sea su ID) usan Manim real; contenido publicado intacto, ningún refactor histórico. [Calendario](CALENDARIO_PUBLICACION.md).

**Plan:** 98 lugares de video (44 publicados, 54 pendientes; EP046 reemplazado por TinyML v1.1 aprobado al corte del [estado](ESTADO.md)), IDs estables. EP029 descartado temporalmente y fuera del total. Los demás IDs no se renumeran. La tabla contiene temática y enfoque; para versión, evidencia y publicación consultar el manifiesto y recibo por pieza.

**Ciclo GPU aprobado, pendiente según nuevo calendario:** EP067 CPU/GPU, EP068 CUDA Python, EP069 benchmark CPU/GPU, CS026. EP067 v1.0, EP068/EP069/CS026 v1.1 aprobados 27/12 17:07 AR; [auditoría teórica posterior PASS](REVISION_POST_APROBACION_GPU_20261227.md) con limitación GPU física. QA final pendiente. No usar anteriores.

## Orden vigente: potencial visual Manim desde 29/12 23:33 AR

El [plan prioritario histórico](PLAN_PRIORITARIO_20261227.md) conserva aprobaciones v1.1 y contenido; su orden anterior ha sido sustituido por el [calendario único vigente](CALENDARIO_PUBLICACION.md). Los 18 ciclos pendientes se ordenan desde Robótica matemática por potencial visual, sin perder piezas, con tres videos y ficha a las 09:00, 12:30, 18:30 y 21:30 AR. No alterar las versiones aprobadas.

## Itinerario anterior (historial cerrado y cola suspendida)

[Calendario de publicación escalonada y reserva](CALENDARIO_PUBLICACION.md), aprobado el 26/12/2026. Orden actualizado expresamente por José: ciclo de linealización después de FEM y antes de ICS; computación cuántica antes de ICS según actualización del 27/12 a las 01:14 AR. Desde 27/12 08:35 AR: EP063 dentro de cuántica, luego poscuántica y después ICS. El orden histórico se conserva como referencia, no gobierna el nuevo calendario; EP046 sustituido por TinyML, sin repetir ML-KEM.

Antes de los ciclos de esta tabla se publicaron EP001, EP021, EP032, EP030, EP035, EP036, EP014, EP013, EP037, EP012 y los CS ya archivados. Los ciclos posteriores son:

| Ciclo | Videos en orden | Cheat sheet | Estado |
|---:|---|---|---|
| 1 | EP041 Tensores: vectores, matrices y aplicaciones → EP008 Intercambio Diffie-Hellman → EP038 Algoritmo AES | CS005 | Cerrado |
| 2 | EP042 Modos de operación de cifrado por bloques → EP039 Transformada de Fourier y FFT → EP040 Euler vs. Runge–Kutta de cuarto orden | CS006 | Cerrado |
| 3 | EP009 PWM → EP019 IT vs. OT → EP020 Complejidad de OT | CS007 | Cerrado |
| 4 | EP022 SCADA → EP023 Infraestructuras críticas → EP024 IA y verificación formal | CS008 | Cerrado |
| 5 | EP051 Método de elementos finitos (FEM) → EP052 FEM estructural → EP053 FEM térmico en Python | CS021 | Ciclo FEM cerrado en ambas redes y Drive |
| 6 | EP057 Linealización mediante Taylor → EP058 Jacobianos y espacio de estados → EP059 Péndulo invertido: comparación local | CS023 | Ciclo cerrado en ambas redes y Drive; cuatro piezas publicadas |
| 7 | EP060 Bit vs qubit → EP061 Compuertas X, H y CNOT → EP062 Circuito de Bell y NumPy → EP063 Cuántica y criptografía | CS024 | Cerrado, 4 videos + CS024 publicados y verificados; QA final/post-teoría PASS |
| 7b | EP064 ML-KEM → EP065 ML-DSA → EP066 SLH-DSA | CS025 | Cerrado: EP064/065/066 y CS025 publicados en ambas redes y archivados, QA final/post-teoría PASS |
| 8 | EP025 ICS → EP026 Segmentación industrial → EP027 Protocolos industriales | CS009 | Cerrado: EP025 v3.1, EP026 v3.0, EP027 v3.1 y CS009 v3.1 publicados espejo y archivados; QA final y auditoría teórica posterior PASS. |
| 9 | EP028 Safety vs. Security → EP002 Circuitos RC, RL y RLC → EP003 Atractor de Lorenz | CS010 | En espera de turno |
| 9b (GPU suspendido) | EP067 CPU y GPU → EP068 CUDA Python → EP069 Benchmark CPU/GPU | CS026 | Aprobado visual y teóricamente; QA final pendiente |
| 10 | EP004 Filtro de Kalman → EP005 Muestreo y aliasing → EP006 Búsqueda binaria | CS011 | En espera de turno |
| 11 | EP007 Descenso por gradiente → EP010 Método de Newton → EP011 Transformada de Laplace | CS012 | En espera de turno |
| 12 | EP015 P vs. NP → EP016 Conjetura de Hodge → EP017 Yang–Mills y salto de masa | CS013 | En espera de turno |
| 13 | EP018 Conjetura de Poincaré → EP031 Filtros pasa bajos, pasa altos, pasa banda y rechaza banda → EP034 Álgebra de bloques y reducción de diagramas | CS014 | En espera de turno |
| 14 | EP033 Modelos de sistemas de primer y segundo orden → EP043 Bode y márgenes de estabilidad → EP044 BJT: modelos de pequeña señal | CS015 | En espera de turno |
| 15 | EP045 Transformada Z y control digital → EP046 TinyML: IA sin Internet en un ESP32-S3 → EP047 MOSFET: modelos de pequeña señal | CS016 | En espera de turno |
| 16 | EP048 Rectángulos vs trapecios → EP049 Regla de Simpson 1/3 → EP050 Integración digital en Arduino | CS020 | En espera de turno |
| 17 | EP054 Autovalores y autovectores: interpretación geométrica → EP055 Cálculo de autovalores y autovectores → EP056 Rotación de cónicas por autovectores | CS022 | En espera de turno |

## Temas de video

| ID | Área | Tema | Enfoque | Estado actual |
|---|---|---|---|---|
| [EP001](../episodes/EP001/) | Control | Péndulo invertido y PID | Simulación, fuerzas y ganancias con unidades | Publicado en ambas redes |
| [EP002](../episodes/EP002/) | Electrónica | Circuitos RC, RL y RLC | EDO, orden, estados, amortiguamiento | Fotogramas aprobados; producción final y QA pendientes |
| [EP003](../episodes/EP003/) | Matemáticas | Atractor de Lorenz | Trayectorias y sensibilidad a condiciones iniciales | Fotogramas aprobados; producción final y QA pendientes |
| [EP004](../episodes/EP004/) | Control | Filtro de Kalman | Estimación con mediciones ruidosas | Fotogramas aprobados; producción final y QA pendientes |
| [EP005](../episodes/EP005/) | Comunicaciones | Muestreo y aliasing | Señales y frecuencia de muestreo | Fotogramas aprobados; producción final y QA pendientes |
| [EP006](../episodes/EP006/) | Informática | Búsqueda binaria | División de intervalo ordenado | Fotogramas aprobados; producción final y QA pendientes |
| [EP007](../episodes/EP007/) | IA | Descenso por gradiente | Superficie de pérdida | Fotogramas aprobados; producción final y QA pendientes |
| [EP008](../episodes/EP008/) | Criptografía | Intercambio Diffie-Hellman | Exponenciación modular didáctica | Publicado en ambas redes |
| [EP009](../episodes/EP009/) | Sistemas embebidos | PWM | Ciclo de trabajo | Publicado en ambas redes |
| [EP010](../episodes/EP010/) | Matemáticas | Método de Newton | Aproximación iterativa de raíz | Fotogramas aprobados; producción final y QA pendientes |
| [EP011](../episodes/EP011/) | Matemáticas / control | Transformada de Laplace | Definición, EDO a álgebra, plano s y frecuencia | Fotogramas aprobados; producción final y QA pendientes |
| [EP012](../episodes/EP012/) | Matemáticas | Birch y Swinnerton-Dyer | Curvas 32.a3 y 37.a1, rango, conteo modular, función L, anuncio y verificación formal | Publicado en ambas redes |
| [EP013](../episodes/EP013/) | Matemáticas | Hipótesis de Riemann | Primos, ζ, recta crítica, estimación de primos y anuncio Alpöge/Claude | Publicado en ambas redes |
| [EP014](../episodes/EP014/) | Matemáticas | Navier–Stokes | Ecuación, viscosidad, energía, alternativas C/D y avance de 2026 | Publicado en ambas redes |
| [EP015](../episodes/EP015/) | Matemáticas | P vs. NP | Búsqueda frente a verificación | Fotogramas aprobados; producción final y QA pendientes |
| [EP016](../episodes/EP016/) | Matemáticas | Conjetura de Hodge | Ciclos y clases de cohomología | Fotogramas aprobados; producción final y QA pendientes |
| [EP017](../episodes/EP017/) | Matemáticas | Yang–Mills y salto de masa | Campos y espectro de energías | Fotogramas aprobados; producción final y QA pendientes |
| [EP018](../episodes/EP018/) | Matemáticas | Conjetura de Poincaré | Lazos y geometría de variedades | Fotogramas aprobados; producción final y QA pendientes |
| [EP019](../episodes/EP019/) | Ciberseguridad industrial | IT vs. OT | Oficina frente a planta industrial | Publicado en ambas redes |
| [EP020](../episodes/EP020/) | Ciberseguridad industrial | Complejidad de OT | Disponibilidad, seguridad física y legado | Publicado en ambas redes |
| [EP021](../episodes/EP021/) | Automatización / OT | PLC: qué es y cómo se programa | E/S, ciclo, Ladder y ST con tanque automático | Publicado en ambas redes |
| [EP022](../episodes/EP022/) | Ciberseguridad industrial | SCADA | Supervisión, alarmas, tendencias y consignas | Publicado en ambas redes |
| [EP023](../episodes/EP023/) | Ciberseguridad industrial | Infraestructuras críticas | Servicios esenciales y dependencias | Publicado en ambas redes |
| [EP024](../episodes/EP024/) | IA / matemáticas | IA y verificación formal | Enunciado, prueba, kernel y revisión | Publicado en ambas redes |
| [EP025](../episodes/EP025/) | Ciberseguridad industrial | ICS | PLC, RTU, DCS, HMI, SCADA y proceso | v3.1 QA final y teoría posterior PASS; cerrado |
| [EP026](../episodes/EP026/) | Ciberseguridad industrial | Segmentación industrial | Zonas, conductos y DMZ | v3.0 publicado espejo y Drive, QA final/post-teoría PASS |
| [EP027](../episodes/EP027/) | Ciberseguridad industrial | Protocolos industriales | Modbus y OPC UA | v3.1 publicado espejo y Drive, QA final/post-teoría PASS |
| [EP028](../episodes/EP028/) | Ciberseguridad industrial | Safety vs. Security | Riesgos accidentales y deliberados | Fotogramas aprobados; producción final y QA pendientes |
| [EP029](../episodes/EP029/) | Automatización / control | PID en PLC | Horno industrial simulado: mismo bloque PID integrado, con permiso por contactos y bobina en LD y condición IF equivalente en ST | Descartado temporalmente |
| [EP030](../episodes/EP030/) | Control | Métodos de Ziegler–Nichols para la sintonización de PID | Dos métodos según Ogata, con ejemplos independientes: curva en S y tangente; lazo P (Ki=Kd=0), oscilación sostenida, Ku y Tu, cálculo posterior de ganancias PID. | Publicado en ambas redes |
| [EP031](../episodes/EP031/) | Electrónica | Filtros pasa bajos, pasa altos, pasa banda y rechaza banda | Comparar bandas de paso y rechazo y respuestas en frecuencia; ejemplos por validar al producir. | Fotogramas aprobados; producción final y QA pendientes |
| [EP032](../episodes/EP032/) | Automatización / control | El mismo tanque en Ladder y ST, sin PID | Programar contactos, ramas, memoria y salida; ST equivalente del tanque de EP021 | Publicado en ambas redes |
| [EP033](../episodes/EP033/) | Control | Modelos de sistemas de primer y segundo orden | Funciones de transferencia canónicas, términos de la ecuación característica, polos, K, τ, ωn, ζ, ωd y respuestas; vínculo con CS005 | Fotogramas aprobados; producción final y QA pendientes |
| [EP034](../episodes/EP034/) | Control | Álgebra de bloques y reducción de diagramas | Serie, paralelo, lazos con signos, mover sumadores y puntos de toma, ejemplo de reducción paso a paso; vínculo CS004 | Fotogramas aprobados; producción final y QA pendientes |
| [EP035](../episodes/EP035/) | Matemáticas / física | El problema de los tres cuerpos | Integración Newton, sensibilidad a condiciones iniciales, órbita en ocho, hook/rehook | Publicado en ambas redes |
| [EP036](../episodes/EP036/) | Matemáticas / control | Convolución | Integral, método gráfico, pulsos, RC y suma discreta | Publicado en ambas redes |
| [EP037](../episodes/EP037/) | Informática / matemáticas | Complejidad computacional | Tiempo y espacio, O/Ω/Θ, mejor/promedio/peor caso, crecimiento constante, logarítmico, lineal, n log n, cuadrático, cúbico, exponencial y factorial; código, conteos y curvas | Publicado en ambas redes |
| [EP038](../episodes/EP038/) | Criptografía | Algoritmo AES | Estructura de bloque, clave, rondas y transformaciones; vector oficial de prueba; distinguir AES de sus modos de operación | Publicado en ambas redes |
| [EP039](../episodes/EP039/) | Matemáticas / procesamiento de señales | Transformada de Fourier y FFT | Señal compuesta, espectro, DFT, algoritmo Cooley–Tukey y conteos | Publicado en ambas redes |
| [EP040](../episodes/EP040/) | Matemáticas / cálculo numérico | Euler vs. Runge–Kutta de cuarto orden | Misma EDO, solución exacta y aproximaciones, error frente al paso | Publicado en ambas redes |
| [EP041](../episodes/EP041/) | Matemáticas / física / informática | Tensores: vectores, matrices y aplicaciones | Escalares, orden, dimensiones, índices, transformación de base, producto exterior y contracción; ejemplos ejecutables NumPy y GNU Octave | Publicado en ambas redes |
| [EP042](../episodes/EP042/) | Criptografía | Modos de operación de cifrado por bloques | ECB, CBC, CFB, OFB, CTR, GCM; encadenamiento, XOR, IV/nonce, contador, patrones, autenticación, requisitos de uso | Publicado en ambas redes |
| [EP043](../episodes/EP043/) | Control | Bode y márgenes de estabilidad | Frecuencia, ganancia y fase, cruce, márgenes, ejemplo con respuesta dinámica | Fotogramas aprobados; producción final y QA pendientes |
| [EP044](../episodes/EP044/) | Electrónica | BJT: modelos de pequeña señal | Polarización DC, punto Q, equivalente incremental, emisor/base/colector común, parámetros; ejemplos complementarios a CS015 | Fotogramas aprobados; producción final y QA pendientes |
| [EP045](../episodes/EP045/) | Control / matemática | Transformada Z y control digital | Señales discretas, dominio z, polos y ejemplo de sistema muestreado | Fotogramas aprobados; producción final y QA pendientes |
| [EP046](../episodes/EP046/produccion/tinyml_v1_1/) | IA embebida | TinyML: IA sin Internet en un ESP32-S3 | IMU externa conceptual, RMS, entrenamiento sintético, cuantización INT8, C++ y límites | v1.1 aprobada 28/12 11:46 AR; auditoría posterior PASS, QA final pendiente; turno 15/01 12:30 |
| [EP047](../episodes/EP047/) | Electrónica | MOSFET: modelos de pequeña señal | Punto Q, modelo incremental Norton/Thévenin, fuente/puerta/drenador común y parámetros; complemento a CS016 | Fotogramas aprobados; producción final y QA pendientes |
| [EP048](../episodes/EP048/) | Cálculo numérico | Rectángulos vs trapecios | Misma función, paso y valor exacto; áreas, error simple/compuesto y costo | Fotogramas aprobados; producción final y QA pendientes |
| [EP049](../episodes/EP049/) | Cálculo numérico | Regla de Simpson 1/3 | Interpolación cuadrática, pesos 1-4-1, n par/equidistante, comparación de precisión | Fotogramas aprobados; producción final y QA pendientes |
| [EP050](../episodes/EP050/) | Control / embebidos | Integración digital en Arduino | Implementar rectángulo y trapecio sobre muestras del término integral PID; valor previo, paso, error, costo y unidades, material de cátedra | Fotogramas aprobados; producción final y QA pendientes |
| [EP051](FEM_CICLO_20261225.md) | Cálculo numérico | Método de elementos finitos (FEM) | Poisson 1D, forma débil, interpolación P1, ensamblaje y condiciones de contorno | Publicado en ambas redes |
| [EP052](../episodes/EP052/produccion/QA_FINAL_EP052.md) | Ingeniería / mecánica | FEM estructural | Barra escalonada de dos elementos, rigidez, desplazamiento, tensión y reacción | Publicado en ambas redes |
| [EP053](../episodes/EP053/produccion/QA_FINAL_EP053.md) | Ingeniería / cálculo numérico | FEM térmico en Python | Poisson térmico estacionario, implementación NumPy, refinamiento y error | Publicado en ambas redes |
| [EP054](AUTOVALORES_CICLO_20261225.md) | Álgebra lineal | Autovalores y autovectores: interpretación geométrica | Imagen del círculo por A, direcciones propias, signos y normalización, rotación 90° | Fotogramas aprobados; producción final y QA pendientes |
| [EP055](AUTOVALORES_CICLO_20261225.md) | Álgebra lineal | Cálculo de autovalores y autovectores | Ecuación característica, sistemas homogéneos, diagonalización, ejemplo repetido, NumPy y Octave | Fotogramas aprobados; producción final y QA pendientes |
| [EP056](AUTOVALORES_CICLO_20261225.md) | Geometría analítica | Rotación de cónicas por autovectores | Formas cuadráticas, eliminación de xy, elipse, hipérbola y parábola; gráficos comparados | Fotogramas aprobados; producción final y QA pendientes |
| [EP057](../episodes/EP057/) | Control | Linealización mediante Taylor | Punto de operación, recta tangente y error | v1.1 ampliada, 67,47 s, QA final PASS, publicado en ambas redes; breve retirado |
| [EP058](../episodes/EP058/) | Control | Jacobianos y espacio de estados | A, B, C, D, ejemplo de dos estados | QA final PASS, 76,33 s, publicado en ambas redes |
| [EP059](../episodes/EP059/) | Control | Péndulo invertido: modelo local | Pivote fijo, seno, comparación de modelos y estabilidad | QA final PASS, 74,07 s, publicado en ambas redes |
| [EP060](../episodes/EP060/) | Computación cuántica | Bit vs qubit | Amplitudes complejas, superposición y Born | v1.3 publicado y archivado, QA final y posterior PASS |
| [EP061](../episodes/EP061/) | Computación cuántica | Compuertas X, H y CNOT | Matrices unitarias y orden temporal | v1.2 cerrado, [publicación](../episodes/EP061/PUBLICACION.json) |
| [EP062](../episodes/EP062/) | Computación cuántica | Circuito de Bell y NumPy | H⊗I, CNOT, no separabilidad y medición | v1.2 cerrado, [publicación](../episodes/EP062/PUBLICACION.json) |
| [EP063](../episodes/EP063/) | Computación cuántica / criptografía | Impacto de computación cuántica | Shor, Grover, RSA/DH/ECC, recursos, transición PQC | v1.0 cerrado, [publicación](../episodes/EP063/PUBLICACION.json) |
| [EP064](../episodes/EP064/) | Criptografía poscuántica | ML-KEM | Module-LWE, KeyGen/Encaps/Decaps, KDF/AEAD | v1.1 cerrado, teoría posterior PASS, [publicación](../episodes/EP064/PUBLICACION.json) |
| [EP065](../episodes/EP065/) | Criptografía poscuántica | ML-DSA | Module-LWE/Module-SIS, firma y verificación | v1.1, teoría posterior y QA final PASS, cerrado |
| [EP066](../episodes/EP066/) | Criptografía poscuántica | SLH-DSA | Merkle, FORS, WOTS+, XMSS e hipertree | v1.1, teoría posterior y QA final PASS, cerrado |
| [EP067](../episodes/EP067/) | Computación paralela | CPU y GPU | Hilos, bloques, grilla, SM, warp, RAM/VRAM | v1.0 aprobado, teoría posterior PASS, QA final pendiente |
| [EP068](../episodes/EP068/) | Computación paralela | CUDA con Python | CuPy, Numba-CUDA, transferencia y kernel suma vectorial | v1.1 aprobado, teoría posterior PASS, QA final pendiente |
| [EP069](../episodes/EP069/) | Computación paralela | Benchmark CPU y GPU | Producto matricial, sincronización, medidas externas y código reproducible | v1.1 aprobado, teoría posterior PASS con limitación GPU física, QA final pendiente |

| EP070 | IA | Tokens y embeddings | Ciclo prioritario 1; Tokenización, predicción de tokens, atención y memoria de pesos | v1.1 ajuste 89,5 s QA PASS; publicado espejo y archivado; cerrado |
| EP071 | IA | Transformer y atención Q/K/V | Ciclo prioritario 1; Tokenización, predicción de tokens, atención y memoria de pesos | v1.1 QA teórica y final PASS; publicado espejo y archivado; cerrado |
| EP072 | IA | Cuantización e inferencia | Ciclo prioritario 1; cuantización, error y benchmark GPTQ publicado | [Publicado y verificado 28/12](../episodes/EP072/PUBLICACION.json); QA final PASS, música existente CC0 |
| EP073 | Electrónica / embebidos | Arduino vs. ESP32 vs. Raspberry Pi | Ciclo prioritario 2; MCU/SBC, periféricos, ADC, código y flujo PCB | [EP073 público 29/12 y Drive verificado](../episodes/EP073/PUBLICACION.json); QA final PASS; excepción de portada aceptada, cerrado |
| EP074 | Electrónica / embebidos | ADC, GPIO e interrupciones | Ciclo prioritario 2; MCU/SBC, periféricos, ADC, código y flujo PCB | [EP074 público 29/12, Drive exacto](../episodes/EP074/PUBLICACION.json); QA PASS, cerrado con cotejo Studio autorizado |
| EP075 | Electrónica / embebidos | Diseño PCB en KiCad | Ciclo prioritario 2; MCU/SBC, periféricos, ADC, código y flujo PCB | v1.1 publicada y verificada en espejo; QA final PASS, Drive exacto |
| EP076 | IA | LLM vs. agente | Ciclo prioritario 3; Objetivos, estado, llamadas, coordinación y evaluación | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP077 | IA | Herramientas y ejecución | Ciclo prioritario 3; Objetivos, estado, llamadas, coordinación y evaluación | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP078 | IA | Agentes cooperativos y verificación | Ciclo prioritario 3; Objetivos, estado, llamadas, coordinación y evaluación | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP079 | Diseño / fabricación digital | FreeCAD y diseño paramétrico asistido por IA | Ciclo prioritario 4; Modelado, slicing, tolerancias y QA | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP080 | Diseño / fabricación digital | Slicing en OrcaSlicer | Ciclo prioritario 4; Modelado, slicing, tolerancias y QA | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP081 | Diseño / fabricación digital | Impresión, ajuste y tolerancias | Ciclo prioritario 4; Modelado, slicing, tolerancias y QA | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP082 | Electrónica | Silicio, oblea y fabricación | Ciclo prioritario 5; Proceso, escalas, resolución y estructuras | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP083 | Electrónica | Litografía DUV/EUV | Ciclo prioritario 5; Proceso, escalas, resolución y estructuras | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP084 | Electrónica | MOSFET planar, FinFET y GAAFET | Ciclo prioritario 5; Proceso, escalas, resolución y estructuras | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP085 | Control / robótica educativa | Cinemática directa | Ciclo prioritario 6; Transformaciones, cinemática y Jacobiano | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP086 | Control / robótica educativa | Cinemática inversa | Ciclo prioritario 6; Transformaciones, cinemática y Jacobiano | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP087 | Control / robótica educativa | Jacobiano y singularidades | Ciclo prioritario 6; Transformaciones, cinemática y Jacobiano | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP088 | IA | Fragmentación, embeddings e indexación | Ciclo prioritario 7; Pipeline, recuperación, citas y evaluación | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP089 | IA | Recuperación vectorial y similitud coseno | Ciclo prioritario 7; Pipeline, recuperación, citas y evaluación | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP090 | IA | Agente RAG con fuentes y evaluación | Ciclo prioritario 7; Pipeline, recuperación, citas y evaluación | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP091 | Matemática / señales | Complejos, Euler y fasores | Ciclo prioritario 8; Fasores, Lissajous y relaciones de frecuencia | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP092 | Matemática / señales | Figuras de Lissajous | Ciclo prioritario 8; Fasores, Lissajous y relaciones de frecuencia | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP093 | Matemática / señales | Pulsaciones y sonificación de sensores | Ciclo prioritario 8; Fasores, Lissajous y relaciones de frecuencia | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP094 | Criptografía / seguridad | Hashing, salt y Argon2id | Ciclo prioritario 9; Contraseñas, autenticación, certificados y handshake | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP095 | Criptografía / seguridad | Passkeys y WebAuthn | Ciclo prioritario 9; Contraseñas, autenticación, certificados y handshake | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP096 | Criptografía / seguridad | PKI, X.509 y TLS 1.3 | Ciclo prioritario 9; Contraseñas, autenticación, certificados y handshake | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP097 | Telecomunicaciones | ASK, FSK y PSK | Ciclo prioritario 10; Modulación, constelaciones, bits/símbolo y errores | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP098 | Telecomunicaciones | QPSK y 16-QAM | Ciclo prioritario 10; Modulación, constelaciones, bits/símbolo y errores | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |
| EP099 | Telecomunicaciones | BER: simulación con ruido | Ciclo prioritario 10; Modulación, constelaciones, bits/símbolo y errores | v1.1 aprobada; QA teórica PASS, runtime listo; QA audiovisual pendiente |

Los ciclos v3.0, FEM v1.0, autovalores/cónicas v1.1 y linealización v1.0 se producen en su turno con QA final. Para modificaciones materiales de la versión aprobada, volver a presentar fotogramas. [Catálogo gráfico](CATALOGO_CHEATSHEETS.md), [publicaciones](PUBLICACIONES.md), [estado](ESTADO.md). No usar secuencias antiguas de la bitácora como cola.

## Ampliación Robótica matemática II (31/12/2026)
| ID | Área | Nombre | Estado |
|---|---|---|---|
| EP154 | Robótica | Rotaciones 3D y sistemas de referencia | Planificado; QA y aprobación pendientes |
| EP155 | Robótica | Matrices de rotación y ángulos de Euler: bloqueo de cardán | Planificado; QA y aprobación pendientes |
| EP156 | Robótica | Cuaterniones unitarios y composición de rotaciones | Planificado; QA y aprobación pendientes |
