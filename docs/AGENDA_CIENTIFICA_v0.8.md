# Agenda científica prioritaria — 21/12/2026

## Problemas del milenio

Fecha de corte 21/12/2026. Revalidar antes de redactar y publicar. Separar el alcance exacto de cada resultado, verificación formal, revisión por pares, aceptación matemática y premio. No se verificaron personalmente los certificados Lean ni se leyeron íntegramente los manuscritos.

| ID | Problema | Estado a la fecha | Visualización original prevista |
|---|---|---|---|
| EP012 | Birch y Swinnerton-Dyer | 19/12: OpenAI anuncia igualdad de rangos sobre Q; Clay aún lo lista como no resuelto. La fórmula refinada del coeficiente principal queda abierta en general. Se reporta comprobación externa de Lean; no equivale a revisión por pares. | Puntos racionales de una curva elíptica, ley de grupo, orden de anulación de L(E,s). |
| EP013 | Hipótesis de Riemann | 20/11: anuncio de Alpöge de prueba formalmente verificada. Clay reconoce el anuncio el 04/12 y mantiene el problema activo. | Primos, función zeta, ceros no triviales y recta crítica. |
| EP014 | Navier–Stokes | 08/09: anuncio de OpenAI de singularidad en tiempo finito con fuerza externa suave, alternativas C/D; Clay lo mantiene activo. | Campo de velocidades y vorticidad ilustrativos; no representar una simulación como prueba. |
| EP015 | P vs. NP | Abierto. | Comparar búsqueda y verificación de soluciones. |
| EP016 | Hodge | Abierto. | Ilustración de ciclos algebraicos y clases de cohomología, con límites explícitos de la analogía. |
| EP017 | Yang–Mills y salto de masa | Abierto; resultados parciales no equivalen a demostrar salto de masa. | Campos y espectro de energías. |
| EP018 | Poincaré | Resuelto por Perelman (2002–2003), premio anunciado en 2010. | Lazos, simple conexidad y geometría de variedades; analogía 2D no es demostración 3D. |
| EP024 | IA y verificación formal | Explicar qué certifica Lean, qué no y cómo se evalúa el alcance de un enunciado. | Enunciado → prueba → kernel → revisión humana. |

Fuentes: Clay, listado https://www.claymath.org/millennium-problems/ ; comunicado 04/12 https://www.claymath.org/news/millennium-prize-problems-update/ ; Navier–Stokes https://openai.com/index/navier-stokes-solution/ ; anuncio Clay 11/09 https://www.claymath.org/news/navier-stokes-announcement/ ; BSD https://github.com/openai/math/blob/main/history.md (entrada 19/12) y https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/ ; contraste https://mathworld.wolfram.com/MillenniumPrizeProblems.html .

## Ciberseguridad industrial (OT)

Área permanente, con enfoque defensivo y ejemplos ficticios. Referencia inicial: NIST SP 800-82 Rev. 3 (final), https://csrc.nist.gov/pubs/sp/800/82/r3/final ; Rev. 4 figura como borrador inicial al consultar el 21/12. No afirmar que todo OT es infraestructura crítica ni que IT no requiere disponibilidad. Prioridades según riesgo, no una inversión universal de la tríada CIA.

| ID | Tema | Objetivo y recurso visual |
|---|---|---|
| EP019 | IT vs OT | Red de oficina y planta de agua; datos frente a control de procesos físicos. |
| EP020 | Complejidad de OT | Disponibilidad, seguridad física, requisitos temporales, legado, ventanas de mantenimiento y dependencias. |
| EP021 | PLC | Sensores, ciclo de lectura, lógica y actualización de salidas; ilustrar un ciclo típico, no universal. |
| EP022 | SCADA | Supervisión, alarmas, tendencias y consignas; diferenciar del control local del PLC. |
| EP023 | Infraestructura crítica | Servicios esenciales y consecuencias sistémicas; definición legal depende de jurisdicción. |
| EP025 | ICS | PLC, RTU, DCS, HMI, SCADA y proceso físico. |
| EP026 | Segmentación | Zonas y conductos, DMZ industrial, acceso remoto autorizado; sin instrucciones de intrusión. |
| EP027 | Protocolos industriales | Modbus y OPC UA, diferencias funcionales y mecanismos de seguridad según configuración. |
| EP028 | Safety vs Security | Riesgos accidentales y deliberados, protecciones independientes y defensa en profundidad. |

## EP011 — Transformada de Laplace

Guion de 12 escenas y renderer científico implementados. Señal causal f(t)=exp(−t) para t≥0 (tiempo expresado en segundos, tasa 1/s), transformada 1/(s+1) con Re(s)>−1. Mostrar ponderación exponencial, parte real del integrando, plano s y polo. Para funciones regulares en t≥0, L{f′}=sF−f(0+); para señales con impulsos en el origen se requiere explicitar otra convención. RC ideal con τ=1 s y estado inicial nulo: H(s)=1/(1+sτ), |H(jω)|=1/√(1+(ωτ)²), respuesta a escalón unitario 1−exp(−t/τ). No confundir transformada de Laplace con Fourier; evaluar sobre eje imaginario cuando la región de convergencia lo permite. No confundir F(s) de una señal con H(s) de un sistema.

Los gráficos son cálculos originales, no resultados experimentales. La voz nueva, validación ASR, revisión de calidad visual y licencia comercial siguen pendientes. Los episodios de matemáticas de actualidad y OT están en investigación editorial, no renderizados.

## Adenda v0.9

EP021 ampliado y EP029 añadido; ver guiones en `episodes/EP021/versiones/v0.9/` y `episodes/EP029/versiones/v0.9/`. IEC 61131-3:2025 define ST, LD, FBD y elementos SFC. PID en tarea periódica, unidades, discretización y límites. Ejemplo ficticio sin conexión a maquinaria.

EP011 sustituye el guion y renderer anteriores por 14 escenas, 84 s de vista previa. Incluye definición integral, propiedad de derivadas con condiciones iniciales, RC, despeje, fracciones parciales, inversa y polinomio RLC. Fuente: https://mathbooks.unl.edu/DifferentialEquations/laplace02.html . Para el ejemplo numérico se usa t en segundos, s en s⁻¹, RC=1 s y escalón de 1 V; la notación numérica omite unidades dentro de los exponentes y coeficientes.
