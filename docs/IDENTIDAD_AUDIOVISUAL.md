# Identidad audiovisual y duración

## Marca vigente: doble L

Recursos oficiales suministrados por el titular. Se conservan como PNG originales, sin recortar ni recomprimir:

| Recurso | Uso | Dimensiones | Bytes | SHA-256 |
| --- | --- | ---: | ---: | --- |
| [Imagen de perfil](../assets/identidad/Intellecta_Imagen_Perfil.png) | Perfil y marca en renders nuevos | 1254 × 1254 | 724960 | `0de2930fa291df64b81b700b6eb2a2ee2be2fe855ac82f4b26dc3e71018e364b` |
| [Publicación inaugural](../assets/identidad/Intellecta_Publicacion_Inaugural.png) | Pieza vertical de presentación | 941 × 1672 | 957134 | `ef976cddeb87c3626313d025afc54971a7705ba2da1ff2bb3bb6d6bc34877fbb` |

La doble L se mantiene en los episodios nuevos hasta una nueva decisión del titular. Los renderers de PID, RC/RL/RLC y Laplace comparten el encabezado con una copia escalada del perfil sin recortar. La pieza inaugural es independiente y no se incrusta en el video. Conservar solo los activos oficiales de marca en Git; los MP4, audios de producción y modelos pesados se guardan fuera del repositorio.

## Política vigente · 22/12/2026

- **Voz:** [Orpheus Rioplatense 1795](VOZ_ORPHEUS.md), GGUF Q4_K_M, preset masculino rioplatense `male`, inferencia remota directa. No clonar, recurrir a otro proveedor ni cambiar de voz. Verificar acento, naturalidad, pronunciación técnica y consistencia [por episodio](VOZ_MASCULINA.md); ni el preset ni la sola transcripción acreditan identidad sonora.
- **Música:** synthwave instrumental variada, retrofuturista, dinámica y luminosa. No usar las cortinas de v0.7–0.9 en publicaciones. Alternar títulos, evitar repeticiones consecutivas y registrar la licencia comercial, procedencia, crédito, recorte y mezcla. [Catálogo y aprobaciones](MUSICA_SYNTHWAVE.md); mínimo de diez pistas distintas aprobadas antes de cerrar los 29 iniciales. No contratar suscripciones.
- **Imagen:** divulgación antes que clase. Gancho visual inmediato, una idea central, demostración o simulación propia y ecuaciones indispensables. Como pauta, no más de dos expresiones principales por escena. Hacer legibles fórmulas, señales, símbolos y escalas en pantalla móvil; comprobar rigor, unidades y coherencia entre imagen y narración.
- **Visto bueno visual previo:** mostrar fotogramas representativos al propietario y esperar aprobación explícita de la versión antes de producir voz o montar. Si cambia el diseño, mostrar los nuevos fotogramas y volver a confirmar.
- **Montaje:** con guion y fotogramas ya aprobados visualmente, sintetizar la voz antes del armado final; ajustar ritmo, subtítulos y transiciones a las tomas reales. Voz protagonista, ducking, pico controlado y sin clipping; usar el análisis de la mezcla completa del archivo final, no solo métricas ni un clip aislado. Registrar si el examen basado en audio real fue humano o automatizado, junto con evidencia y limitaciones. Si faltan pruebas o el resultado es inconcluso, corregir y volver a evaluar.
- **Publicación:** entregar la versión exacta que superó QA, con créditos musicales completos y legibles dentro del video o mediante otro mecanismo admitido fuera de la descripción; la descripción lleva solo título y autor de la música. Mantener etiquetado de IA cuando aplique. La aprobación audiovisual no es recibo de publicación. EP001, el primero de 29, se publicó inicialmente en Instagram y TikTok el **22/12/2026 a las 02:43 (Argentina)**, con identificación de IA configurada y atribución. Instagram conserva su URL; el [recibo vigente de TikTok](PUBLICACIONES.md) corresponde al reemplazo de las 03:02. La [aprobación del corte](../episodes/EP001/produccion/QA_FINAL_EP001.md) fue perceptiva automatizada sobre audio real, no humana; no autoriza otras versiones. No se subieron medios del episodio a GitHub.

## Duración

Pautas editoriales, no límites de plataforma: curiosidades 20–40 s, conceptos 40–60 s, ingeniería 60–90 s, temas complejos 90–120 s. EP001 y EP002 apuntan editorialmente a 65–90 s; EP001 publicado dura 66 s. La duración real depende de las tomas y de la lectura de imagen, sin relleno. Revisar en formato vertical y a tamaño móvil; reservar tiempo para entender cada escena. Revalidar restricciones de la cuenta e integración en las [especificaciones de Meta](https://www.postman.com/meta/instagram/documentation/6yqw8pt/instagram-api) y la [documentación de TikTok](https://developers.tiktok.com/doc/content-posting-api-media-transfer-guide/). La publicación no demuestra elegibilidad en programas de monetización.

## Historial no operativo

Antecedente v0.9 (21/12/2026): narrador masculino rioplatense sin clonación, cortina instrumental original y subtítulos. La música es un componente de producción, no un sustituto de la voz. El módulo `src/audio/musica.py` sintetiza una cortina electro-funk a 128 BPM, centro tonal mayor, bajo sincopado, bombo, caja, hi-hats y stabs de sintetizador sin muestras de terceros. Reemplaza las versiones v0.7 y v0.8 por falta de energía percibida por el propietario. La envolvente de actividad vocal atenúa el fondo, con anticipación y liberación suavizadas. Se conserva la voz como prioridad. Objetivo entonces de narración alrededor de −16 LUFS y música 18–24 dB por debajo durante el habla; medir y ajustar perceptivamente. El montaje aplica loudnorm con techo objetivo −1,5 dBTP, pero debe comprobarse el pico del AAC final. No se afirma una aprobación perceptiva ni garantía de ausencia de reclamos automatizados.

La propuesta EP011 v0.10 (ocho escenas, 48 s nominales) fue un diseño previo al ajuste de voz, no una pieza final verificada. Las referencias de divulgación y de música ajena, y los antecedentes de duración/mezcla se preservan en el [registro anterior](https://github.com/JFCrypT/Intellecta/blob/4bda446e6d9752a6e313835dffec71f17cfbd535/docs/IDENTIDAD_AUDIOVISUAL.md). No se reutilizaron materiales protegidos de esos ejemplos ni se infirió eficacia a partir de descripciones o créditos.
