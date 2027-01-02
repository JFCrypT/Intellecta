# ES004 — ¿Rust o Python? ¿En qué lenguaje se construirá la inteligencia artificial?

Estado: **RESERVADO (planificación únicamente)**. Alta por José el 01/01/2027 23:26 ART; ampliación en el mismo intercambio. No activar producción, ni generar videos, fotogramas, imágenes, voz o música, ni publicar ni alterar el itinerario hasta orden expresa.

## Planteo narrativo
Gancho: en abril de 2023 Bojan Tunguz sostuvo en Twitter que la inteligencia artificial general (AGI) se construiría con Python; Musk respondió «Rust», según las capturas contemporáneas reproducidas por CNCF. ¿Qué tiene Rust de especial? ¿Es posible que sea más rápido? El intercambio se presenta como opinión, no predicción confirmada ni anuncio. Identificados [mensaje inicial](https://x.com/tunguz/status/1649442898537254914) y [respuesta](https://x.com/elonmusk/status/1649603943033450496); X no fue accesible directamente en la búsqueda, comprobar el original antes de producción o atribuir explícitamente la evidencia a CNCF.

1. Comparación en pantalla: función, declaración de variables, tipos, mutabilidad y bucles para el mismo cálculo de producto escalar, y detalle de ownership/borrowing con String o Vec. Animar el dato viajando de ambos códigos al mismo resultado numérico.
2. Regancho: ¿qué pasa si multiplicamos el tamaño de los datos? Carrera visual de los programas y gráfico de tiempos medidos en el mismo equipo, en CPU, sin inventar cifras.
3. Experimento reproducible en tres variantes: CPython con bucle explícito, Rust compilado en release con bucle equivalente y Python/NumPy con operaciones vectorizadas como control. Misma entrada dinámica, tipos y precisión equivalentes (float64), comprobar resultados con tolerancias, número de hilos y optimizaciones declarados; calentamiento, repeticiones y mediana, separar tiempo de compilación y preparar datos fuera de la región medida, usar resultado para evitar eliminación del trabajo. No afirmar ventaja universal ni anticipar un factor de aceleración.
4. Explicar por qué ocurre: coste de ejecución de código CPython frente a código nativo especializado; las bibliotecas de Python pueden delegar cálculos a rutinas compiladas. Ownership, move y préstamos permiten a Rust seguro impedir referencias colgantes y carreras de datos bajo sus invariantes, sin recolector de basura obligatorio. No garantiza ausencia de errores lógicos, fugas o deadlocks; unsafe y FFI requieren cautelas.
5. Cierre aplicado a IA: Python es muy útil en investigación y orquestación, Rust puede aportar en inferencia, tokenización y servicios de baja latencia. Ejemplo real: Anthropic describe una migración de su Messages API de Python a Rust; reporta alrededor de 70 % menos CPU por solicitud y 20 % menos mediana del tiempo hasta el primer token. Es un resultado específico de esa infraestructura, NO una prueba de que el modelo de IA o una AGI esté implementado en Rust. No afirmar que Rust sea siempre más rápido.

Visual futuro: Manim dinámico, transición de código a ejecución, gráfico comparativo y animación de memoria y propiedad. 3D cuando ayude a la comprensión, nunca decorativo. Duración orientativa 60–90 segundos, ampliable si la explicación exige más. Narración con historia, pregunta, gancho y regancho; verificar dicción y teoría. En esta etapa no se genera ni ejecuta benchmark, no se prometen datos.

## Fuentes preliminares
- [CNCF, Rust + WebAssembly, 30/10/2023 (captura del intercambio)](https://www.cncf.io/blog/2023/10/30/rust-webassembly-building-infrastructure-for-large-language-model-ecosystems/)
- [Anthropic: Migrating our Messages API to Rust](https://www.anthropic.com/research/migrating-api-to-rust)
- [The Rust Programming Language: Ownership](https://doc.rust-lang.org/book/ch04-01-what-is-ownership.html), [References and Borrowing](https://doc.rust-lang.org/book/ch04-02-references-and-borrowing.html), [Lifetimes](https://doc.rust-lang.org/book/ch10-03-lifetime-syntax.html)
- [The Cargo Book: Profiles](https://doc.rust-lang.org/cargo/reference/profiles.html)
- [NumPy: What is NumPy?](https://numpy.org/doc/2.0/user/whatisnumpy.html)
- [The Rust Programming Language: Reference Cycles Can Leak Memory](https://doc.rust-lang.org/book/ch15-06-reference-cycles.html)

Al activar: benchmark temático independiente IG/TikTok, validar ejemplos con compilador real, mediciones reproducibles y revisión bibliográfica/técnica íntegra. Presentar versión exacta para aprobación antes de publicar. Mantener el flujo de reservas; no producir por estar registrado.
