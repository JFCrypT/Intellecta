# EP085 v3 — Cinemática directa de brazo plano 2R
## Preliminar integral para revisión, sin voz ni música
Formato 9:16, 540×960, 24 FPS. El máster final podrá ser 1080×1920/30 FPS, después de aprobar contenido y verificar audio, subtítulos y música autorizada.

| Inicio–fin aprox. | Visual / acción | Locución sugerida (ajustar a marcas reales al grabar) |
|---|---|---|
| 00,00–05,83 | Brazo móvil desde el primer cuadro, trayectoria de la punta y predicción. A 3,5 s: coordenadas 20 cm y 15 cm. | ¿Cómo sabés dónde termina el brazo? Dos ángulos determinan la posición de la punta: veinte centímetros y quince centímetros. |
| 05,83–13,67 | Regancho: solo gira la base, q₂ fijo en 90°; dos eslabones rígidos, q₁ absoluto desde x, q₂ relativo al primero. φ = q₁+q₂, ejemplo 30°+90°=120°. | Eslabones de veinte y quince centímetros. El primer giro se mide desde x; el segundo, respecto al primer eslabón. Su orientación suma ambos. |
| 13,67–22,88 | Posición diferente para separar proyecciones de cada eslabón, fórmulas de x e y progresivas, p=f(q). Modelo plano ideal. | Cada eslabón aporta dos proyecciones: cosenos para x, senos para y. Sumalas y obtenés la posición como función de los ángulos. |
| 22,88–30,38 | q₁=0°, q₂=90°, sustitución trigonométrica, coordenadas en m, orientación 90°. | Con cero y noventa grados, la punta queda a veinte centímetros en horizontal y quince en vertical. Su orientación es noventa grados. |
| 30,38–39,08 | Código NumPy del original, resaltado de ecuaciones, conversión q=(0,π/2) rad y salida ejecutada. | En NumPy, convertí primero los grados a radianes. Evaluá seno y coseno y devolvé ambas coordenadas. El código entrega el mismo resultado en metros. |
| 39,08–49,17 | Variación de ángulos, trayectoria de punta, directa vs. inversa y límites de cinemática. | Al variar los ángulos aparece una trayectoria geométrica. La inversa busca ángulos para una posición. Esto no modela motores ni fuerzas, ni predice precisión o seguimiento real. |

## Fidelidad
La propuesta v3 conserva los seis momentos y el modelo de las láminas/animaciones v2.0 aprobadas: el punto de origen del brazo, eslabones L₁=0,20 m y L₂=0,15 m, q₁ respecto del eje x y q₂ relativo al primer eslabón; ángulo absoluto φ=q₁+q₂; proyecciones para obtener x e y; p=f(q); sustitución q=(0,π/2) rad, p=(0,20;0,15) m y φ=90°; NumPy con deg2rad, cos y sin; trayectoria geométrica e introducción a cinemática inversa, con límites físicos. La pose intermedia (30°,90°) y la pose (30°,45°) son casos adicionales correctos, no cambios de modelo. No se simulan esfuerzos, dinámica, actuadores ni control de seguimiento.
 
## Fuentes primarias
- Kevin M. Lynch, Frank C. Park, *Modern Robotics*, Cambridge University Press, 2017, cap. 4 y cap. 5, [suplemento universitario del ejemplo 2R](https://modernrobotics.northwestern.edu/nu-gm-book-resource/velocity-kinematics-and-statics/): mapa de coordenadas articulares a configuración del extremo; ejemplo 2R.
- University of Illinois Urbana-Champaign, [Robotic Systems, Kinematics](https://motion.cs.illinois.edu/RoboticSystems/Kinematics.html): cinemática de robots planos nR, coordenadas por suma de ángulos y proyecciones.
- UIUC ECE470, [Introduction to Robot Dynamics, lámina 6](https://publish.illinois.edu/ece470-intro-robotics/files/2023/11/ECE470FA23RobotDynamics.pdf#page=6): referencia geométrica de un sistema plano de dos eslabones rígidos, q₂ relativo y orientación absoluta q₁+q₂.

La función fk() real extraída del archivo de animación se compara con 2.000 composiciones independientes de matrices homogéneas. Se comprueba también conservación de longitudes, 2.100 configuraciones a lo largo de las trayectorias del video y el código de ejemplo exacto ejecutado. Error máximo de origen de punta 1,46×10⁻¹⁶ m. El resultado visual para q₁=0° y q₂=90° es exactamente (0,20;0,15) m en el modelo. La salida textual de NumPy es [0.2  0.15].
