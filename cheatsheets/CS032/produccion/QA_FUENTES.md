# CS032 v1.1 — revisión posterior a aprobación visual (28/12/2026)

**PASS teórico y numérico.** Fotogramas aprobados preservados; se coteja contenido de cada escena/lámina contra fuente primaria y ejemplo. La auditoría independiente previa se conserva en auditoria_previa.json.

| Escena/lámina | Fuente/ubicación | Dictamen y evidencia |
|---|---|---|
| 1 | [Lynch y Park, Modern Robotics, cap. 4](https://modernrobotics.northwestern.edu/nu-gm-book-resource/chapter-4-autoplay/); [Modern Robotics cap. 6, IK analítica 2R](https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/) | PASS: FK y orientación; ejemplo 0°,90°→(0,20;0,15) m. |
| 2 | [Modern Robotics cap. 6, IK analítica 2R](https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/) | PASS: IK dos ramas y alcance radial, c2 y atan2; q ejemplos confirmados. |
| 3 | [Modern Robotics §5.3](https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-3-singularities/) | PASS: Jacobiano y det J; q2=0, ±π, pérdida rango; cálculo velocidad verificado. |
| 4 | [Modern Robotics §9.1–9.2](https://modernrobotics.northwestern.edu/chapters/chapter9/); [Modern Robotics cap. 6, IK analítica 2R](https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/) | PASS: p(s), q(s), error máximo discreto de 100 muestras, no tiempo físico ni hardware. |

Procedimiento: cotejo de símbolos/unidades, hipótesis, límites y expresiones, cálculo independiente, comparación de SHA-256 con los 4/6 PNG aprobados y extremo del renderer. qa_post.py reproduce las verificaciones.
No recuperé documento de cátedra concreto de José para estas escenas. No se da por verificada concordancia exacta con la cátedra. No se fabricaron placas, no se hicieron ensayos físicos, ni se verificó control de motores ni se ejecutó ERC/DRC sobre un proyecto KiCad real. QA audiovisual pendiente, no publicación.
Cuatro láminas exactas; sin audio/música. Caption espejo en CAPTION.txt.
