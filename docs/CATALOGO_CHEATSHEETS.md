# Catálogo de cheat sheets de Intellecta

Decisión del propietario, 22/12/2026 16:02 AR: incorporar imágenes educativas tipo cheat sheet, en ciclo de tres videos y una pieza gráfica, además del catálogo de episodios. Referencia de formato: [Electrical with Upendra, guía de amplificadores operacionales](https://www.instagram.com/p/Dg9dYP4hB12/) (publicación del 14/12/2026, vista el 22/12). Usar la idea de lámina de consulta por bloques (diagrama, fórmula, propiedad, uso), no copiar arte, circuitos ni diseño de terceros: comprobar cada conexión, hipótesis y ecuación de forma independiente.

## Ritmo y flujo

- Tres videos finales publicados en las redes autorizadas, una lámina; repetir. EP030 ya está aprobado y en producción, no interrumpirlo ni iniciar la lámina antes de su cierre. Transición: como ya se verificaron tres videos y EP030 está en marcha, publicar la primera lámina tras EP030; después reiniciar contador de tres videos. No alterar el orden de episodios ni la regla de trabajar de a una pieza.
- El primer cheat sheet y cada versión visual nueva se presentan privadamente al propietario antes de publicación; luego QA técnico, diseño, legibilidad, originalidad, derechos, etiquetado cuando corresponda y publicación autónoma en Instagram y TikTok (imagen/foto, no simular un video ni dar por verificado un envío no confirmado). Verificar modalidad, relación de aspecto y límites reales de la integración gratuita; si una publicación o formato falla, registrar el impedimento e investigar alternativa oficial. No duplicar.
- Conservar la paleta y marca de Intellecta, jerarquía, lectura móvil, poco texto y fórmulas nítidas. Una sola lámina legible o carrusel original de un tema cuando haga falta (cuenta como una pieza), con fuentes documentadas. Generar diagramas vectoriales/calculados; no confiar a generación de imágenes la exactitud de esquemas o fórmulas. Distinguir fórmulas de rótulos y resultados de código. QA de cada bloque antes de publicación.
- IDs CS001, CS002... independientes de los EPxxx. No cuentan para los 29 videos ni para la entrega de ZIP de cada cinco videos. Versionar código, fuentes y metadatos; conservar PNG originales/finales en respaldo privado y entregar por separado cuando se aprueben, no subir productos gráficos de las piezas a GitHub. Medir guardados/alcance o vistas, compartidos y conversión según datos reales; no comparar directamente retención de video e imagen.
- El tipo de contenido y cadencia nueva no autoriza servicios pagos, ni cambia requisitos de rigor, autonomía o estrategia de crecimiento.

## Orden vigente confirmado por el propietario, 22/12/2026 16:05–16:06 AR

Los IDs iniciales fueron propuestas sin producción ni publicación; se fijan ahora según el orden explícito. No crear ni publicar hasta que EP030 se cierre.

| ID | Tema | Contenido de referencia |
| --- | --- | --- |
| CS001 | Filtros activos paso a paso | Primer, segundo, cuarto y octavo orden; pasa bajos, pasa altos, pasa banda, rechaza banda; intuición de capacitores, esquemáticos, cascadas, Butterworth vs. Chebyshev I. |
| CS002 | Amplificadores operacionales | Configuraciones principales, esquema, ganancia/salida y aplicación; hipótesis ideal y alimentación/saturación. |
| CS003 | Tabla de transformadas de Laplace | Tabla clásica de funciones elementales y pares; propiedades, condiciones y unidades donde correspondan. |
| CS004 | PID y Ziegler–Nichols | Forma ideal/paralela; dos procedimientos, reglas separadas, unidades y límites. |
| CS005 | PLC: Ladder y ST | Contactos NO/NC, bobina, memoria, lógica booleana y equivalencias de ejemplo. |
| CS006 | Compuertas lógicas | Símbolo, expresión, tabla de verdad y operación: AND, OR, XOR, NOT y complementarias. |
| CS007 | Circuitos RC, RL y RLC | Ecuaciones, constantes de tiempo, respuesta temporal y criterios de amortiguamiento. |
| CS008 | PWM | Período, frecuencia, duty cycle, valor medio en señal ideal; limitaciones. |
| CS009 | UART, SPI, I²C y CAN | Señales, topología, sincronismo, diferencias y ejemplos. |
| CS010 | Criptografía | Simétrica, asimétrica, intercambio de claves: objetivos, primitivas y usos; no equivalencias engañosas. |
| CS011 | TCP/IP | Capas, protocolos, unidades de datos y recorrido de una comunicación. |
| CS012 | Activaciones en redes neuronales | Sigmoide, tanh, ReLU y otras: expresión, gráfica, derivada y aplicaciones típicas. |

## CS001 · Filtros activos (primero)

Producir un carrusel como una pieza de publicación, con láminas claras; no comprimir tanto que sea ilegible. Propuesta de secuencia (validar fuentes primarias técnicas, ecuaciones, dibujos y simulaciones al producir):
1. Intuición de resistencia del capacitor al cambio de tensión; impedancia Xc=1/(2πfC), frecuencia baja: magnitud alta; alta: baja. Comparar RC ideal pasa bajos (R serie, C derivación, salida en C) y pasa altos (C serie, R derivación, salida en R), explicar qué ocurre con corrientes y tensiones sin afirmar que el capacitor envía a tierra todo el voltaje y sin confundir tierra de señal con tierra física.
2. Filtros activos de primer orden pasa bajo y pasa alto: red RC y amplificador/buffer, ecuaciones H(s), fc, ganancia y gráficas. Explicar que las realizaciones clásicas con ambas bandas de atenuación (pasa banda y rechaza banda) requieren al menos segundo orden; no forzar esquemas de primer orden incorrectos.
3. Segundo orden activo pasa bajos / pasa altos: topología real (p. ej., Sallen–Key), V+/V− correctos, conexiones de cada C incluyendo el que puede ir a realimentación y no a tierra, resistores y ganancia. Funciones de transferencia, Q, frecuencia natural y respuestas normalizadas.
4. Segundo orden activo pasa banda / rechaza banda: topología o combinación correcta, banda, frecuencia central, Q, ancho de banda y respuesta; esquemático inequívoco con valores de un ejemplo calculado. 
5. Cascada de dos secciones de segundo orden para orden 4 y cuatro secciones para orden 8. Mostrar conexiones salida–entrada, producto de funciones de transferencia, cálculo de polos/secciones y Q distintos según aproximación. Para pasa banda y rechazo de banda, especificar orden final de transferencia al transformar prototipo (la transformación puede duplicarlo); evitar afirmar que cualquier cascada de biquads idénticos produce una aproximación Butterworth/Chebyshev del orden elegido.
6. Paso a paso con ejemplo normalizado de orden 4 y 8, tabla de parámetros por sección y esquemáticos. Si hay varios tipos, usar más de una lámina; calcular las curvas y probar ganancias y puntos de corte/banda.
7. Butterworth vs. Chebyshev tipo I: banda pasante máximamente plana frente a rizado especificado; pendiente fuera de banda, transición, efectos en Q/fase y elección según requerimientos. Comparar órdenes y normalizaciones equivalentes, aclarar dB y especificaciones. Solo estas dos aproximaciones (no Bessel ni elíptico), según propietario.
8. Resumen práctico: distinguir tipo espectral (PB/PA/PBanda/RBanda), orden y aproximación (Butterworth/Chebyshev I); no son la misma característica.

Conservar referencias y scripts calculados/simulaciones en Git, imágenes finales privadas. No afirmar ejecución en prototipo físico. Presentar al propietario los diseños originales para aprobación.

## CS003 · Tabla de Laplace (tercero)

Tabla clásica de transformadas elementales: impulso de Dirac, escalón unitario, constante, potencia entera, exponencial, seno, coseno, seno/coseno hiperbólico y combinaciones útiles con exponencial. Añadir propiedades básicas (linealidad, derivación, integración, desplazamiento temporal y en s) y condiciones de existencia/ROC para transformada unilateral donde sea relevante; distinguir u(t) y δ(t). Fórmulas legibles y verificadas, sin abarrotar la tabla. 
