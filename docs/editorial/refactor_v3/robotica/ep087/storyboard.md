# EP087 — Jacobiano y singularidades (preliminar Manim v3, sin audio)
## Contenido conservado del dossier aprobado
El modelo 2R plano, L₁=0,20 m y L₂=0,15 m, las ecuaciones del Jacobiano de posición, ejemplo q=(0°,90°) y velocidades 0,1/0,2 rad/s, det J y singularidades q₂=0 o π, segmento A=(0,16;0,10) m a B=(0,22;0,08) m en rama positiva y 100 muestras geométricas son exactamente los del dossier de referencia. No representa precisión física, dinámica ni control real. No se ha añadido movimiento tridimensional ficticio.
La visualización de la elipse de velocidades usa la imagen de la circunferencia unidad articular por J(q), conforme a Modern Robotics 5.4, sólo para ilustrar el descenso de rango; el barrido no integra dq/dt. La escala gráfica de los vectores es ampliada y constante en cada demostración; las direcciones son exactas.
## Propuesta de locución futura (no incluida en la preliminar)
1. **Gancho:** Mirá la punta. Al alinearse este brazo de dos articulaciones, deja de poder desplazarse horizontalmente de manera instantánea. ¿Por qué?
2. El Jacobiano transforma velocidades articulares en velocidad cartesiana. Sus columnas son las derivadas de la posición respecto de cada ángulo.
3. Con cero y noventa grados, y velocidades de cero coma uno y cero coma dos radianes por segundo, obtenemos menos cero coma cero cuarenta y cinco en equis y cero coma cero veinte en ye, metros por segundo.
4. **Regancho:** Fijate cómo se colapsa la elipse de velocidades. Cuando el segundo ángulo vale cero o pi, el determinante se anula: ambas columnas son colineales y queda una sola dirección instantánea.
5. Para este ejemplo, elegimos la trayectoria cartesiana interior entre A y B, manteniendo la misma rama positiva y lejos de la singularidad.
6. Recalculá cien puntos con cinemática inversa y directa. El error geométrico es menor que diez a la menos siete metros, pero no mide precisión física. El Jacobiano nos explica qué velocidades son posibles.
## Fuentes de auditoría
Lynch, K. M., Park, F. C. (2017). *Modern Robotics: Mechanics, Planning, and Control*. Cambridge University Press.
- https://modernrobotics.northwestern.edu/nu-gm-book-resource/velocity-kinematics-and-statics/
- https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-3-singularities/
- https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-4-manipulability/
- https://modernrobotics.northwestern.edu/nu-gm-book-resource/2-5-task-space-and-workspace/
Texto original: dossier EP087 v2 y robotica.py en directorio source de la preparación.
**Publicación:** no realizada, aprobación preliminar y revisión final requeridas.

## Límites renderizados (s)

```
MARK 1 0.000000 Gancho y fenómeno
MARK 2 6.291667 Construcción del Jacobiano
MARK 3 13.708333 Ejemplo numérico
MARK 4 21.250000 Singularidad y regancho
MARK 5 31.208333 Trayectoria cartesiana interior
MARK 6 37.416667 Validación geométrica
MARK END 44.083333
```
