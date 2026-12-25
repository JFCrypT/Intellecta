# QA de preproducción EP050
- 6 escenas; duración provisional 76.27s, 18 cues.
- Cálculos reproducibles: ejecutar model.py.
- Sin voz, música ni video; sujeto a aprobación visual.
- Fuente y límites en FUENTES.md.
- C++: misma estructura Integradores.h ejecutada con g++ y aserciones PASS; sketch Arduino de señal sintética disponible, no se compiló con toolchain AVR ni se ejecutó en placa. 6 PNG 1080×1920 inspeccionados; movimiento 6/6. Rect 1,375; trap 1,500; uI=3 V para Ki=2 V/(rad·s).

## V3.0
- 7 escenas y 18 cues, 71,900 s provisional. Se muestran las dos mitades consecutivas de ejemplo_pid_integral.ino, literalmente leídas del archivo por el renderer; el cálculo trapezoidal es la línea central, resaltada.
- Harness test_sketch.cpp incluye y ejecuta el sketch completo con reloj y Serial simulados; g++ C++11 PASS: cuatro intervalos de 250 ms, sin doble contabilización, I=1,5 y uI=3 V; dos intervalos de 260 ms contrastados con t+t²/2. No se dispone de Arduino CLI/AVR ni placa física, no se afirma prueba hardware.
- El programa enseña el término integral únicamente, no un PID completo o firmware de una planta. El modelo analítico y test_integrador.cpp permiten comparar rectángulo izquierdo y trapecio; no se aconseja el periodo ilustrativo para una planta real.
- Inspección directa de la pantalla código: ambas mitades, con fórmula y subtítulos provisionales fuera del área de código. No publicar ni producir sin nuevo OK.
