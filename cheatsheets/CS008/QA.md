# CS008 — Compuertas lógicas · revisión privada v2

**Estado:** candidato comprobado, pendiente aprobación visual; 3 PNG 1080 × 1350 RGB (4:5); sin publicación.

## Verificación
- Lámina 1: AND, OR inclusiva, XOR exclusiva, NOT unaria. Símbolos ANSI dibujados mediante geometría y curvas Bézier, con entradas A/B azules y salida Y turquesa. Símbolo XOR con arco adicional; NOT triángulo e inversión en salida. Funciones Y=A·B, Y=A+B, Y=A⊕B, Y=¬A. Mini tablas enumeran 00,01,10,11 (NOT sólo 0,1).
- Lámina 2: NAND, NOR y XNOR como complementos de AND, OR, XOR, cada símbolo con burbuja de inversión; tabla general de 6 funciones binarias (24 combinaciones de valores). El test verifica los 24/24 valores, complementos, igualdad/desigualdad, y construye NOT/AND/OR utilizando exclusivamente NAND o exclusivamente NOR, demostrando su universalidad en lógica booleana. Lógica positiva y diferencia entre bit y tensión física explícitas.
- Revisión a resolución completa: forma D de AND/NAND; forma OR/NOR; arco XOR/XNOR; burbujas sólo en complementos/NOT; símbolos, expresiones y tablas completos. Los ocho símbolos de fórmula y operadores renderizados correctamente. No se especifican umbrales ni circuito integrado físico, sólo su función ideal.
- Cálculos/tablas generados a partir de las expresiones, no arte copiado.

## Referencias primarias
Hojas de datos oficiales de Texas Instruments para contraste de funciones, símbolos y tablas:
- [SN74HC08 (AND)](https://www.ti.com/product/SN74HC08), [SN74HC32 (OR)](https://www.ti.com/product/SN74HC32), [SN74HC86 (XOR)](https://www.ti.com/product/SN74HC86), [SN74HC04 (NOT)](https://www.ti.com/product/SN74HC04).
- [SN74HC00 (NAND)](https://www.ti.com/product/SN74HC00), [SN74HC02 (NOR)](https://www.ti.com/product/SN74HC02), [SN74HC266 (XNOR)](https://www.ti.com/product/SN74HC266), este último de drenador abierto; la lámina es una tabla lógica ideal, no esquema de aplicación del CI.
- TI, [How to Select Little Logic, SCYA049A](https://www.ti.com/lit/an/scya049a/scya049a.pdf), §4.1, descripción de funciones. Referencias utilizadas para verificación, no copia de diseños.

## Reproducibilidad
`python CS008/generar.py` y `python CS008/test_cs008.py` desde la raíz del lote. Pillow, NumPy, style.py común. MANIFEST.json identifica productos y fuentes. 

## Contraste con material de cátedra
Se comprobó la tabla de funciones lógicas del material de Técnicas Digitales I, Unidad 2, p. 6 del PDF (Campus Virtual). Se añadieron los siete símbolos rectangulares de notación IEC junto a los símbolos de contorno: &, ≥1, =1, 1 y la marca de polaridad invertida. Se respetan las expresiones y tablas de verdad originales, utilizando la nomenclatura XOR/XNOR equivalente a EXOR/NOR exclusiva. Se redibujaron desde código propio; no se reproducen las diapositivas. Prueba de las 24 entradas/salidas y los predicados IEC, más 3 PNG válidos. Se revisaron las tres láminas a 1080×1350. Pendiente aprobación visual explícita.
