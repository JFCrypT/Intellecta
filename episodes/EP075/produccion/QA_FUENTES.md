# EP075 v1.1 — revisión posterior a aprobación visual (28/12/2026)

**PASS teórico y numérico.** Fotogramas aprobados preservados; se coteja contenido de cada escena/lámina contra fuente primaria y ejemplo. La auditoría independiente previa se conserva en auditoria_previa.json.

| Escena/lámina | Fuente/ubicación | Dictamen y evidencia |
|---|---|---|
| 1 | [KiCad 9.0 Getting Started](https://docs.kicad.org/9.0/en/getting_started_in_kicad/getting_started_in_kicad.html) Basic Concepts and Workflow | PASS: Diagrama de flujo conceptual esquemático a PCB, sin fabricar. |
| 2 | [KiCad 9.0 Getting Started](https://docs.kicad.org/9.0/en/getting_started_in_kicad/getting_started_in_kicad.html) Wiring the Schematic; ley de Ohm | PASS: 5 V−2 V sobre 330 Ω: I=3/330 A≈9,09 mA, P=I²R=27,27 mW; supuesto Vf, comprobar componentes. Conector numerado y LED A/K. |
| 3 | [KiCad 9.0 Getting Started](https://docs.kicad.org/9.0/en/getting_started_in_kicad/getting_started_in_kicad.html) Annotation, Symbol Properties, and Footprints | PASS: Asignación desde esquemático y ERC antes de Update PCB from Schematic. |
| 4 | [KiCad 9.0 Getting Started](https://docs.kicad.org/9.0/en/getting_started_in_kicad/getting_started_in_kicad.html) Tutorial 3, Drawing a Board Outline y Routing Tracks | PASS: VCC, R1–D1, GND sin mezclar redes; seleccionar anchos y distancias por requerimientos de fabricación. Dibujo conceptual. |
| 5 | [KiCad 9.0 Getting Started](https://docs.kicad.org/9.0/en/getting_started_in_kicad/getting_started_in_kicad.html) Electrical Rules Check, Design Rule Checking | PASS: ERC y DRC comprueban reglas parciales; no son prueba de funcionamiento. |
| 6 | [KiCad 9.0 Getting Started](https://docs.kicad.org/9.0/en/getting_started_in_kicad/getting_started_in_kicad.html) Fabrication Outputs y Gerber Viewer | PASS: Plot Gerber, Generate Drill Files, inspección de salidas. No se generó diseño industrial real. |

Procedimiento: cotejo de símbolos/unidades, hipótesis, límites y expresiones, cálculo independiente, comparación de SHA-256 con los 4/6 PNG aprobados y extremo del renderer. qa_post.py reproduce las verificaciones.
No recuperé documento de cátedra concreto de José para estas escenas. No se da por verificada concordancia exacta con la cátedra. No se fabricaron placas, no se hicieron ensayos físicos, ni se verificó control de motores ni se ejecutó ERC/DRC sobre un proyecto KiCad real. QA audiovisual pendiente, no publicación.
