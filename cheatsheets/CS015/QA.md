# CS015 — Modelos de pequeña señal BJT, candidato para aprobación
- Alcance: linealización DC/CA, r_e, híbrido π, T, h y tres configuraciones CE, CB, CC, cálculo de los cuatro parámetros de amplificador. Se distingue β de α; simplificación de Early indicada; los dibujos constituyen equivalentes incrementales de banda media.
- Material de referencia: diapositivas Electrónica I sobre modelos y configuraciones, Boylestad y Nashelsky, *Electrónica: teoría de circuitos y dispositivos electrónicos* (capítulos de BJT y amplificadores), apuntes de repaso. Redibujos propios; no se reutilizaron ilustraciones.
- Ejemplos genéricos y comprobaciones por KCL en CE con y sin degeneración, CB, CC y Zout con fuente de prueba. Las hipótesis de banda media y fuente ideal quedan explícitas.
- 270 verificaciones numéricas en verificar.py (18 conjuntos x 15 igualdades).
- Revisión visual: 10 páginas, 1080×1350, RGB, identidad oficial, sin recortes detectados; no se afirma aprobación editorial ni experimento físico.

## Segundo cotejo (v2)
Diapositivas de pequeña señal, pp.70–76 (polarización fija/divisor, modelo r_e, impedancias), pp.77–81 (colector común con resistencia de salida finita). Se incorporó procedimiento DC y CA para ambas polarizaciones con dos esquemas originales y aproximación rπ≈βre para β grande, conservando relación exacta rπ=(β+1)re. Se incluyen ro, RE y RL en colector común con colector a masa de CA; carga retirada para Zo. Modelos y fórmulas verificados por KCL independiente: 270 comprobaciones. Diez PNG RGB, 1080×1350.

## Auditoría teórica final v2.1
p1–2: declarar βac≈βdc=β como aproximación del modelo r_e, necesaria en el ejemplo de rπ y re. Todas las conexiones verificadas para NPN; diagramas híbrido π, T, h, CE, CB, CC, polarización fija y divisor; fuente gm·vπ C→E y αie C→B, signo de hre, hfe·ib C→E y ro C–E correctos. 500 comprobaciones independientes de KCL CE y CC con ro finita y CE sin bypass; 270 comprobaciones existentes. No se agregó alcance. Láminas revisadas visualmente, sin aprobación editorial ni medición física.
Se precisa cortocircuitar cada fuente independiente ideal de tensión DC entre sus bornes y abrir las de corriente DC, conservando fuentes dependientes; VCC/VDD globales quedan a masa en CA.
