# CS020 v2.0 · Integración numérica

- Revisión de claridad y utilidad para examen: títulos identifican rectángulos, trapecios, Simpson 1/3, error de integración y término integral PID; cada placa incluye definición, expresión matemática, condiciones y resultados de un ejemplo resuelto.
- Malla común de cuatro intervalos para f(x)=x² en [0,2] (h=0,5; integral 8/3): rectángulos izquierdo 1,75 y derecho 3,75, trapecios 2,75, Simpson 8/3; errores 11/12, 13/12, 1/12 y 0. Ejemplo PID: error lineal e(t)=1+t en [0,1] s y Ts=0,25 s; rectángulo izquierdo 1,375 rad·s y trapecio 1,500 rad·s.
- Fuente primaria NIST DLMF §§3.5(i–ii) https://dlmf.nist.gov/3.5 (trapecio, Simpson, errores). Cota de rectángulo proviene de |f(x)-f(x_i)| ≤ M1 |x-x_i| por teorema del valor medio e integración.
- Cotejo con chat de Cálculo Numérico (trapecios y Simpson para señales y aplicación al PID digital) y trabajo Arduino del usuario (integración trapezoidal). Fórmulas propias; no se reutilizaron ilustraciones ni código privado. Los valores ilustrativos no son parámetros de una planta real.
- verificar.py PASS: 25 casos, 75 comprobaciones de cotas, exactitud lineal para trapecios y cúbica para Simpson, mallas pares; comprobaciones independientes de resultados numéricos y errores de las nuevas versiones.
- 5 PNG RGB de 1080×1350, renderizados e inspeccionados; las nuevas líneas de resultado quedan por encima del pie sin superposición. Hashes exactos en FOTOGRAMAS_SHA256.txt y MANIFEST_REVISION.json. **Pendiente aprobación visual v2.0; no publicar.** La versión anterior queda sustituida para revisión.
