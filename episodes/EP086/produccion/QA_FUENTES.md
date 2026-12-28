# EP086 v1.1 — revisión posterior a aprobación visual (28/12/2026)

**PASS teórico y numérico.** Fotogramas aprobados preservados; se coteja contenido de cada escena/lámina contra fuente primaria y ejemplo. La auditoría independiente previa se conserva en auditoria_previa.json.

| Escena/lámina | Fuente/ubicación | Dictamen y evidencia |
|---|---|---|
| 1 | [Modern Robotics cap. 6, IK analítica 2R](https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/) | PASS: IK: solución cero, una o dos ramas en caso ideal 2R. |
| 2 | [Modern Robotics cap. 6, IK analítica 2R](https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/) | PASS: Corona radial [|0,20−0,15|;0,20+0,15]=[0,05;0,35] m. |
| 3 | [Modern Robotics cap. 6, IK analítica 2R](https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/) | PASS: Ley coseno c2=(x²+y²−L1²−L2²)/(2 L1 L2), para p=(0,20;0,15) da c2=0, q2=±90°. |
| 4 | [Modern Robotics cap. 6, IK analítica 2R](https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/) | PASS: atan2(y,x)−atan2(L2sin(q2),L1+L2cos(q2)) para primera articulación; cuadrantes preservados. |
| 5 | [Modern Robotics cap. 6, IK analítica 2R](https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/) | PASS: Dos soluciones (0°,90°), (73,739795°,−90°); sustitución FK recupera p. |
| 6 | [Modern Robotics cap. 6, IK analítica 2R](https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/) | PASS: Implementación analítica NumPy con sign=±1 explícito y rechazo alcance, pruebas 250 configuraciones/500 ramas, error 1,495e−16 m; no límites mecánicos. |

Procedimiento: cotejo de símbolos/unidades, hipótesis, límites y expresiones, cálculo independiente, comparación de SHA-256 con los 4/6 PNG aprobados y extremo del renderer. qa_post.py reproduce las verificaciones.
No recuperé documento de cátedra concreto de José para estas escenas. No se da por verificada concordancia exacta con la cátedra. No se fabricaron placas, no se hicieron ensayos físicos, ni se verificó control de motores ni se ejecutó ERC/DRC sobre un proyecto KiCad real. QA audiovisual pendiente, no publicación.
