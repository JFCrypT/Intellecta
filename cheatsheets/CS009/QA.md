# CS009 — Circuitos RC, RL y RLC serie

**Estado:** cuatro láminas originales, candidatas verificadas técnicamente y revisadas visualmente; **pendiente de aprobación de José. No publicar.** Los esquemas se dibujaron por código; las curvas se calcularon, no son imágenes generativas ni datos físicos. Se utiliza la marca y plantilla vigentes de Intellecta.

- PNG RGB 1080 × 1350 (4:5), cuatro páginas. Todas abiertas, verificadas y revisadas en resolución completa. Convenciones de polaridad pasiva, dirección de corriente y referencia común marcadas. Títulos, rótulos, curvas, leyendas y fórmulas separados (se corregió una colisión inicial de la flecha de corriente con título).
- RC serie: KVL Vi=Ri+vC, i=C·dvC/dt → RC·dvC/dt+vC=Vi. Salida vC, τ=RC. H(s) para CI=0. Respuesta al escalón constante vC(t)=V+[vC(0)−V]exp(−t/τ). Gráfica normalizada de carga desde 0 a V y descarga de V a 0: al cabo de τ, la carga logró 63,212 % del cambio.
- RL serie: Vi=Ri+L·di/dt; τ=L/R, salida corriente. H=I(s)/Vi(s)=1/(Ls+R) para CI=0. Desde i(0)=0, corriente i/(V/R)=1−exp(−t/τ); vL/V=exp(−t/τ). Ejemplo L=100 mH, R=10 Ω → τ=10 ms. La expresión para i(t) contempla valor inicial arbitrario.
- RLC serie: Vi=R·i+L·di/dt+vC, i=C·dvC/dt → LC·vC''+RC·vC'+vC=Vi. Salida capacitor, transferencia 1/(LCs²+RCs+1), CI nulas. Los estados de energía son i y vC en esta topología. Denominador monico s²+2ζωn s+ωn², ωn=1/√(LC), ζ=(R/2)√(C/L), α=R/(2L). Para R>0,L>0,C>0 polos con parte real negativa. R=0 sin amortiguamiento; 0<R<Rcrit subamortiguado, R=Rcrit polo doble, R>Rcrit dos polos reales. Rcrit=2√(L/C); ωd solo en caso subamortiguado.
- Ejemplo L=100 mH, C=100 µF: ωn≈316,23 rad/s; Rcrit≈63,25 Ω; R≈15,81/63,25/126,49 Ω para ζ=0,25/1/2. Curvas escalón unitario calculadas con expresiones analíticas normalizadas, incluido ζ=0 ideal (persistencia de oscilación).
- Prueba independiente `verificar_cs009.py`: 4 casos de primer orden comparados con integración de EDO SciPy `solve_ivp` (error absoluto máximo 2,83×10⁻¹²); 4 regímenes de segundo orden comparados contra `scipy.signal.step`, error máximo 1,23×10⁻¹⁴ y clasificación de polos verificada. Comprobación de parámetros de ejemplo y del 63,2 %. Sin validación física.

## Fuentes primarias consultadas

- MIT OpenCourseWare, *6.002 Circuits and Electronics, Lecture 13: The RC circuit*, https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/93f7f25de3c5baf4c514b8add531fa3f_6002_l13.pdf — escalón y constante de tiempo en RC.
- MIT OpenCourseWare, *RC and RL circuits*, curso 8.02 Physics II, https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/resources/solving08/ — ecuaciones y transitorios.
- MIT OpenCourseWare, *8.02T Electricity and Magnetism, Chapter 11 Inductance and Magnetic Energy*, sección 11.6: https://ocw.mit.edu/courses/8-02t-electricity-and-magnetism-spring-2005/5039d9b38e0e96be41771c5455731e34_chap11inductance.pdf — RLC serie y amortiguamiento.
- MIT OpenCourseWare, *18.03SC Series RLC Circuit*: https://ocw.mit.edu/ans7870/18/18.03SC/seriesRLCCircuit.html — modelo matemático RLC.
- MIT OpenCourseWare, *8.02 Physics II, inductive and capacitive time constants*: https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/2c0b66c3395721a0c94db71026dbb3f1_summary_w11d2.pdf — τ=RC y τ=L/R.

## Reproducibilidad

```bash
python cheat-sheets-reserva/CS009/generar_cs009.py
python cheat-sheets-reserva/CS009/verificar_cs009.py
```

Ver `MANIFEST.json` para hashes exactos de los cuatro PNG y resultados de QA numérico. Requiere Pillow, NumPy, SciPy y plantilla común `style.py` con marca y tipografía vigentes. Productos gráficos privados; no subirlos a GitHub.
