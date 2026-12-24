# QA previo EP033

Respuesta analítica/SciPy, sobreimpulso y pico PASS
Movimiento: PASS

6 PNG RGB 1080×1920, integridad SHA-256, 17 cues, duración provisional 75.73s. Sin voz ni montaje.

Concordancia indirecta con CS005/QA.md, fuentes TEO_CTR3, formulario p.1 y Ogata cap.5. Usa ξ, T, MO, tp; banda de establecimiento real sin equiparar aproximaciones.

- Cotejo directo Ogata, pp.161–168 (PDF pp.173–180) sobre sistemas estándar de primer y segundo orden. Ejemplo propio.

## Revisión didáctica (24/12/2026)
Seis escenas con ecuaciones, propiedades y pasos aplicados. K explícito, modelos de ganancia unitaria para el ejemplo; régimen subamortiguado restringido a 0<ξ<1. Modelo de primer orden K=1, T=0,5 s: polo −2 s⁻¹, c(T)≈0,63212. Modelo canónico segundo orden sin ceros ωn=4 rad/s, ξ=0,5: polos −2±j3,4641, ωd≈3,4641, tp≈0,90690 s, MO≈16,303 %. Simulación original SciPy y respuesta analítica: PASS; el último cruce de banda ±2% se acota entre t=2,019 y 2,020 s usando 20.001 muestras de 0 a 20 s. No presentar 4/(ξωn)=2 s como valor exacto de establecimiento. Cotejo indirecto CS005 y fuentes universitarias directas listadas en FUENTES.md. Pendiente aprobación visual.
