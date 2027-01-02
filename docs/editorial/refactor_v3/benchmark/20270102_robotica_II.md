# Jornada Robótica II · 02/01/2027 ART
Evidencia pública consultada hoy. Los índices de terceros no son dashboards de plataforma. No se reprodujeron todas las piezas; se cotejan descripciones/transcripción y datos disponibles. No inferir causalidad.

## Instagram
- @mae.academy [orientación de brazos 3D](https://pictame.com/en/discover/hashtag/mechatronics): 692.200 reproducciones estimadas. Descripción relaciona propósito industrial (orientación de gripper) con matriz yaw-pitch-roll. Guardados/compartidos N/D. No se pudo determinar la mediana de autor.
- Casos adyacentes registrados el 31/12: [máquina clasificación brazo](https://shorti.ai/en/v/instagram_DcHDThTInIg?src=share) ~4,9M; [brazo impreso 3D](https://picmany.com/popular/maker) 55,4K vs 4,3K robot escritorio. No son equivalentes a educación de orientación; no considerar experimentos de comparación controlada ni nuevos contadores.
- Carruseles, búsquedas específicas de orientación/cuaterniones/robótica: no se encontró evidencia suficiente con métricas 70/15/15 y todas las láminas. [@galaxies Wuji](https://picmany.com/galaxies) ejemplo adyacente de cuatro elementos visto el 31/12, 37K likes (excluidos del criterio), vistas/guardados/compartidos N/D. No declarar viralidad ni extrapolar composición a éxito.

## TikTok
| Referencia | Vistas | Guardados | Compartidos | Duración |
|---|---:|---:|---:|---:|
| [@the.synthetic.mind cuaterniones 23/11](https://ttanon.com/@the.synthetic.mind/video/7710517540274867463) | 35.200 | 887 | 222 | 20:57 |
| [@the.synthetic.mind Jacobiano 18/11](https://ttanon.com/@the.synthetic.mind/video/7708638018525056308) | 81.400 | 1.900 | 420 | 15:36 |
| [@cg_hitchhiker rotation rig 23/09](https://ttanon.com/@cg_hitchhiker) | 32.200 | 1.800 | 143 | 0:14 |
| [@the.synthetic.mind MPC 16/12](https://ttanon.com/@the.synthetic.mind) | 1.400 | 18 | 4 | 18:28 |

El [perfil TTAnon](https://ttanon.com/@the.synthetic.mind) informa mediana por post 5,3K vistas, 90 saves, 15 shares; cuaterniones 6,64×, tasas 2,52% guardados y 0,63% compartidos. El tutorial de rig tiene 5,59% guardados y 0,44% compartidos; no demuestra éxito del uso de una duración concreta. Transcripción de cuaterniones: teléfono como cuerpo cotidiano, dos órdenes con resultados distintos, pregunta de representación, producto a un lado que falla para un eje paralelo y luego producto sándwich. No copiar analogía/guion ni necesariamente ritmo de 21 minutos. Reel de nuestro ciclo usa gripper orientado a ranura y comparación de matriz con producto de quaternion. El contraste MPC con duración similar no prueba causalidad del tema.

Carruseles: búsqueda de posts fotográficos temáticos no dio resultados verificables específicos. Referencia de formato previa [@kitskenya](https://ttanon.com/@kitskenya), post de ciencia con componentes 24,2K vistas vs foto Arduino Mega 111; guardados/compartidos N/D, número de láminas no confirmado; evidencia débil, no equiparable.

## Métricas propias nativas, corte 02/01 ~08 ART
IG EP085 1437 vistas,11 guardados,1 share,12s promedio; EP086 219,4,0,4s; EP087 127,3,0,5s; CS032 28,0,0. TikTok Studio 80 posts: EP085 136 vistas, EP086 152, EP087 141 (1 comentario), CS032 148. Tabla TT no expone guardados/compartidos, N/D. Diferente antigüedad: no establecer ranking definitivo. No mezclar redes ni Reels con carruseles. Medir a 24/72h por tiempo desde publicación y formato; ponderar 70 vistas/15 guardados/15 compartidos, likes excluidos, renormalizar sólo con etiqueta explícita si faltan indicadores; no imputar cero.

## Cambios propuestos
- Fenómeno desde primer segundo: orientación en centro fijo; pinza asimétrica, mismo par de giros distinto orden, resultado visual inmediato. Conectar definición y matrices a una tarea tangible. Giro real 3D de ejes locales y de objeto, no simular una cinemática completa de robot.
- EP155 contraste θ=90° (yaw/roll iguales se compensan) con θ=0° (misma orden cambia orientación), sin confundir singularidad de orientación parametrizada con singularidad de manipulador.
- EP156 resolver secuencias de EP154 por Hamilton, mostrar acción y eje; q/−q equivalentes; evitar lenguaje engañoso de "cuatro ángulos".
- CS055 una ficha por idea, ejemplos numéricos y ejes proyectados, pregunta útil para guardar. Muestras actuales candidatas sin aprobación.
- Tipografía Inter previa, demostrada en scripts/preparar_fuentes.sh; DejaVu Sans actual en EP085 v3/manim, subtítulos ASS v4 y CS032 v4. Misma muestra móvil: Inter x-height 54px vs DejaVu 55px a 100px; titular 767 vs 889px a 62px (Inter más compacto 13,7%). Inter carece glifo ᵀ en archivo regular, DejaVu lo cubre; usar MathTex o fallback matemático explícito. Inter recomendada para prosa, no fórmulas sin QA. No afirmar evidencia causal a partir del historial cuando cambian guion, duración y tema.
- QA independiente: 4000 rotaciones aleatorias cotejadas con SciPy, ortogonalidad, determinante, acción quaternion, 2001 muestras de bloqueo. Errores máximos < 6,7e−16. Ver qa.py. Fuentes: [Lynch/Park, Modern Robotics ch3.2.1 I](https://modernrobotics.northwestern.edu/nu-gm-book-resource/3-2-1-rotation-matrices-part-1-of-2/), [II](https://modernrobotics.northwestern.edu/nu-gm-book-resource/3-2-1-rotation-matrices-part-2-of-2/), [SciPy from_euler](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.Rotation.from_euler.html), [as_euler](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.Rotation.as_euler.html), [from_quat](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.Rotation.from_quat.html). Numérica y diseño candidatos no implican QA de MP4 ni aprobación.

### Ampliación búsqueda 02/01
[TTAnon @reason4math](https://ttanon.com/@reason4math) registra «Euler rotations and gimbal lock» (13/03/2025) 85.200 vistas, 597 guardados, 172 compartidos, 4:06. Su mediana 175K: 0,49×, por lo que no es outlier exitoso para ese creador; sí evidencia temática y valor del ejemplo espacial. Otro clip explícito sobre matriz de rotación en [TTAnon Math Meme](https://ttanon.com/discover/what-is-math-meme) tiene sólo 919 vistas, 3 guardados, 0 compartidos (11/12/26). La temática matemática/3D y animación sola no bastan; priorizar desafío real, comparación y recompensa.
