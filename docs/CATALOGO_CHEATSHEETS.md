# Catálogo de cheat sheets de Intellecta

Decisión del propietario, 22/12/2026 16:02 AR: incorporar imágenes educativas tipo cheat sheet, en ciclo de tres videos y una pieza gráfica, además del catálogo de episodios. Referencia de formato: [Electrical with Upendra, guía de amplificadores operacionales](https://www.instagram.com/p/Dg9dYP4hB12/) (publicación del 14/12/2026, vista el 22/12). Usar la idea de lámina de consulta por bloques (diagrama, fórmula, propiedad, uso), no copiar arte, circuitos ni diseño de terceros: comprobar cada conexión, hipótesis y ecuación de forma independiente.

## Ritmo y flujo

- Tres videos finales publicados en las redes autorizadas, una lámina; repetir. EP030 se cerró y verificó en ambas redes el 22/12/2026, 17:17 AR. Transición: preparar ahora la reserva gráfica; publicar la primera lámina CS001 tras su aprobación expresa y después reiniciar contador de tres videos. No alterar el orden de episodios. Excepción gráfica explícita del propietario 16:08 AR: después de terminar y publicar EP030, producir y respaldar todas las láminas candidatas del catálogo (actualmente CS001–CS016) (con QA científico y visual independiente), mostrarlas para aprobación privada en tandas manejables o una presentación inequívoca por ID y versión, y mantener las aprobadas en reserva. No iniciar este lote antes de cerrar EP030. La reserva no es autorización para publicar todas juntas: publicar una sola lámina después de cada tres videos, empezando CS001 tras la transición de EP030. Las no aprobadas se corrigen y se muestran otra vez; no saltar el orden sin decisión del propietario. No pedir otra aprobación rutinaria de la pieza aprobada cuando llegue su turno, salvo cambios materiales. El lote gráfico no habilita producir varios videos simultáneamente.
- El primer cheat sheet y cada versión visual nueva se presentan privadamente al propietario antes de publicación; luego QA técnico, diseño, legibilidad, originalidad, derechos, etiquetado cuando corresponda y publicación autónoma en Instagram y TikTok (imagen/foto, no simular un video ni dar por verificado un envío no confirmado). Verificar modalidad, relación de aspecto y límites reales de la integración gratuita; si una publicación o formato falla, registrar el impedimento e investigar alternativa oficial. No duplicar.
- Conservar la paleta y marca de Intellecta, jerarquía, lectura móvil, poco texto y fórmulas nítidas. Una sola lámina legible o carrusel original de un tema cuando haga falta (cuenta como una pieza), con fuentes documentadas. Generar diagramas vectoriales/calculados; no confiar a generación de imágenes la exactitud de esquemas o fórmulas. Distinguir fórmulas de rótulos y resultados de código. QA de cada bloque antes de publicación.
- IDs CS001, CS002... independientes de los EPxxx. No cuentan para los 29 videos ni para la entrega de ZIP de cada cinco videos. Versionar código, fuentes y metadatos; conservar PNG originales/finales en respaldo privado y entregar por separado cuando se aprueben, no subir productos gráficos de las piezas a GitHub. Medir guardados/alcance o vistas, compartidos y conversión según datos reales; no comparar directamente retención de video e imagen.
- El tipo de contenido y cadencia nueva no autoriza servicios pagos, ni cambia requisitos de rigor, autonomía o estrategia de crecimiento.

## Orden vigente confirmado por el propietario, 22/12/2026 16:05–16:06 AR

**Reserva candidata v1.0 histórica:** 14 IDs, 53 PNG presentados a las 17:27 AR, sin aprobación. A las 19:54 AR el propietario pidió revisión integral; la v1 quedó sustituida por la primera revisión (16 IDs, 74 láminas), vigente hasta la corrección de las 23:44 AR; segunda revisión contiene 83 láminas. No hay aprobación visual ni publicación. Los generadores y manifiestos están en [cheatsheets/](../cheatsheets/README.md); los medios permanecen en respaldo privado. CS001 v3 tiene 10 páginas; no publicar hasta aprobación expresa de la versión revisada.

| ID | Tema | Contenido de referencia |
| --- | --- | --- |
| CS001 | Filtros activos paso a paso | Primer, segundo, cuarto y octavo orden; pasa bajos, pasa altos, pasa banda, rechaza banda; intuición de capacitores, esquemáticos, cascadas, Butterworth vs. Chebyshev I. |
| CS002 | Amplificadores operacionales | Configuraciones principales, esquema, ganancia/salida y aplicación; hipótesis ideal y alimentación/saturación. |
| CS003 | Tabla de transformadas de Laplace | Tabla clásica de funciones elementales y pares; propiedades, condiciones y unidades donde correspondan. |
| CS004 | Álgebra de bloques | Bloques serie y paralelo, realimentación negativa y positiva, reducción de diagramas, desplazamiento de sumadores y puntos de toma respetando equivalencias. |
| CS005 | Sistemas de primer y segundo orden | Modelos canónicos, ecuación característica y polos, constante de tiempo, frecuencia natural, frecuencia amortiguada, coeficiente de amortiguamiento y respuestas al escalón. |
| CS006 | PID y Ziegler–Nichols | Forma ideal/paralela; dos procedimientos, reglas separadas, unidades y límites. |
| CS007 | PLC: Ladder y ST | Contactos NO/NC, bobina, memoria, lógica booleana y equivalencias de ejemplo. |
| CS008 | Compuertas lógicas | Símbolo, expresión, tabla de verdad y operación: AND, OR, XOR, NOT y complementarias. |
| CS009 | Circuitos RC, RL y RLC | Ecuaciones, constantes de tiempo, respuesta temporal y criterios de amortiguamiento. |
| CS010 | PWM | Período, frecuencia, duty cycle, valor medio en señal ideal; limitaciones. |
| CS011 | UART, SPI, I²C y CAN | Señales, topología, sincronismo, diferencias y ejemplos. |
| CS012 | Criptografía | Simétrica, asimétrica, intercambio de claves: objetivos, primitivas y usos; no equivalencias engañosas. |
| CS013 | TCP/IP | Capas, protocolos, unidades de datos y recorrido de una comunicación. |
| CS014 | Activaciones en redes neuronales | Sigmoide, tanh, ReLU y otras: expresión, gráfica, derivada y aplicaciones típicas. |
| CS015 | Modelo de pequeña señal BJT | Configuraciones y variantes estudiadas en Electrónica I; fuentes del examen y recuperatorio. Candidata de 10 láminas, QA verificado, pendiente aprobación visual. |
| CS016 | Modelo de pequeña señal MOSFET | Configuraciones y variantes estudiadas en Electrónica I; fuentes del examen y recuperatorio. Candidata de 8 láminas, QA verificado, pendiente aprobación visual. |

## CS001 · Filtros activos (primero)

Producir un carrusel como una pieza de publicación, con láminas claras; no comprimir tanto que sea ilegible. Propuesta de secuencia (validar fuentes primarias técnicas, ecuaciones, dibujos y simulaciones al producir):
1. Intuición de resistencia del capacitor al cambio de tensión; impedancia Xc=1/(2πfC), frecuencia baja: magnitud alta; alta: baja. Comparar RC ideal pasa bajos (R serie, C derivación, salida en C) y pasa altos (C serie, R derivación, salida en R), explicar qué ocurre con corrientes y tensiones sin afirmar que el capacitor envía a tierra todo el voltaje y sin confundir tierra de señal con tierra física.
2. Filtros activos de primer orden pasa bajo y pasa alto: red RC y amplificador/buffer, ecuaciones H(s), fc, ganancia y gráficas. Explicar que las realizaciones clásicas con ambas bandas de atenuación (pasa banda y rechaza banda) requieren al menos segundo orden; no forzar esquemas de primer orden incorrectos.
3. Segundo orden activo pasa bajos / pasa altos: topología real (p. ej., Sallen–Key), V+/V− correctos, conexiones de cada C incluyendo el que puede ir a realimentación y no a tierra, resistores y ganancia. Funciones de transferencia, Q, frecuencia natural y respuestas normalizadas.
4. Pasa banda: ramas pasa bajos y pasa altos conectadas en cascada (fL<fH, PA con corte inferior y PB con superior). Rechaza banda: PB con corte inferior y PA con corte superior en paralelo, con sumador activo. Suma compleja, no suma de magnitudes ni conexión directa de salidas. Mostrar respuesta calculada y orden. 
5. Cascada de dos secciones de segundo orden para orden 4 y cuatro secciones para orden 8. Mostrar conexiones salida–entrada, producto de funciones de transferencia, cálculo de polos/secciones y Q distintos según aproximación. Para pasa banda y rechazo de banda, contabilizar los polos de las ramas (salvo cancelaciones); diseñar cada rama de forma separada. Evitar afirmar que cualquier cascada de biquads idénticos produce una aproximación Butterworth/Chebyshev del orden elegido.
6. Paso a paso con ejemplo normalizado de orden 4 y 8, tabla de parámetros por sección y esquemáticos. Si hay varios tipos, usar más de una lámina; calcular las curvas y probar ganancias y puntos de corte/banda.
7. Butterworth vs. Chebyshev tipo I: banda pasante máximamente plana frente a rizado especificado; pendiente fuera de banda, transición, efectos en Q/fase y elección según requerimientos. Comparar órdenes y normalizaciones equivalentes, aclarar dB y especificaciones. Solo estas dos aproximaciones (no Bessel ni elíptico), según propietario.
8. Resumen práctico: distinguir tipo espectral (PB/PA/PBanda/RBanda), orden y aproximación (Butterworth/Chebyshev I); no son la misma característica.

Conservar referencias y scripts calculados/simulaciones en Git, imágenes finales privadas. No afirmar ejecución en prototipo físico. Presentar al propietario los diseños originales para aprobación.

## CS003 · Tabla de Laplace (tercero)

Tabla clásica de transformadas elementales: impulso de Dirac, escalón unitario, constante, potencia entera, exponencial, seno, coseno, seno/coseno hiperbólico y combinaciones útiles con exponencial. Añadir propiedades básicas (linealidad, derivación, integración, desplazamiento temporal y en s) y condiciones de existencia/ROC para transformada unilateral donde sea relevante; distinguir u(t) y δ(t). Fórmulas legibles y verificadas, sin abarrotar la tabla. 

## CS005 · Sistemas de primer y segundo orden (quinto)

Indicación expresa del propietario, 22/12, 16:07 AR. Modelo de primer orden G(s)=K/(τs+1): ganancia estática K, constante de tiempo τ, denominador y polo −1/τ; escalón y significado del 63,2 %. Modelo estándar de segundo orden sin ceros G(s)=Kωn²/(s²+2ζωn s+ωn²): identificar K, ωn [rad/s], ζ adimensional y términos de la ecuación característica. Mostrar polos en el plano s para ζ=0, 0<ζ<1, ζ=1 y ζ>1, y respuestas correspondientes; aclarar casos de estabilidad, ωd=ωn√(1−ζ²) solo para caso subamortiguado y relaciones de desempeño cuando aplican. Distinguir frecuencia natural de amortiguada y frecuencia en Hz, no sustituir parámetros con unidades incorrectas. Apoyar en Ogata y simulaciones propias comparadas, QA de fórmulas. También tema de video EP033 solicitado, precedido por EP034 sobre álgebra de bloques, no altera las prioridades anteriores.

## CS004 · Álgebra de bloques (cuarto)

Por indicación del propietario 16:10 AR, insertar antes de sistemas de primer y segundo orden. Representar con diagramas reales y equivalencias calculadas: serie G1G2, paralelo G1±G2 según signos del sumador, realimentación negativa G/(1+GH) y positiva G/(1−GH) con convenciones explícitas; mover sumadores y puntos de toma a ambos lados de un bloque incluyendo los factores multiplicativos o inversos necesarios cuando G es invertible, con comprobación de entradas/salidas. Ejemplo paso a paso de reducción de diagrama y función de transferencia equivalente, aclarando hipótesis LTI SISO y evitar cancelar dinámicas sin analizar estabilidad interna. Producir dentro de la reserva gráfica después del cierre comprobado de EP030. También tema de video EP034 antes de EP033.

## Criterio de fuentes vigente

22/12/2026, 19:54–19:55 AR: el propietario indicó revisar todas las láminas y futuros contenidos contra el material de cátedra pertinente y sus ejercicios de examen/recuperatorio. Priorizar las topologías, nomenclatura y métodos efectivamente estudiados. En CS001 representar explícitamente la construcción pasa-banda mediante cascada pasa-altos + pasa-bajos Sallen–Key (por ejemplo cuarto + cuarto = octavo orden, con bandas solapadas); rehacer discrepancias. CS002 se rige por el material de amplificadores operacionales de Teoría de Circuitos. Contrastar con fuentes técnicas y pruebas independientes, explicar toda discrepancia y no afirmar cotejo si el material no está disponible. Emplear esquemas originales, no publicar material privado de cátedra ni informes personales. Agregar CS015 pequeña señal BJT y CS016 pequeña señal MOSFET con las configuraciones/modelos tratados en el examen y recuperatorio. La v1 de CS001–CS014 no está aprobada; suspender publicación e inicio de EP014 hasta correcciones, presentación y aprobación visual de CS001. La cadencia 3+1 no cambia.

## Antecedente: primera revisión gráfica (22/12/2026, 20:00 AR)

Revisión de cátedra completada: reserva CS001–CS016 de 74 PNG, 16 piezas; corregidos CS001, CS002, CS008, CS009 y CS010; nuevas CS015–CS016. Las otras nueve piezas mantienen su versión. Cotejo de fuentes y límites explícitos en AUDITORIA_CATEDRA.md. 43 PNG de piezas modificadas/nuevas regenerados con SHA idéntico; 74 PNG decodificados y verificados. No se publicó ni se aprobó ninguna lámina; esperar revisión visual de la versión vigente.

## Segundo cotejo vigente · 22/12, 23:44 AR

22/12/2026, 23:44 AR: usar estrictamente la topología, nomenclatura y secuencias de resolución del material de cátedra y ejercicios estudiados. CS001: pasa banda mediante pasa bajos y pasa altos en cascada (producto de transferencias); rechaza banda mediante ramas pasa bajos y pasa altos en paralelo con sumador activo (suma compleja, sin unir salidas); cuarto orden dos etapas de segundo en cascada, octavo cuatro. No sustituir por células alternativas. No identificar la institución, docentes ni compañeros en publicaciones, gráficos, captions o documentación pública; utilizar materiales privados solo como referencia interna. Si no se recupera material específico, declarar el límite y no inventar coincidencias. Toda discrepancia se corrige antes de la aprobación visual. El silencio no aprueba.

Segundo cotejo completado: reserva CS001–CS016 de 83 láminas, revisadas contra materiales disponibles. Actualizadas CS001–005, CS009–010, CS012–013 y CS015–016; mantenidas CS006–008, CS011 y CS014 tras comprobación y con límites explícitos de fuente. Las 16 piezas esperan aprobación visual de su versión exacta. Ninguna publicada; EP014 sigue pendiente de CS001; primer ZIP de videos 4/5.

## Auditoría teórica final · 23/12/2026

Auditoría teórica final solicitada el 23/12, 00:00 AR: evaluadas las 83 láminas de las 16 piezas. Sin errores detectados en 11 piezas; cinco piezas tienen precisiones puntuales en 10 láminas (CS002 v3.1, CS009 v3.1, CS011 v1.1, CS015 v2.1, CS016 v2.1). Las otras 73 conservan hash exacto, incluidos los 10 PNG de CS001 v3.0, que superó los controles de circuito y normalización. Cotejo y evidencia en `cheatsheets/AUDITORIA_FINAL.md`. No se alteraron catálogo, identidad ni topologías solicitadas; ninguna publicación. Falta aprobación visual de la versión final.

## Aprobación visual vigente y excepción de lanzamiento · 23/12/2026

00:44 AR: el propietario aprobó expresamente los 16 cheat sheets de la reserva final (83 láminas, versiones y SHA exactos en `cheatsheets/APROBACION_VISUAL.json`), tras el último cotejo. Queda sustituida toda espera de aprobación de esta reserva. 00:45 AR: indicó publicar tres; excepción de lanzamiento, publicar CS001 filtros activos, CS002 operacionales y CS003 Laplace en ambas redes, verificando cada destino y sin duplicar. No se publica el resto. Una vez verificadas, iniciar EP014 y retomar tres nuevos videos por una ficha; la siguiente será CS004 álgebra de bloques. Las 13 piezas restantes se mantienen aprobadas en reserva, sin otra aprobación rutinaria para la misma versión; cambio material exige nueva revisión. Lote videos 4/5; las fichas no cuentan como videos. Ninguna ficha se declara publicada hasta recibo real.

## Lanzamiento verificado y ampliación · 23/12/2026, 00:54 AR

CS001 v3.0 (10 láminas), CS002 v3.1 (7) y CS003 v2.0 (4) enviados una vez por red 00:48–00:49 AR y verificados en Instagram y TikTok (seis publicaciones, TikTok Everyone; 10/7/4 imágenes confirmadas en carruseles IG y preenvío Buffer en ambos destinos). No reenviar. Restan 13 piezas de la reserva inicial aprobadas. Registro individual en `cheatsheets/CSxxx/PUBLICACION.json` y [publicaciones](https://github.com/JFCrypT/Intellecta/blob/main/docs/PUBLICACIONES.md).

00:46–00:53 AR: el propietario pidió CS017 GNU Octave y CS018 Scilab para circuitos y control, cada uno de seis láminas, ejemplos RC/RLC/lazo cerrado comparables y código verificable. Presentados en privado para nueva aprobación. Ambas piezas pasaron validación matemática independiente y prueba nativa de cálculos: GNU Octave 9.4.0/Control 4.1.1 y Scilab 6.1.0, sin afirmar ejecución gráfica. Ampliación separada de reserva original: manifiestos exactos y fuentes en sus directorios, sin alterar los 83 PNG aprobados. El propietario indicó publicarlos a continuación tras su aprobación y QA; después cerrar por hoy y retomar videos mañana, no iniciar EP014 esta noche. Al retomar, continuar orden EP014 y cadencia 3+1 (próxima ficha CS004); ningún CS cuenta en el lote de cinco videos.
