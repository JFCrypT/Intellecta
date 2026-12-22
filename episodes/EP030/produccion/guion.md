# EP030 · Los dos métodos clásicos de Ziegler–Nichols

[Guion SRT](guion.srt), 14 escenas × 6 s (84 s nominales). Único episodio activo; base PR #45 aprobada visualmente el 22/12/2026 14:30 AR; escena Arduino adicional aprobada el 22/12/2026 14:36:42 AR, con corrección tipográfica solicitada: resultados en tarjetas independientes del bloque de código. Se reserva el punto centrado para productos; etiquetas y valores independientes se separan con dos puntos o punto y coma. Dos ensayos didácticos independientes con plantas normalizadas distintas y datos simulados; no se presentan resultados físicos, datos privados ni código de terceros. Aprobación visual expresa de base y escena adicional obtenida; continuar narración/montaje y QA autónomos.

## Método 1 · Curva de reacción en lazo abierto

Se aplica un escalón unitario a la planta estable G1(s)=1/(s+1)^3. Respuesta y(t)=1−exp(−t)(1+t+t²/2). La curva es sigmoidea y su máxima pendiente ocurre en t=2 s, con R=2exp(−2). La tangente corta y=0 en L=(9−exp(2))/2=0,805472 s y y=1 en L+T=4,5 s; T=exp(2)/2=3,694528 s. Son parámetros aparentes para aproximar la curva, no un retardo físico puro. La planta tiene ganancia estática unitaria, de modo que las reglas PID de la tabla 8-1 de Ogata se leen literalmente: Kp=1,2T/L, Ti=2L, Td=0,5L. Para una respuesta que no admita curva de reacción en S, no aplicar indiscriminadamente. En forma paralela Ki=Kp/Ti y Kd=Kp·Td.

Resultados calculados con precisión completa: Kp=5,504144; Ti=1,610944 s; Td=0,402736 s; Ki=3,416720 s⁻¹; Kd=2,216717 s. No confundir el coeficiente 1,2 del método 1 con el 0,6 del método 2.

## Método 2 · Ganancia última en lazo cerrado

1. Anular I y D: Ki=Kd=0; equivalente Ti=∞, Td=0.
2. Mantener realimentación negativa unitaria, iniciar con acción proporcional pequeña e incrementar sólo Kp entre ensayos hasta detectar oscilaciones sostenidas (ni decrecientes ni crecientes). Su ganancia es Ku. Si no existe tal respuesta, no se aplica el método clásico.
3. Medir el período Tu de esa oscilación; promediar varios ciclos, por ejemplo (t5−t1)/4. La notación de Ogata Kcr, Pcr equivale a Ku, Tu.
4. Aplicar la fila PID de la tabla 8-2: Kp=0,6Ku; Ti=Tu/2; Td=Tu/8. En forma paralela Ki=Kp/Ti=1,2Ku/Tu y Kd=Kp·Td=0,075Ku·Tu. Estos son los valores finales, no las constantes del ensayo P.

Ejemplo independiente simulado G2(s)=6/[(s+1)(s+2)(s+3)]. Ecuación característica bajo control P: s³+6s²+11s+6(1+Kp), con estabilidad para 0≤Kp<10; frontera en Ku=10 por Routh, raíces −6 y ±j√11. Tu analítico=1,89445165 s. Graficar respuestas exactas al escalón con Kp=6 (amortiguada) y Kp=10 (sostenida, después de transitorio); el valor fijo 6 es un ejemplo de ensayo previo, no un salto prescrito. Muestras simuladas a 5 ms, cinco picos detectados en índices 599, 978, 1357, 1735, 2114, Tu medido=1,893750 s. Se usan los parámetros derivados del período medido: Kp=6; Ti=0,946875 s; Td=0,23671875 s; Ki=6,336634 s⁻¹ y Kd=1,420313 s. Los pseudocódigos muestran exclusivamente fórmulas universales y datos de este modelo, no firmware de equipo real. Ganancias con variables normalizadas. Traducir a unidades y escalas físicas antes de aplicar cualquier ajuste.

## Escena adicional: Arduino UNO y Serial Plotter

Por solicitud del propietario, se incorpora una escena de aplicación con placa ilustrada, recreación del Serial Plotter a partir de la respuesta simulada G2, cinco picos seleccionados y fragmento C++ basado en el [sketch didáctico](arduino/arduino.ino). El código calcula Tu=(2114−599)·0,005/4 y las ganancias posteriores. Se ejecutó el sketch en C++ de escritorio con un sustituto mínimo de Serial: Tu=1,893750 s, Kp=6, Ki=6,336634 y Kd=1,420312 (redondeo float); no se compiló para AVR ni se probó en una placa física. Los resultados Tu, Kp, Ki y Kd se presentan en un panel rotulado y separado del bloque C++, con unidades y etiquetas individuales. El ejemplo contiene únicamente datos simulados públicos de este episodio; no incluye datos ni firmware del proyecto privado ni pretende ser un controlador físico completo. En este ejemplo se introducen los índices leídos de los picos; el sketch imprime los resultados, no adquiere datos de una planta.

## Referencias y verificación

- Katsuhiko Ogata, *Ingeniería de control moderna*, 5.ª ed., sec. 8-2, pp. 569–571, tablas 8-1 y 8-2 y figs. 8-3 a 8-5. Regla exacta en los ejemplos normalizados. [Texto del libro](https://ingenierovizcaino.com/material/libros/sd/ingenieria-de-control-moderna-ogata-5ed.pdf#page=582).
- [KU Leuven, Control Systems and Applications, §5.8](https://modeling-and-simulation-book-fet-edu-em-control--aa8411c2554302.pages.gitlab.kuleuven.be/Content/Control/4_Ziegler-Nichols.html): ambas tablas clásicas y procedimientos.
- [University of Notre Dame, AME40453, Experiment C3, Part V, 2020](https://www3.nd.edu/~prumbach/AME40453/C3/S20_C3_procedure.pdf#page=5): Ki=Kd=0 durante ensayos de Kp, oscilación periódica, medición de Tu y forma paralela exacta.
- [NI LabVIEW, Ziegler–Nichols autotuning](https://www.ni.com/docs/sw-UG/bundle/labview/page/ziegler-nichols-autotuning-method.html): corrobora el enfoque de ganancia y período últimos; sus variantes usan coeficientes distintos/redondeados (p. ej. 0,12 en lugar de 0,125). No mezclar esas variantes con las reglas clásicas de Ogata.
- [Ziegler y Nichols, 1942](https://doi.org/10.1115/1.4019264); [Åström y Hägglund, 2004](https://doi.org/10.1016/j.jprocont.2004.01.002).
- El procedimiento experimental y la distinción entre tiempos y ganancias fueron contrastados privadamente con el ejemplo de Arduino indicado por el propietario. No versionar ni publicar sus datos experimentales o firmware privados.

No afirmar optimalidad, estabilidad automática, ni margen universal. Los resultados de los ensayos e identificación sí son calculados. El video no demuestra el desempeño de un PID final en una planta física; se requiere validación de respuesta, escalas, filtros, limitaciones y seguridad antes de una aplicación real.

## Aprobación visual y versión de producción

- Base PR #45, 22/12/2026 14:30:16 AR: aprobada; contacto SHA-256 `e12eadbffcdd69ef7ddc21bdd7b375686ba61a388e46f7266ac4b4e5404a0b7c`.
- Escena Arduino PR #46, 22/12/2026 14:36:42 AR: aprobación expresa con separación de bloque C++ y resultados. Fotograma enviado SHA-256 `b9b051918d458a878332e48f6a70d5c33cc5651290226eff44d9ec6adeb78a10`, corrección visual aplicada SHA-256 `633f7b7fef4513be3c862b46f1312adcaf8f7fc30c7314636d0419a6bf6b8b8e`. No modifica guion, cifras ni cálculos.
- Guion SRT SHA-256 `e3ead9717ba25ef4d71f5f8354d0454b0f9e28bec20b2b96a19b6070bcc88696`; renderer de producción SHA-256 `17dfcb74509d33f0a9ccd501eec2bee2b347399dfc621b3b6619e2789bee12d9`; modelo SHA-256 `14814774176cca3c83ebebbd00909bd62f6c5eeda4eaf767a32742168fb62ff1`. 14 escenas.
