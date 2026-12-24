# CS005 — QA v2.0

Aprobada visualmente por el propietario 23/12/2026, 00:44:52 AR. Cotejo final ejecutado 24/12/2026: PASS.

Fuentes de cátedra: TEO_CTR3 – Respuesta Temporal, §§ 4–7; Formulas.pdf p. 1; Guía – Sistemas de Primer Orden y Guía – Sistemas de Segundo Orden; Ogata cap. 5. Se adoptan T, C/R, ξ, M(s), MO, t_p, t_s. Modelo estándar K=1, generalización con ganancia K explícita. Discrepancia entre material teórico (4/(ξωn), banda ±2 %) y formulario (4,6/(ξωn), presentado como criterio 2 %): se exponen por separado como aproximaciones y se pide verificar banda real; no equivalencia exacta. MO adimensional, MO% por 100, inversión de MO, oscilaciones completas por piso. Ejemplo propio ξ=.5, ωn=4, ωd≈3.464, tp≈.907, MO≈.163, ts≈2 o 2.3; controles matemáticos pass. Se conservan comprobaciones analíticas/SciPy de la versión anterior para las curvas y polos; cambio de notación no cambia valores.

Se generaron 5 PNG originales en formato 1080×1350 RGB; inspección visual del conjunto, integridad y SHA-256 en MANIFEST_REVISION.json. Sin imágenes ni datos privados reproducidos. No prueba experimental.

Páginas exactas del material cotejado: TEO_CTR3 pp. 4–5, 8, 12–15; Formulas.pdf p. 1.

## QA de reproducción final (24/12/2026)

Cinco PNG regenerados, 5/5 coincidencias exactas de bytes y SHA-256 frente a manifiesto y aprobación visual. RGB 1080×1350, decodificación íntegra. Pruebas analíticas vs. scipy.signal.step: 501 valores de primer orden, máximo error absoluto 1,11e-15; cinco amortiguamientos de segundo orden (0,15; 0,25; 0,5; 0,8; 0,95), 501 valores cada uno, máximo 2,22e-15. Inversión de MO consistente <1e-12. Ejemplo de lámina 5: ωd=3,4641016, tp=0,90689968 s y MO=0,16303353. Sin cambios materiales de las láminas aprobadas.
