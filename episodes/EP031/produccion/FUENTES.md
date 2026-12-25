# Referencias
- MIT OCW https://live.ocw.mit.edu/courses/2-161-signal-processing-continuous-and-discrete-fall-2008/pages/syllabus/
- MIT OCW https://live.ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/

Concordancia con CS001: cascada PA/PB, ramas paralelas sumadas complejamente, Butterworth; ejemplos propios. Material docente y reporte del proyecto cotejados directamente en la revisión más reciente, según detalle al final.

Revisión didáctica: Texas Instruments, Active Low-Pass Filter Design, SLOA049D, https://www.ti.com/lit/an/sloa049d/sloa049d.pdf (cascada de etapas de orden inferior y selección Q individual); circuito Sallen–Key PB de segundo orden https://www.ti.com/tool/CIRCUIT060054 y PA https://www.ti.com/tool/CIRCUIT060053 ; ejemplo de pasa banda formado como cascada PB+PA https://www.ti.com/tool/CIRCUIT060055 . Se mantiene el modelo y la topología ya documentada por el cotejo de cátedra CS001 (no se reinterpreta el rechaza banda como cascada).

## Concordancia directa revisada
Material docente suministrado, «Filtros Activos 2026», pp. 19 y 24 (verificación de fórmulas gráficas): PB A=1 y aᵢ=ωc(R₁+R₂)C₁, bᵢ=ωc²R₁R₂C₁C₂; PA C₁=C₂: aᵢ=2/(ωcR₁C₁), bᵢ=1/(ωc²R₁R₂C₁²). Informe del proyecto de pasa-banda Chebyshev de octavo orden, pp. 10–12, tabla 4 y ecuaciones 1–17: sₙ=s/ωc, corte PA 3 kHz/PB 10 kHz y pares (2,1853; 5,5339), (0,1964; 1,2009) en cada rama. Se usan diagramas originales, no reproducciones del material privado. La primera demostración es Butterworth propio a 50/200 Hz; la última es una topología Chebyshev de referencia, no medición física. Los cortes son nominales según el informe, no se afirma que cada uno sea el borde a −3 dB del pasa-banda global. El informe utiliza los coeficientes tabulados; no se implica mismo Q para ambas secciones.
- TI, Analysis of the Sallen-Key Architecture, SLOA024B, secciones 3–4: https://www.ti.com/lit/an/sloa024b/sloa024b.pdf
- TI, Active Low-Pass Filter Design, SLOA049D, sección 6 y tablas normalizadas: https://www.ti.com/lit/an/sloa049d/sloa049d.pdf
