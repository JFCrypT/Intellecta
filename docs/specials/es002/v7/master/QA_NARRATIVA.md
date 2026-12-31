# ES002 v7 — verificación narrativa y matemática
Guion exacto autorizado el 31/12/2026: 228 palabras. Pregunta conductora única: por qué 23 personas bastan para que la probabilidad de coincidir supere 50%. Encadenamiento: desafío y paradoja → intuición errónea del propio cumpleaños → comparación controlada (mismas 23 personas) → imposibilidad de sumar probabilidades por solapamiento → cálculo complementario mediante regla de producto → resultados 23 y 57 → caso límite 366 → retorno a sala. No se usa una lista de conceptos independientes. Los bloques de voz terminan en límites sintácticos y el montaje se ajusta a la duración real, no al revés.
## Matemática (modelo de 365 días, sin 29/02)
- Fechas uniformes e independientes para los porcentajes; los pares no son mutuamente independientes. Eventos de coincidencia par a par son distintos de la hipótesis de independencia conjunta.
- 23 personas ofrecen 22 parejas con una persona fija. P = 1−(364/365)^22 = 5,857132526%.
- C(23,2)=253 parejas diferentes. El ejemplo 14/05 repetido es ilustrativo, no una estimación.
- Ana/Bruno igual y Bruno/Carla igual implica Ana/Carla igual. Los eventos se superponen y no se suman como disjuntos.
- P(todos distintos) = prod(i=0 a n−1) ((365−i)/365), P(al menos un par) = 1−P(todos distintos). Los factores son probabilidades condicionales.
- P22=47,56953077%; P23=50,72972343%; P57=99,01224593%. La curva computa cada n entero, no interpola como datos continuos.
- 366 personas con solo 365 fechas implican repetición por palomar, sin asumir equiprobabilidad o independencia.
- Calendario 3D: 12 meses reales de un año no bisiesto, 365 celdas. La asignación distinta inicial es un caso hipotético condicionado, no una muestra de experimentos independientes.
## Verificación
Las 17 pruebas históricas y 34.637 asignaciones exhaustivas de casos pequeños se volvieron a ejecutar; PASS. 12 comprobaciones de v6 mantienen valores; v7 no cambió el modelo numérico. Conteo exacto de 253 pares, 23 esferas y 365 celdas en fuente Manim. Se conserva apertura aprobada exacta; el resto temporizado con locución.
Bibliografía:
- MIT 6.436J, Fundamentals of Probability, Lecture 5, Example 3 (resultado complementario ≈0,4927 para 23).
  https://ocw.mit.edu/courses/6-436j-fundamentals-of-probability-fall-2018/491fa11552c94413806e5a09a9d6c237_MIT6_436JF18_lec05.pdf
- MIT 6.042J, Mathematics for Computer Science, ch.16 §16.3 y §16.5.
  https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/9907ae0740731964bce45d8fc06989d2_MIT6_042JF10_chap16.pdf

## Corrección mínima autorizada de locución
Tras retomas fallidas de «apenas llega al», se autoriza «es de apenas» (17:15 ART), sin alterar el dato 5,86 %, ninguna premisa ni el hilo. Se conserva el guion original y el definitivo, y se verifica el definitivo.

Se autoriza a las 17:34 ART expresar la certeza: «con 366 personas, es seguro que al menos dos comparten cumpleaños», bajo el modelo de 365 fechas sin 29/02, explícito en oración precedente. Se preserva alcance del palomar; sin premisa de equiprobabilidad o independencia.

## Resultado definitivo
235 palabras, duración 90,541667 s, 155,73 palabras/min. Voz Orpheus Rioplatense 1795, archivos completos sin truncar fonaciones. 11/11 bloques AAC PASS, cue 3 por sus dos subcláusulas verificadas. Corrección visual de superposición temporal de nombres y sincronía de resultados; certeza 366 reanimada en Manim. 2173 fotogramas, primeros 217 aprobados idénticos en RGB antes de subtítulos y escalado. Máster 1080×1920 24 fps (escalado Lanczos de animación nativa 540×960); AAC 256 kb/s 48 kHz estéreo. Portada es frame 0 exacto. Calidad audiovisual PASS; música CC0 existente, no generada, Aerobics Synth Wave, Pro Sensory, tramo continuo 10,000–100,541667s, cobertura CLAP histórica estricta, duck adicional 8dB en cue3 sólo para inteligibilidad. No se afirma audición humana. La última frase se aprobó como equivalente literal de certeza bajo las 365 fechas, sin requerir independencia/uniformidad.
