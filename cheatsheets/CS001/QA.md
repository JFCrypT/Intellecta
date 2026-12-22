# CS001 — filtros activos, carrusel para revisión privada

**Estado:** candidato v1, diez páginas PNG originales de 1080 × 1350. Pendiente de aprobación visual de José. No publicar ni subir imágenes al repositorio. No son resultados de laboratorio; A.O. ideales, fuentes omitidas por claridad, referencia de señal común (tierra de señal, no tierra de protección). Para diseño físico verificar GBW, slew rate, tensión de alimentación, impedancia de fuente/carga, tolerancias, saturación y estabilidad.

## Contenido y verificación
1. Familias de magnitud normalizada: LP, HP, BP y BS (curvas calculadas), diferencia tipo/orden/aproximación. BP/BS clásicos requieren mínimo dos polos.
2. Filtros RC de primer orden con seguidor de ganancia unitaria, transferencia exacta, intuición de impedancia, corriente y posición de C. R=15,915 kΩ y C=10 nF dan f₀≈1 kHz; −3,0103 dB; 20 dB/década asintóticos.
3–4. Sallen–Key unitario LP (R iguales, Cg a tierra y Cf entre primer nodo y salida) y HP (C iguales, Rg a tierra y Rf entre primer nodo y salida), fórmulas f₀ y Q, ejemplos Butterworth 1 kHz. Verificación nodal con fuente ideal y V₋=V₊=Vₒ. En LP, D=1+2sRCg+s²R²CgCf; en HP, multiplicando por s²C²RgRf, D=s²C²RgRf+2sCRf+1. Los subíndices f/g se representan como las etiquetas ASCII Cf/Cg y Rf/Rg.
5–6. Variable de estado, esquema original con cuatro A.O., etiquetas H, B, L comunes. KCL del sumador de A₁ con tres resistencias R en la rama inversora y V₊=B/3 (divisor 2R:R) da H=B−Vi−L. Los integradores satisfacen B=−H/p, L=−B/p con p=sRC. Para Q arbitrario >1/3, reemplazar 2R por (3Q−1)R y obtener H=B/Q−Vi−L. Las salidas B/Vi=p/D, H/Vi=−p²/D, L/Vi=−1/D, D=p²+p/Q+1. A₄ obtiene N=−H−L; obtiene (p²+1)/D. Valores R=10 kΩ, C=10 nF, f₀=1591,549 Hz, Q=1 y ancho −3 dB=f₀/Q. Ancho BP referido al pico, rechazo a las bandas pasantes; en este caso ambos niveles de referencia son unidad. El esquema completo ideal no se presenta como montaje físico: los integradores requieren comprobar offsets y saturación.
7. Secciones Butterworth de orden final 4 y 8, mismos f₀ y Q diferentes extraídos de polos. LP con Cg=C/(2Q), Cf=2QC. HP con Rg=2QR y Rf=R/(2Q). Ganancias unitarias; orden final suma de las secciones.
8–9. Transformación del prototipo Butterworth LP de orden n=2 o 4 a BP y BS de orden 2n, bordes fL=500 Hz y fH=2000 Hz, f₀=1000 Hz y ancho de banda 1500 Hz. Interconexiones y parámetros de cada biquad, divisor para Q y capacitores para fᵢ, salida B y compensación de ganancia (2,25/5,0625). En BS, A₄ con entradas ponderadas N=−H−αL, α=(f₀/fᵢ)², garantiza que cada muesca se centre en la misma frecuencia, aunque los polos propios estén en fᵢ. Se comprueba producto de respuestas y bordes −3,0103 dB.
10. Chebyshev I con 1 dB de ripple vs Butterworth de mismo orden y borde nominal, zoom explícito de la banda. Tabla de las secciones Chebyshev LP de orden 4/8 y ajuste de componentes por Q/fᵢ. Con etapas unitarias, ganancia final 10^(−1/20) para prototipos pares; no confundir borde −1 dB de Chebyshev I con −3 dB de Butterworth.

## Pruebas ejecutadas
- `python generar.py`: dibujos originales deterministas, sin material gráfico de terceros salvo identidad oficial Intellecta ya autorizada.
- `python verificar.py`: 28 comparaciones complejas de respuestas exactas, nodales y productos de secciones contra scipy.signal (1601 frecuencias de 10 Hz a 100 kHz), error absoluto máximo 8,37e−14. Ver `QA_NUMERICO.json`.
- 10/10 imágenes se abren/verifican, 1080x1350 RGB, cada una <8 MB. Se inspeccionaron mosaico y esquemas/fórmulas a resolución original; se corrigieron glifos incompatibles, etiqueta/final de salida y solapamientos de etiquetas. Curvas calculadas, no dibujo generado por IA. Ver manifiesto SHA-256.
- No se afirma ensayo SPICE, de hardware, ni medición física. La validación es matemática y de consistencia de diseño ideal.

## Referencias primarias verificadas
- Texas Instruments, James Karki, *Analysis of the Sallen-Key Architecture*, SLOA024B, secciones 3 y 4; conexión y derivación de LP/HP: https://www.ti.com/lit/an/sloa024b/sloa024b.pdf
- Texas Instruments, *Active Low-Pass Filter Design*, SLOA049D; topologías, secciones, selección de componentes: https://www.ti.com/lit/an/sloa049d/sloa049d.pdf
- Analog Devices, *AN-649: Using the Analog Devices Active Filter Design Tool*; sección State Variable Filter, síntesis de respuestas por suma: https://www.analog.com/en/resources/app-notes/AN-649.html
- Analog Devices, *A Filter Primer*; sección state-variable y respuestas: https://www.analog.com/en/resources/technical-articles/a-filter-primer.html
- SciPy documentación de diseño analógico por polos y transformación, usada para comparación numérica: https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.butter.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.cheby1.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.lp2bp.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.lp2bs.html

## Publicación cuando José la apruebe
Carrusel de 10 imágenes, orden 01→10. No es video. Confirmar formato efectivo y recibos de cada plataforma. 

Borrador de descripción: 
“¿Por qué un capacitor cambia un filtro de pasa bajos a pasa altos? La posición del capacitor, la realimentación y el factor Q determinan qué frecuencias pasan. Deslizá para comparar RC, Sallen–Key, variable de estado, cascadas de orden 4 y 8 y Butterworth frente a Chebyshev I. Guardá esta guía para tu próximo diseño. #Intellecta #Electrónica #FiltrosActivos #IngenieríaElectrónica #ProcesamientoDeSeñales”
