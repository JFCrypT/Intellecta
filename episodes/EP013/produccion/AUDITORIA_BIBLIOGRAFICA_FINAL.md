# EP013 — Último cotejo bibliográfico y oficial
23/12/2026, 18:25 AR. Revisión solicitada explícitamente por el propietario. Corte v1.0, nueve PNG identificados en FOTOGRAMAS_SHA256.txt; se conservaron guion, imágenes y datos. No equivale a aprobación visual ni autoriza todavía narración.

| Escena | Cotejo | Dictamen |
|---|---|---|
| 1. Primos y recta | Manuscrito de 1859 y Bombieri, pp. 1–2: conexión entre conteo de primos y ceros; gancho no dice que nadie encontró prueba. Criba de 1 a 50 cotejada por división. | PASS |
| 2. Contar primos | Clay, manuscrito: π(x) ∼ x/ln x para x→∞, no igualdad en x finito. Ejemplo π(1000)=168; conteo ≤x. | PASS |
| 3. Zeta | Bombieri p. 2, NIST DLMF 25.2.1 y 25.2.11: serie y producto de Euler convergentes en Re(s)>1. DLMF 25.6.1: ζ(2)=π²/6. | PASS |
| 4. Continuación | DLMF 25.2(i): continuación meromorfa a C, un solo polo simple s=1. 25.6.4: ζ(−2n)=0, n=1,2,...; 25.6.1 confirma ζ(0)=−1/2 (0 no es cero trivial). | PASS |
| 5. Recta crítica | Bombieri p. 1 y DLMF 25.10(i): no triviales en 0<Re(s)<1, simetría; RH exige Re(s)=1/2 para todos. Diagrama muestra ejemplos y conjugados, no todos los ceros. | PASS |
| 6. Tres ceros | Tabla primaria de A. Odlyzko, primeros cien ceros: ordinadas positivas 14.13472514173469..., 21.02203963877155..., 25.01085758014568...; coinciden a seis decimales con el modelo. DLMF 25.10.1 sobre Hardy Z. Los cálculos previos de 45 cifras y tres cambios de signo sustentan muestras; no prueban universalidad. | PASS |
| 7. Error | Bombieri p. 4: RH equivale a π(x)=Li(x)+O(√x log x) para x→∞. Li en valor principal desde 0, consistente con SciPy expi(log x), π(1000)=168, Li(1000)≈177,61. La gráfica de diferencias no certifica una cota global. | PASS |
| 8. Anuncio | Nota original de Alpöge (20/11) acredita colaboración con Claude; comunicado conjunto Lean FRO/Mathlib Initiative 21/11 confirma compilación, igualdad del enunciado y verificación independiente. Sutherland (MIT, actualización 27/11) registra 175187 archivos y 17374215 líneas físicas en biblioteca original, 15531759 no vacías; cinco teoremas de cabecera con axiomas estándar propext, Classical.choice, Quot.sound, replay de 175187 módulos y verificadores independientes. 17 millones es aproximación de la biblioteca original, no de una sola prueba; no se afirma una ejecución propia de ella. | PASS |
| 9. Clay | Página oficial RH indica Active al cierre del 23/12. Comunicado oficial del 23/12 reconoce la prueba anunciada y formalmente verificada, distingue la comprensión humana y el proceso de evaluación/adjudicación. No se afirma premio ni se ignora la verificación formal. | PASS |

## Fuentes primarias consultadas nuevamente
- [Bombieri, enunciado oficial, pp. 1, 2 y 4](https://www.claymath.org/wp-content/uploads/2022/05/riemann.pdf).
- [Clay, manuscrito Riemann 1859](https://www.claymath.org/collections/riemanns-1859-manuscript/).
- [NIST, DLMF 25.2](https://dlmf.nist.gov/25.2), [25.6](https://dlmf.nist.gov/25.6), [25.10](https://dlmf.nist.gov/25.10).
- [Andrew Odlyzko, tabla original](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros2), [índice de tablas](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/).
- [Alpöge, anuncio original](https://alpo.ge/remark.pdf).
- [Lean FRO / Mathlib Initiative, verificación 21/11](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/).
- [Andrew Sutherland, MIT, verificación independiente con registros](https://math.mit.edu/~drew/grh/). Existe formalización abreviada posterior; el video habla expresamente de biblioteca original.
- [Clay, estado oficial](https://www.claymath.org/millennium/riemann-hypothesis/); [comunicado 23/12](https://www.claymath.org/news/millennium-prize-problems-update-2/).

Resultado: nueve de nueve escenas concordantes, sin correcciones teóricas o numéricas necesarias para el corte presentado. QA_PREPRODUCCION.json contiene resultados de pruebas propias previamente ejecutadas. Revalidar estado temporal antes de publicación. Aún se requiere visto bueno visual del propietario; no iniciar voz ni montaje.
