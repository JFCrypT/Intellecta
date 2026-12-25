# QA de preproducción EP047
- 6 escenas; duración provisional 77.82s, 18 cues.
- Cálculos reproducibles: ejecutar model.py.
- Sin voz, música ni video; sujeto a aprobación visual.
- Fuente y límites en FUENTES.md.
- NMOS idealizado de lado bajo, símbolo simplificado sin diodo; carga resistiva. Model.py: I=1,98347 A, PON=0,196708 W, promedio conducción 0,098354 W (D=0,5); integración de p(t)=vDS iD normalizada y comprobación analítica PASS. 6 PNG 1080×1920 inspeccionados, movimiento 6/6.

## v3: revisión de modelos de pequeña señal
La revisión anterior queda como antecedente histórico. Cambia el alcance de este video a procedimiento de estudio: identificar terminal común, obtener Q en continua, sustituir por el modelo incremental de banda media y deducir ganancias e impedancias en las tres configuraciones. Se verificaron los circuitos DC mediante esquemas eléctricos originales con fuentes y tierras explícitas; dibujos incrementales con fuentes dependientes, resistencias, nodos y terminales. El componente de CA se distingue de Q, se explicita la aproximación de resistencia de salida intrínseca infinita para las tres configuraciones y la prueba de puerto sin carga. Modelos ejecutados con 31 valores de carga, las tres configuraciones y relaciones intrínsecas; EP047 añade 31 comprobaciones de equivalencia Thévenin. Los ejemplos son ilustrativos, no se reprodujeron exámenes privados. Se regeneraron guion, cues, SRT y seis fotogramas; revisión gráfica a escala móvil. Sin voz, MP4 ni publicación. Pendiente aprobación del propietario.
