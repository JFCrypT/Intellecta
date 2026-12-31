# Métodos matemáticos v3.0

Tres videos preliminares completos, Manim 540×960 a 24 fps, sin música ni narración. CS012 cuatro placas estáticas 1080×1350. No publicación. El diseño 2D es deliberado: son funciones de una variable y un circuito plano, para el cual la precisión matemática/eléctrica prima sobre la ornamentación 3D.

## EP007 Descenso por gradiente
1. Pregunta conductora: «¿Cómo aprende un parámetro?». La pérdida original J(w)=(w−2)² está visible desde el primer cuadro; w₀=−1, J=9. El marcador avanza por la curva exacta, dejando las muestras de cada actualización. Se ve el mínimo w*=2 y los primeros cuatro pasos.
2. Gancho conceptual: minimizar J, no desplazamiento arbitrario. La recta tangente exacta en w=−1 ilustra la pendiente negativa. J′(w)=2(w−2), J(2)=0.
3. Regancho: ¿cuánto avanzar? wₖ₊₁=wₖ−ηJ′(wₖ), η=.2. Primera actualización −1−.2(−6)=.2; segunda .92.
4. Magnitud del error calculada por iteración, eₖ=−3(1−2η)ᵏ; para η=.2 decrece con factor .6.
5. Comparación simultánea de |error| para η=.2, .9 y 1.1 (misma condición inicial), colores y leyenda; factor de error firmado .6, −.8, −1.2; el último diverge. En la curva absoluta no se ve cambio de signo, por eso se dice «oscila» a partir del factor firmado, no del gráfico absoluto.
6. Resolución: |1−2η|<1 implica 0<η<1 para esta parábola; no regla universal. Definir pérdida, gradiente, actualización, comprobar error y gradiente.

## EP010 Newton–Raphson
1. Pregunta: «¿Una recta encuentra √2?». Función exacta f(x)=x²−2, raíz positiva señalada; paso inicial x₀=2 y una tangente baja hasta el eje x en 1,5.
2. Fórmula xₙ₊₁=xₙ−f(xₙ)/f′(xₙ), con f′(x)=2x. x₁=2−2/4=1,5.
3. Repetición: se construye otra tangente exacta y se proyecta al gráfico; x₂=17/12.
4. Regancho visual: ampliar la escala cerca de √2. Se mantienen la función y sus unidades; x₃≈1,414216, x₄≈1,414214.
5. Error absoluto en escala log₁₀; convergencia cuadrática local con raíz simple, suficiente regularidad y buen inicio. Cuarto error <2×10⁻¹².
6. Cierre: f′≠0 antes de actualizar; residuo |f(xₙ)|≤ε, control del tamaño de paso y límite de iteraciones. No garantizan convergencia global.

## EP011 Laplace aplicado a RC
1. Pregunta: «¿Por qué tarda en cargar?». Respuesta exponencial del modelo RC en curva temporal; pulso recorre la curva exacta, marcador al 63,2% en t=.1 s.
2. Transformada unilateral F(s)=∫₀^∞f(t)e⁻ˢᵗdt donde converge. Cambia EDO a ecuación algebraica, luego inversa.
3. Circuito eléctrico exacto: fuente ideal +1 V de escalón, R=1 kΩ serie, C=100 μF, vC como salida, inicialmente descargado. Se anima un marcador de dirección de corriente sobre los conductores y el resistor, hasta la placa superior; no atraviesa el dieléctrico. Ley de mallas y RC dvC/dt+vC=vᵢ.
4. Derivada transformada sVC(s)−vC(0⁻), escalón 1/s, (0,1s+1)VC(s)=1/s. Diagrama de transferencia H=VC/Vi=1/(1+0,1s), condiciones iniciales nulas.
5. Regancho algebraico: fracciones parciales VC=1/s−1/(s+10); inversa vC(t)=1−e⁻¹⁰ᵗ para t≥0.
6. Cierre: vuelve el gráfico completo con valor final 1 V, τ=RC=.1 s, vC(.1)=.632 V y condición inicial 0 V. Modelo ideal, no medición.

## CS012 Criptografía
Cuatro placas fieles a las originales: (1) cifrado simétrico y asimétrico con claves, diagramas y ejemplos AES-GCM/RSA-OAEP; (2) AEAD, función hash, MAC y firma con propiedades y límites; (3) DH formal, intercambio de valores públicos, secreto derivado con HKDF y necesidad de autenticación; (4) ejemplo numérico exacto con p=23, g=5, a=6, b=15, A=8, B=19, s=2. Se enfatiza que solo es didáctico.
