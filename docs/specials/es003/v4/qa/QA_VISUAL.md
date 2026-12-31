# ES003 v4 r5 — QA teórica, visual y estrategia
**PASS: versión exacta entregable para decisión humana.** MP4 silencioso por flujo de aprobación, no master ni publicación. 47,083333 s, 1130 fotogramas 540×960/24 fps renderizado nativo Manim 0.19, sin audio. Todos decodificados sin error; 47 muestras temporales inspeccionadas en cuatro contactos (incluye 0–7 segundos), primer frame exportado. Fuentes primarias reabiertas: arXiv 1706.03762, GPT-2 código, tiktoken (31/12/2026). Se verificó independientemente el toy con 34 aserciones y se conservaron storyboards de C01. Etiquetas didácticas adaptadas al nuevo texto «¿Es digital?» sin atribuirlas a un tokenizador real; idénticos pesos y cálculos del juguete v3.

## Segunda estrategia y contraste controlado
- ~0–1,5 s: dos terminales reciben el mismo texto y muestran resultados opuestos de dos reglas (máximo vs muestreo). No se cambia red, entrada ni parámetros.
- ~2–3 s: barra única de distribución compartida, 62,9% sí, 23,1% no, resto 14%; la incógnita emerge de esa contradicción: «¿Cómo salió no si sí ganaba?»
- ~5–12 s: texto se separa y pasa a coordenadas; Q4 consulta las cuatro K y produce puntuaciones reales; se plantea la causalidad.
- ~13–19 s: consulta viaja por cuatro posiciones, compuertas se abren y cambian los pesos; valores desaparecen entre estados discretos para no mostrar cifras antiguas sobre barras nuevas. La máscara de cada posición es exacta en los estados de lectura.
- ~19–24 s: suma geométrica cabeza-cola de cuatro términos A4j Vj, vector final exacto en el mismo sistema de coordenadas.
- ~25–31 s: se ven fluir señales por dos caminos residuales, LN y MLP con fórmulas y valores coherentes.
- ~32–36 s: seis logits compiten; transición a seis barras de softmax, con valores retirados durante el cambio (no se deforman caracteres), máxima destacada.
- ~37–42 s: misma distribución completa en una acumulada ordenada por ID; máximo elige sí, cursor u=0,85 cae en no. Ambos resultados reproducidos matemáticamente y el valor de u se aclara como ejemplo fijado.
- ~43–47 s: se añaden posibles tokens al texto y ambos prefijos nuevos llegan al nodo del modelo. No se vuelve al prefijo viejo ni se atribuye una segunda respuesta no calculada.

Se empleó 2D deliberadamente: dimensión real del toy = 2; añadir tercera coordenada sería adorno. Dinámica cuantitativa con 672/1129 pares adyacentes por encima del umbral de diferencia media 0,035, 107/167 en primeros 7 s. Máximo tramo casi estático 2,167 s, para lectura de fórmulas. El umbral mide cambio visual, no atractivo/retención; eso debe validarlo José y luego las métricas de cada red.

Correcciones respecto a renders intermedios: r2 cruces de flechas-rótulos y barra negativa resueltos; r3 actualización causal simultánea; r4 transición textual sustituida por FadeIn para evitar glifos de morph; r5 inspección final de los cuatro contactos, sin caracteres cuadrados, cruces significativos, valores superpuestos ni cortes. Mantener exacto MP4 hasta aprobación explícita. Si se aprueba, cerrar locución, synthwave local autorizado, subtítulos, QA audiovisual y publicación según orden principal; no hacer esos pasos anticipadamente.
