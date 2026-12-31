# Matemática y circuitos · refactor v3

EP018 Poincaré (superficies 3D reales: esfera y toro; analogías 2D, teorema 3-variedad cerrada simplemente conexa, no prueba), EP031 Filtros activos (PB/PA Butterworth 2.º, cascada pasa banda, paralelo rechaza banda, 4 células Chebyshev), EP034 Álgebra de bloques (cascada, signos de realimentación, polos, prueba de equivalencia), CS014 Activaciones (cuatro láminas).

Manim CE 0.19.0, preliminares 540×960 a 24 fps sin audio, CS014 1080×1350. No publicados. Fuente exacta v2 SHA256 7ec79712589d8e75c916cf944c01bbab0ecd8c70ee9008e9732132571778ba9c. CS originales cotejadas byte a byte con ZIP, nuevo diseño matemático. Las simulaciones son ideales; no se afirma validación física. La animación de S2/T2 no es demostración de Poincaré.

Auditoría QA_MC.json contiene modelo de superficies y winding, KCL simbólica, comparación con scipy, magnitud y fase, Chebyshev con referencia a media potencia relativa a DC, polos y respuestas de lazo, derivadas centrales y jacobiano Softmax. Fuentes: Clay, Perelman, TI, MIT 16.06, PyTorch.

Reproducción: Manim CE 0.19, Numpy, SciPy, SymPy, Pillow y ffmpeg. Ejecutar individualmente las escenas EP018, EP031, EP034 en mat_circuitos_v3.py a resolución 540×960 y 24 fps; copiar los MP4 en videos/. Ejecutar python cs014.py, python qa_v3.py y python contacts.py.
