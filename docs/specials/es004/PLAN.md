# ES004 — Rust: ¿por qué el compilador evita errores antes de ejecutar?

Estado: **RESERVADO (planificación únicamente)**. Alta por José el 01/01/2027 23:26 ART. No activar producción, no renderizar, no generar voz, audio ni imágenes, no publicar ni alterar el itinerario hasta una orden expresa.

## Concepto
Pregunta conductora: ¿cómo permite Rust controlar memoria sin un recolector de basura obligatorio y bloquear determinados accesos inválidos antes de ejecutar?

- Gancho: la misma secuencia conceptual en C y Rust; en C un puntero a memoria liberada puede quedar colgante y su lectura es comportamiento indefinido; en Rust seguro el compilador rechaza una referencia que escaparía de la vida de su dato. Mostrar el contraste sin ejecutar código C con comportamiento indefinido ni inventar un resultado.
- Hilo narrativo: una cadena dinámica entra en memoria, su propietario cambia y los préstamos aparecen como vínculos temporales. Explicar ownership, move (String, no tipos Copy), borrowing compartido y mutable (reglas de aliasing del ejemplo), lifetimes y liberación al salir del alcance. 
- Regancho: dos préstamos compartidos pueden coexistir, pero no un préstamo mutable solapado en ese ejemplo. Mostrar el diagnóstico real del compilador, y corregirlo sin duplicar memoria.
- Resolución: Rust seguro evita referencias colgantes y carreras de datos cuando se cumplen sus invariantes; no garantiza ausencia de errores lógicos, fugas o deadlocks. Unsafe y FFI requieren respetar garantías adicionales. Conectar con firmware, sistemas embebidos y software de sistemas sin prometer rendimiento universal.
- Visual futuro: Manim, memoria como bloques, propiedad y referencias como flechas en movimiento, ámbitos de vida sobre línea temporal y transiciones al código compilado. 3D solamente si mejora comprensión. Duración orientativa 60–90 s, ampliable por claridad. Narración continua, pregunta, regancho y resultado.

## Fuentes oficiales preliminares
- [The Rust Programming Language, cap. 4.2: References and Borrowing](https://doc.rust-lang.org/book/ch04-02-references-and-borrowing.html)
- [The Rust Programming Language, cap. 10.3: Validating References with Lifetimes](https://doc.rust-lang.org/book/ch10-03-lifetime-syntax.html)
- [Rustonomicon: Ownership](https://doc.rust-lang.org/stable/nomicon/ownership.html)
- [The Rust Programming Language: Reference Cycles Can Leak Memory](https://doc.rust-lang.org/book/ch15-06-reference-cycles.html)

Al activar: benchmark temático independiente IG/TikTok; revisión técnica completa, ejemplos mínimos probados con rustc y verificación exacta de diagnósticos; guion, fotogramas y video preliminar para aprobación, después máster y QA audiovisual. No producir en esta etapa.
