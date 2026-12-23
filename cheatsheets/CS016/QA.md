# CS016 — Modelos de pequeña señal MOSFET / FET, candidato para aprobación
- Alcance: regiones, punto Q y gm, rd (modulación de canal), CS, CG, CD, E-MOS y D-MOS, JFET, representación de Thévenin del seguidor y carga por segunda etapa. Se explicita banda media y cuerpo unido a fuente; valores genéricos, equivalentes redibujados.
- Material de referencia: diapositivas Electrónica I sobre pequeña señal FET, puerta común y drenador común; Boylestad y Nashelsky, capítulo de amplificadores FET; apuntes de repaso. No se reproducen ilustraciones de clase.
- 216 comprobaciones matemáticas de KCL, ganancia e impedancias en las tres configuraciones, degeneración y equivalencia Norton–Thévenin; no se afirma ensayo SPICE/físico.
- Revisión visual: 10 páginas RGB, 1080×1350, identidad oficial; pendiente aprobación.

## Segundo cotejo (v2)
Diapositivas sobre FET pp.122–124 y NMOS pp.128–132; ejercicio de seguidor JFET–BJT, modelo h y Thévenin. Se explicita rds=rd, vgd=vi con drenador a tierra de CA, μ=gm·rds. Se añade el circuito incremental original y la malla, Av y Ro con hre=hoe=0, sin derivaciones adicionales en el puerto de base, RE como carga de emisor (retirada para Zo). Verificación independiente por KCL con fuente controlada y prueba de salida: 216 comprobaciones. Diez PNG RGB 1080×1350; sin datos privados ni medición.

## Auditoría teórica final v2.1
p1: aclarar región triodo con VOV>0 y cortocircuito de fuentes ideales de tensión DC (no todos los nodos). p6: Shockley en saturación para VGS(off)≤VGS≤0. p7: carga total R′L=RS||RL en ejemplo. Validación de esquemas gm·vgs D→S, rd, CS/CG/CD, polarización, Thévenin y cascada JFET–BJT con salida desde E y RE retirada. 400 comprobaciones independientes de KCL y Thévenin; 216 originales. No se agregó alcance. Láminas revisadas visualmente, sin aprobación editorial ni medición física.
Se precisa cortocircuitar cada fuente independiente ideal de tensión DC entre sus bornes y abrir las de corriente DC, conservando fuentes dependientes; VCC/VDD globales quedan a masa en CA.
