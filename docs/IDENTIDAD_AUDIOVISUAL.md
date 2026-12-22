# Identidad audiovisual y duración

## Marca inicial: doble L

Recursos oficiales suministrados por el titular. Se conservan como PNG originales, sin recortar ni recomprimir:

| Recurso | Uso | Dimensiones | Bytes | SHA-256 |
| --- | --- | ---: | ---: | --- |
| [Imagen de perfil](../assets/identidad/Intellecta_Imagen_Perfil.png) | Perfil y marca en renders nuevos | 1254 × 1254 | 724960 | `0de2930fa291df64b81b700b6eb2a2ee2be2fe855ac82f4b26dc3e71018e364b` |
| [Publicación inaugural](../assets/identidad/Intellecta_Publicacion_Inaugural.png) | Pieza vertical de presentación | 941 × 1672 | 957134 | `ef976cddeb87c3626313d025afc54971a7705ba2da1ff2bb3bb6d6bc34877fbb` |

La doble L es el punto de partida, no una restricción permanente de diseño. Los renderers actuales de PID, RC/RL/RLC y Laplace comparten el encabezado que muestra una copia escalada del perfil sin recorte. La pieza inaugural no se incrusta en el video. La actualización no altera los MP4 existentes ni implica publicación en una red. Solo los recursos oficiales de marca se guardan en esta carpeta; los renders de episodios, sus audios y los modelos pesados siguen fuera de Git.

## Política vigente v0.10

Synthwave instrumental variada, retrofuturista, dinámica y luminosa. Se descartan las cortinas v0.7–v0.9 para publicación; permanecen como evidencia histórica y recurso de pruebas de software. Priorizar pistas profesionales con derechos comerciales verificados para Instagram y TikTok, sin nuevas suscripciones. Alternar pistas y evitar repeticiones consecutivas; registrar título, autor, licencia, URL de origen, versión, atribución, fragmento, ajustes y evaluación de mezcla. No usar música sin licencia comprobada ni asumir que una licencia evita reclamos automáticos. Mantener la voz masculina rioplatense por encima de la música; ducking, control de pico y escucha del montaje completo.

Divulgación antes que clase: gancho visual inmediato, una idea central, ecuaciones indispensables y no más de dos expresiones principales por escena como pauta inicial. Mostrar la definición cuando es relevante y explicar el beneficio mediante un ejemplo visual. Evitar derivaciones exhaustivas, pantallas densas y duración artificial. Guion y narración antes del montaje definitivo.

EP011 v0.10: ocho escenas, 48 s nominales antes de ajustar a voz; definición integral, regla de derivación con estado inicial nulo, RC, despeje algebraico, curva temporal, polinomio RLC y respuesta frecuencial. No se ha generado nueva voz ni montaje definitivo.

Ver [catálogo musical candidato](MUSICA_SYNTHWAVE.md).

## Historial de decisiones

Antecedente v0.9 (21/12/2026): narrador masculino rioplatense sin clonación, cortina instrumental original y subtítulos. La música es un componente de producción, no un sustituto de la voz. El módulo `src/audio/musica.py` sintetiza una cortina electro-funk a 128 BPM, centro tonal mayor, bajo sincopado, bombo, caja, hi-hats y stabs de sintetizador sin muestras de terceros. Reemplaza las versiones v0.7 y v0.8 por falta de energía percibida por el propietario. La envolvente de actividad vocal atenúa el fondo, con anticipación y liberación suavizadas. Se conserva la voz como prioridad. Objetivo inicial de narración alrededor de −16 LUFS y música 18–24 dB por debajo durante el habla; medir y ajustar perceptivamente. El montaje aplica loudnorm con techo objetivo −1,5 dBTP, pero debe comprobarse el pico del AAC final. No se afirma una aprobación perceptiva ni garantía de ausencia de reclamos automatizados.

## Duración

Buffer documenta 3 s a 15 min para Reels y 3 s a 10 min para TikTok; la API de Meta documenta mínimo 3 s. TikTok Creator Rewards exige contenido original de más de un minuto, además de otros requisitos y disponibilidad regional. No se presupone elegibilidad argentina. Revalidar límites de cuenta e integración al lanzamiento.

Objetivos editoriales, no límites de plataforma: curiosidades 20–40 s, conceptos 40–60 s, ingeniería 60–90 s, temas complejos 90–120 s. EP001 y EP002 apuntan a 65–90 s. La duración final depende de tomas reales y del tiempo necesario para comprender gráficos; no agregar relleno. Los casos históricos conservan su intervalo de validación 25–55 s. Las revisiones admiten hasta 120 s; la planificación reserva al menos 5,5 s por escena para lectura. Ajustar tras escucha y revisión móvil.

## Referencias consultadas

- Meta, especificaciones Reels: https://www.postman.com/meta/instagram/documentation/6yqw8pt/instagram-api
- Buffer, requisitos de video: https://support.buffer.com/articles/sharing-videos-through-buffer-LOe2p2rnAI
- TikTok, Creator Rewards: https://support.tiktok.com/es/business-and-creator/creator-rewards-program/how-is-the-creator-rewards-program-different-from-the-tiktok-creator-fund
- Jonny Hyman, Veritasium Scores: https://jonnyhyman.com/projects/music/veritasiums — criterio de acompañamiento emocional sin distraer del aprendizaje.
- Epidemic Sound, catálogo Science Experiments: https://www.epidemicsound.com/music/themes/technology/science-experiments/ — referencia descriptiva de electrónica ambiental, pulsos y synthwave; no se descargaron ni reutilizaron pistas.

Se consultaron descripciones y documentación, no se realizó análisis acústico directo de videos ajenos ni se midieron sus métricas. La cortina propia es experimental.

Referencia complementaria: Epic Mountain, Electro Smog (banda sonora de Kurzgesagt), https://www.youtube.com/watch?v=rausYiL8qo4 — música creada para divulgación y protegida; no se reutiliza. Solo se analizaron descripciones y créditos, no el audio directo. La nueva mezcla se midió con voz histórica; ver evidencias/v0.8/mezcla.json.

## Revisión v0.9

Referencias de groove y energía (descripciones y créditos, no escucha directa): Kevin MacLeod, Digital Lemonade, 120 BPM, https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1700010 ; Cipher, 150 BPM, https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100844 . Ambas CC BY 4.0 según ficha del autor; no se descargaron ni incorporaron. Ejemplo de divulgación con créditos de MacLeod: Concept of Sound Explained, https://www.youtube.com/watch?v=ElSfNvDkiwo . No se infiere eficacia ni retención de esas pistas. Se mantiene música propia como candidata y se exige evaluación perceptiva.

El guion científico y la voz deben determinar el ritmo de la animación. Las ecuaciones centrales deben renderizarse como notación matemática real, en tamaño legible y con desarrollo paso a paso. La vista previa sin voz no es producto final.
