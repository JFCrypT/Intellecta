# Robótica matemática — último doble control Manim v2.0

30/12/2026, después de autorización condicionada. **PASS teórico y visual de EP085–087 y CS032. Máster audiovisual aún pendiente.**

## Fuentes primarias y bibliografía
- Lynch y Park, *Modern Robotics: Mechanics, Planning, and Control*, Cambridge University Press, cap. 4, 5 y 6; suplementos de los autores: [cinemática inversa de cadenas abiertas](https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/), [cinemática de velocidad y estática](https://modernrobotics.northwestern.edu/nu-gm-book-resource/velocity-kinematics-and-statics/), [singularidades §5.3](https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-3-singularities/), consultados nuevamente 30/12.

| Pieza | Cotejo teórico y visual |
|---|---|
| EP085 escenas 1–6 | Modelo 2R, q1 absoluto/q2 relativo, proyecciones, ejemplo (0°,90°) → (0,20;0,15) m, código NumPy ejecutado, trayectoria geométrica. 187 cuadros decodificados, 18 estados clave exactos. |
| EP086 escenas 1–6 | Alcance ideal 0,05 ≤ r ≤ 0,35 m; ley del coseno, atan2, dos ramas interiores (0°,90°), (73,74°,-90°); comprobación FK de ambas. 176 cuadros, 18 estados clave exactos. |
| EP087 escenas 1–6 | Jacobiano de posición, derivadas y producto J qdot, v=(-0,045;0,020) m/s, singularidades y dirección de movilidad perdida, trayectoria adimensional s en [0,1], misma rama. 196 cuadros decodificados de revisión corregida. |
| CS032 láminas 1–4 | Identidad byte a byte con originales aprobados, fórmulas, condiciones de alcance y singularidad, ejemplo y métrica geométrica coherentes. |

## Cálculo independiente
1000 configuraciones aleatorias; 2000 ramas de IK, FK contrastada con producto de matrices de rotación; error max FK 8,886e-17 m, IK 1,777e-16 m; diferencia central Jacobiano max 6,648e-11. Ejemplo de velocidad, rango en extremos y determinante L1 L2 sin(q2). Trayectoria 1001 muestras, residuo máximo 8,777e-17 m, det mínimo 0,026815993. El mínimo y máximo de radio se comprobaron también analíticamente para el segmento completo. Se ejecutaron bloques Python literales de las placas originales. No prueba física, ni control ni dinámica.

## Revisión visual y correcciones menores
Los 54 PNG de referencia coinciden en SHA; se inspeccionaron visualmente 18 escenas y las cuatro láminas. Se recorrieron los 559 cuadros decodificados de los tres previews, verificando texto superior e inferior, ausencia de cuadros vacíos, continuidad por escena y correspondencia con estados de referencia. MAE máxima de zonas estáticas menor que 1,781 (escala 0–255, diferencias de codificación). Se corrigió EP087/01: ambos ángulos evolucionan proporcionalmente a la velocidad articular ilustrada, de modo que la flecha coincida con la dirección tangente; error de diferencia central contra 3 J qdot ≤ 4,845e-11. EP087/05: etiqueta B apartada del eslabón. Mismas fórmulas, ejemplos, guion y alcance teórico. El QA posterior audiovisual del máster, voz y música existente sigue obligatorio. Los otros 17 ciclos aún no tienen el doble control final.
