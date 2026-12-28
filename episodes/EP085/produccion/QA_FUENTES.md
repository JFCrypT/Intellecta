# EP085 v1.1 — revisión posterior a aprobación visual (28/12/2026)

**PASS teórico y numérico.** Fotogramas aprobados preservados; se coteja contenido de cada escena/lámina contra fuente primaria y ejemplo. La auditoría independiente previa se conserva en auditoria_previa.json.

| Escena/lámina | Fuente/ubicación | Dictamen y evidencia |
|---|---|---|
| 1 | [Lynch y Park, Modern Robotics, cap. 4](https://modernrobotics.northwestern.edu/nu-gm-book-resource/chapter-4-autoplay/); [Modern Robotics cap. 6, IK analítica 2R](https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/) | PASS: Posición de punta como función de coordenadas articulares. |
| 2 | [Lynch y Park, Modern Robotics, cap. 4](https://modernrobotics.northwestern.edu/nu-gm-book-resource/chapter-4-autoplay/); [Modern Robotics cap. 6, IK analítica 2R](https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/) | PASS: Dos eslabones rígidos 0,20 m/0,15 m. q2 relativo, orientación q1+q2. |
| 3 | [Lynch y Park, Modern Robotics, cap. 4](https://modernrobotics.northwestern.edu/nu-gm-book-resource/chapter-4-autoplay/); [Modern Robotics cap. 6, IK analítica 2R](https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/) | PASS: x=L1cos(q1)+L2cos(q1+q2), y=L1sin(q1)+L2sin(q1+q2), proyección independiente. |
| 4 | [Lynch y Park, Modern Robotics, cap. 4](https://modernrobotics.northwestern.edu/nu-gm-book-resource/chapter-4-autoplay/); [Modern Robotics cap. 6, IK analítica 2R](https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/) | PASS: FK(0,π/2)=(0,20;0,15) m, código probado. |
| 5 | [Lynch y Park, Modern Robotics, cap. 4](https://modernrobotics.northwestern.edu/nu-gm-book-resource/chapter-4-autoplay/); [Modern Robotics cap. 6, IK analítica 2R](https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/) | PASS: Grados convertidos a radianes antes de trigonometría NumPy; mismo modelo y ejemplo. |
| 6 | [Modern Robotics §9.1–9.2](https://modernrobotics.northwestern.edu/chapters/chapter9/); [Lynch y Park, Modern Robotics, cap. 4](https://modernrobotics.northwestern.edu/nu-gm-book-resource/chapter-4-autoplay/) | PASS: Trayectoria geométrica de posición bajo q variables, no predice fuerzas ni seguimiento físico. |

Procedimiento: cotejo de símbolos/unidades, hipótesis, límites y expresiones, cálculo independiente, comparación de SHA-256 con los 4/6 PNG aprobados y extremo del renderer. qa_post.py reproduce las verificaciones.
No recuperé documento de cátedra concreto de José para estas escenas. No se da por verificada concordancia exacta con la cátedra. No se fabricaron placas, no se hicieron ensayos físicos, ni se verificó control de motores ni se ejecutó ERC/DRC sobre un proyecto KiCad real. QA audiovisual pendiente, no publicación.
