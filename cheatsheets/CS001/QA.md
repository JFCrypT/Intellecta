# CS001 v2 — filtros activos, candidato para aprobación visual

Revisión integral de los diez originales, aún sin aprobar ni publicar. Diagramas originales de circuitos ideales, sin datos, fotografías o copias de informes privados. Los esquemas omiten alimentación por legibilidad. Verificar GBW, slew rate, amplitud, alimentación y tolerancias antes de implementación física.

## Alcance
- 01–02: tipos y primer orden RC con buffer; relación entre impedancia capacitiva y frecuencia.
- 03–04: Sallen–Key unitario de segundo orden, nomenclatura R1/R2 y C1/C2, normalización con a_i,b_i, ejemplos Butterworth a 1 kHz. En PB C1 deriva a tierra y C2 realimenta desde la salida; en PA R1 deriva a tierra y R2 realimenta. Fórmulas de Q especiales indican R1=R2 o C1=C2 respectivamente.
- 05: célula pasa banda Sallen–Key de ganancia unitaria, distinta de la asociación PB–PA. Con p=sRC, H=p/(1+2p+p²), Q=1/2 y pico de 0,5.
- 06: célula notch Sallen–Key doble T activa, ganancia unitaria. H=(1+p²)/(1+2p+p²), Q=1/2. En la muesca ideal el numerador se anula.
- 07: órdenes 4 y 8 mediante cascadas de 2 y 4 etapas de segundo orden, usando Q de los polos correspondientes. Ejemplos Butterworth LP/HP.
- 08–09: pasa banda mediante cascada PB y PA con fL < fH. Orden total 2,4,8 a partir de 1+1,2+2,4+4 respectivamente. La función total es el producto, no la suma. Ejemplo original Butterworth con bordes nominales 500 Hz y 2 kHz; no asumir que bordes individuales −3 dB son los de la combinación. La segunda gráfica es cascada de células notch iguales, no síntesis Butterworth de rechazo.
- 10: Butterworth vs Chebyshev I de mismo orden, rizado 1 dB, zoom y cálculo por polos. Ganancia normalizada de prototipo par.

## QA
Generación determinista, esquemas originales con etiquetas coherentes. `python verificar.py`: cálculo nodal del Sallen–Key PB/PA, BP y doble T, y contraste complejo de las cascadas contra funciones de transferencia; 30 comparaciones, 1601 frecuencias, máximo error absoluto 8,366e−14. Diez PNG 1080×1350 abiertos y verificados. No afirmamos simulación SPICE ni ensayo físico. Manifiesto de SHA en MANIFEST.json.

## Referencias públicas de apoyo
- Texas Instruments, Analysis of the Sallen-Key Architecture, SLOA024B: https://www.ti.com/lit/an/sloa024b/sloa024b.pdf
- Texas Instruments, Active Low-Pass Filter Design, SLOA049D: https://www.ti.com/lit/an/sloa049d/sloa049d.pdf
- SciPy, funciones butter y cheby1 (validación numérica): https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.butter.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.cheby1.html
Se consultó además material didáctico de circuitos suministrado privadamente por el propietario; no se reproduce ni adjunta al proyecto público.

## Borrador de caption
¿Por qué se conectan un pasa bajos y un pasa altos para obtener un pasa banda?

La posición del capacitor, la realimentación y el factor Q determinan qué frecuencias pasan. Deslizá para comparar RC, Sallen–Key, doble T, cascadas de segundo a octavo orden y Butterworth frente a Chebyshev I.

Guardá esta guía para tu próximo diseño.
#Intellecta #Electrónica #FiltrosActivos #IngenieríaElectrónica #ProcesamientoDeSeñales
