# CS002 — Amplificadores operacionales

**Estado:** cuatro láminas originales, candidatas verificadas técnicamente y revisadas visualmente; **pendiente de aprobación de José. No publicar.** No se copiaron gráficos ni textos de las referencias: dibujos con conexiones vectoriales trazadas por código, logotipo y paleta Intellecta de la plantilla común.

- Salida PNG RGB 1080 × 1350 (4:5), 4 imágenes. Cada archivo fue abierto, verificado y revisado visualmente en resolución completa. Cabeceras, títulos, diagramas, fórmulas, rótulos y pie dentro de márgenes; se corrigió una superposición inicial entre título y rótulos de realimentación.
- Cada circuito respeta alimentación y tierras: el modelo general muestra ±Vs; los esquemas de aplicación omiten pines de alimentación y lo indican explícitamente. La igualdad aproximada V+≈V− se condiciona a realimentación negativa y operación lineal; la corriente de entrada aproximada a cero corresponde al modelo ideal. Saturación y límites reales se advierten. El comparador está en lazo abierto (no usa la hipótesis de igualdad); se propone comparador dedicado. 
- Inver.: KCL en nodo inversor impone Vo=−Rf/R1 Vi. No inversor: divisor Rg y Rf, Vo=(1+Rf/Rg)Vi. Seguidor: salida realimentada directamente a −, entrada en +. Sumador: las dos resistencias conectan al nodo inversor, Vo=−Rf(V1/R1+V2/R2). Diferencial: R1→−, R2 realimentación, R3→+, R4 a referencia; al igualar R2/R1=R4/R3=k se obtiene k(V2−V1).
- Integrador: C en realimentación, R en entrada; transferencia −1/(RCs) para CI nula; respuesta temporal con Vo(0) e integral entre 0 y t. Derivador: C en entrada, R en realimentación, −RCs; limitación práctica de banda explícita. Conversor I-V: corriente hacia nodo inversor, signo −R·Ii.
- Prueba independiente `verificar_cs002.py`: 100 simulaciones nodales complejas con fuente controlada Aol=10¹⁰, incluyendo resistencias/relaciones y frecuencias distintas; error relativo máximo 1,00005×10⁻⁸ frente a ecuaciones ideales. Dos pruebas de signo del comparador. No equivale a simulación SPICE del componente ni ensayo físico.

## Fuentes primarias consultadas

- Texas Instruments, *Handbook of Operational Amplifier Applications*, SBOA092B: https://www.ti.com/lit/an/sboa092b/sboa092b.pdf — principios y configuraciones, amplificadores, sumador/diferencial, integrador/derivador.
- Texas Instruments, *AN-31 Amplifier Circuit Collection*, SNLA140D: https://www.ti.com/lit/an/snla140d/snla140d.pdf — topologías y aplicaciones.
- Texas Instruments, *Integrator circuit*: https://www.ti.com/tool/CIRCUIT060027 — realimentación resistiva para fijar punto de funcionamiento DC en integrador.
- Texas Instruments, *Noninverting amplifier circuit*: https://www.ti.com/tool/CIRCUIT060022 — alta impedancia de entrada y topología.
- Texas Instruments, *Inverting amplifier circuit*: https://www.ti.com/tool/CIRCUIT060023 — topología e hipótesis de referencia.
- Texas Instruments, *LMC6482/4 CMOS Rail-to-Rail Input and Output Operational Amplifiers data sheet*, SNOS674J: https://www.ti.com/lit/ds/symlink/lmc6482.pdf — límites de rango común, excursión y cargas.
- Texas Instruments, *Op Amps used as Comparators—is it okay?*: https://e2e.ti.com/blogs_/archives/b/thesignal/posts/op-amps-used-as-comparators-is-it-okay — precauciones para uso en lazo abierto y conveniencia de comparador.

## Reproducibilidad

```bash
python cheat-sheets-reserva/CS002/generar_cs002.py
python cheat-sheets-reserva/CS002/verificar_cs002.py
```

Ver `MANIFEST.json` para hashes exactos de los cuatro PNG y resultados de QA. Requiere Pillow y NumPy y plantilla común `style.py` con marca y tipografía vigentes. Productos gráficos privados; no subirlos a GitHub.
