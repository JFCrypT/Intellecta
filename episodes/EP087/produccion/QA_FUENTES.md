# EP087 v1.1 — revisión posterior a aprobación visual (28/12/2026)

**PASS teórico y numérico.** Fotogramas aprobados preservados; se coteja contenido de cada escena/lámina contra fuente primaria y ejemplo. La auditoría independiente previa se conserva en auditoria_previa.json.

| Escena/lámina | Fuente/ubicación | Dictamen y evidencia |
|---|---|---|
| 1 | [Modern Robotics §5.3](https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-3-singularities/) | PASS: J 2×2 de posición no twist 6×2; v=J qdot. |
| 2 | [Modern Robotics §5.3](https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-3-singularities/) | PASS: Derivación de las cuatro entradas; filas para x/y, columnas aporte unitario por articulación. Diferencias centrales error 6,564e−11. |
| 3 | [Modern Robotics §5.3](https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-3-singularities/) | PASS: v=(-0,045;0,020) m/s con q=(0,π/2), qdot=(0,1;0,2) rad/s. |
| 4 | [Modern Robotics §5.3](https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-3-singularities/) | PASS: det J=L1L2sin(q2), cero para q2=0 o ±π; extendido horizontal v_x=0, pérdida rango, no toda dirección. |
| 5 | [Modern Robotics §9.1–9.2](https://modernrobotics.northwestern.edu/chapters/chapter9/); [Modern Robotics cap. 6, IK analítica 2R](https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/) | PASS: p(s)=(1−s)A+sB, 0≤s≤1, adimensional, no tiempo. 100 muestras rama q2>0 min det 0,026816 m²/rad². |
| 6 | [Modern Robotics §9.1–9.2](https://modernrobotics.northwestern.edu/chapters/chapter9/); [Modern Robotics cap. 6, IK analítica 2R](https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/) | PASS: Err máximo discreto de 100 muestras 6,939e−17 m. No seguimiento físico ni garantía de seguridad mecánica. |

Procedimiento: cotejo de símbolos/unidades, hipótesis, límites y expresiones, cálculo independiente, comparación de SHA-256 con los 4/6 PNG aprobados y extremo del renderer. qa_post.py reproduce las verificaciones.
No recuperé documento de cátedra concreto de José para estas escenas. No se da por verificada concordancia exacta con la cátedra. No se fabricaron placas, no se hicieron ensayos físicos, ni se verificó control de motores ni se ejecutó ERC/DRC sobre un proyecto KiCad real. QA audiovisual pendiente, no publicación.
