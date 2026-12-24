# QA previo EP034

Reducción diferencial original vs transferencia PASS; polos ± verificados
Movimiento: PASS

6 PNG RGB 1080×1920, integridad SHA-256, 16 cues, duración provisional 67.92s. Sin voz ni montaje.

Concordancia indirecta con CS004 QA.md y REVISION_V21.md, Guía Diagrama de Bloques pp.1–3 y Ogata §2-2. Usa R,C,E,M y NG,NH,DG,DH; ejemplo original.

Mejora gráfica: sumador Σ, realimentación y serie explícitos.

- Cotejo directo Ogata, pp.17–23 (PDF pp.29–35) sobre diagramas y lazo cerrado. Ejemplo propio.

## Revisión didáctica (24/12/2026)
Seis escenas: transferencia C/R con condiciones iniciales nulas, paralelo como suma con signo de transferencias, producto en serie y despeje del lazo. Se explicita la convención de la cátedra NG,DG,NH,DH; signo + para realimentación negativa y − en positiva. Ejemplo G=6/(s+1), H=1 produce 6/(s+7), polo −7; positivo 6/(s−5), polo +5. Respuesta c(t)=6/7(1−exp(−7t)) para escalón unitario, igual a la solución de ċ+7c=6, verificada por solve_ivp frente a la solución analítica. PASS. Cotejo indirecto CS004 QA y revisión v2.1. Sin cambiar el modelo dibujado; una nota adicional introduce la regla para paralelo, con entrada común. Pendiente aprobación visual.
