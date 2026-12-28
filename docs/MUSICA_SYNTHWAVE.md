# Catálogo musical synthwave

**VIGENTE 28/12 14:28 AR: itinerario suspendido por refactor musical.** Solo synthwave instrumental estricta; retirar y reponer las piezas con error musical en el orden previo, recolocar fichas intercaladas sin música, espejo exacto. 18 videos afectados identificados, 22 anteriores en auditoría. No publicar nada nuevo ni eliminar sin reemplazo QA/backup verificado. Base ampliada con 34 grabaciones CC0 de autores existentes, 95,30 minutos, QA de género/cortes pendiente; jamás música inventada por el agente. Ver [refactor musical](REFACTOR_MUSICAL_20261228.md) y [catálogo actualizado](catalogo_musical_refactor_20261228.json). Las fechas anteriores son históricas hasta finalizar refactor.

**Ámbito:** exclusivamente videos. Los carruseles fotográficos se publican sin música. Ampliar la reserva autorizada cada cinco videos nuevos o semanalmente, con tandas de unas diez pistas. Pistas publicadas detalladas en el ledger (incluidas las siete originales de cuántica/PQC y las de EP025/EP026/EP027), y 26 candidatas de metadatos sin archivos de audio nuevos comprobados; consultar ledger y no confundir candidatas con pistas disponibles.

**Histórico 25/12/2026, 18:00 AR:** se verificó el inventario de 10 fichas, 20 enlaces y 61 PNG privados y se documentó la limitación de Meta. Esta investigación se cerró a las 18:40 sin cambios en los originales; no bloquea CS008. Ver `docs/REGULARIZACION_MUSICAL_CS.md`.

## Antecedente de la reserva · 22–23/12/2026

El objetivo inicial fue aprobar **al menos diez pistas distintas** disponibles con evidencia de derechos, archivo y revisión perceptiva del fragmento/montaje. Un título encontrado, una licencia publicada o una descarga no equivalen a aprobación. El hito musical no detiene la publicación de un episodio que ya cumple sus propios controles. Al corte 23/12 20:22 AR, **ocho recortes publicados**: Newer Wave, Twilight Echo (No Synth Lead), Neon, Electric Dreams, Voltaic, Nowhere Land, Exit the Premises y Brain Dance; objetivo de diez pistas distintas.

Priorizar synthwave instrumental enérgica y luminosa con groove, sin voz cantada ni leads que compitan con el narrador. Rotar títulos y autores; no repetir pista en episodios consecutivos. Las cortinas de v0.7–0.9 quedan como material histórico de regresión, no se usan en finales.

| ID | Pista | Autor | Fuente oficial | Estado |
|---|---|---|---|---|
| M01 | Electric Dreams | Scott Buckley | https://www.scottbuckley.com.au/library/electric-dreams/ | Aprobada solo en corte final EP030 desde 35 s; [fuente](../episodes/EP030/produccion/FUENTES_Y_DERECHOS.md), [QA](../episodes/EP030/produccion/QA_FINAL_EP030.md) |
| M02 | Neon | Scott Buckley | https://www.scottbuckley.com.au/library/neon/ | Aprobada en mezclas EP032 y EP038 (segmentos sin solapamiento); [QA](../episodes/EP032/produccion/QA_FINAL_EP032.md) |
| M03 | Twilight Echo (No Synth Lead) | Scott Buckley | https://www.scottbuckley.com.au/library/twilight-echo/ | Recorte desde 34 s aprobado solo en la mezcla final de EP021 |
| M04 | Initial Commit | Neon Husky | https://neonhusky.dev/tracks/initial-commit/ | Candidata |
| M05 | First Push | Neon Husky | https://neonhusky.dev/tracks/first-push/ | Candidata |
| M06 | Push to Origin | Neon Husky | https://neonhusky.dev/tracks/push-to-origin/ | Candidata |
| M07 | Smooth Rebase | Neon Husky | https://neonhusky.dev/tracks/smooth-rebase/ | Candidata |
| M08 | Detached Head Pursuit | Neon Husky | https://neonhusky.dev/tracks/detached-head-pursuit/ | Candidata |
| M09 | Upstream Drift | Neon Husky | https://neonhusky.dev/tracks/upstream-drift/ | Candidata |
| M10 | Nightly Build Sprint | Neon Husky | https://neonhusky.dev/tracks/nightly-build-sprint/ | Candidata |
| M11 | Merging to Main Branch | Neon Husky | https://neonhusky.dev/tracks/merging-to-main-branch/ | Candidata |
| M12 | Clean Commit Highway | Neon Husky | https://neonhusky.dev/tracks/clean-commit-highway/ | Candidata |
| M13 | Staging Area Sunset | Neon Husky | https://neonhusky.dev/tracks/staging-area-sunset/ | Candidata |
| M14 | Newer Wave | Kevin MacLeod | https://incompetech.com/music/royalty-free/index.html?Search=Search&isrc=USUAN2000024 | Primeros 66 s aprobados solo en la mezcla final de EP001; otros recortes no evaluados |
| M15 | Equatorial Complex | Kevin MacLeod | https://www.incompetech.com/music/royalty-free/index.html?Search=Search&isrc=USUAN2300008 | Candidata |

## Criterios de aprobación por pista y uso

1. Verificar fuente oficial o copia con procedencia documentada, licencia aplicable a adaptación audiovisual y explotación comercial, y restricciones de Instagram/TikTok. CC BY 4.0 permite adaptación y comercio si se cumple la atribución y se indican cambios. No trasladar esa conclusión a pistas sin comprobar título y versión. Para la tanda de Neon Husky, el [autor declara generación mediante Mureka](https://neonhusky.dev/free/); no aprobar sin revisar la cadena de derechos y las condiciones efectivas.
2. Guardar título, autor, fuente de origen y descarga, fecha, licencia, SHA-256, offset, duración, ajustes y crédito final. No incluir el archivo crudo en GitHub. La descripción de red indica únicamente el título y autor de la música, sin enlaces ni leyendas de créditos o licencia. La atribución completa debe acompañar al video en créditos legibles o en otro mecanismo válido (autor, título, enlace a fuente y URI de licencia e indicación de cambios). Comprobarlo en el final; si la licencia exige explícitamente usar la descripción y no admite otra opción, no usar esa pista. La licencia no garantiza que no haya reclamos automáticos.
3. Revisar pista sola, voz sola y montaje real. Registrar si el análisis perceptivo fue humano o automatizado, sus pruebas y límites. Comparar el fragmento con clases acústicas de referencia si se usa modelo, sin tomar esa clasificación como aprobación aislada. Buscar letra, picos, invasión de la voz, exceso de brillo o dinámica inadecuada. Verificar al decodificar el AAC final la separación voz/música durante el habla (objetivo inicial 18–24 dB), el pico verdadero (≤ −1 dBTP) y la inteligibilidad. Atenuar o cambiar fragmento y repetir controles si hay conflicto.
4. Registrar la aprobación por corte y montaje comprobado. Volver a revisar si cambia la edición, el segmento, la mezcla o las condiciones de publicación.

## M14 · evidencia de EP001

En el [QA final](../episodes/EP001/produccion/QA_FINAL_EP001.md) se aprobó el recorte [Newer Wave, Kevin MacLeod](https://incompetech.com/music/royalty-free/index.html?isrc=USUAN2000024) de **0–66 s**, bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), usando atenuación de fondo, ducking, fundidos y mezcla mono. CLAP favoreció synthwave enérgica e instrumental sin canto en 6/6 ventanas del recorte; el descriptor no fue concluyente como medidor de prominencia. Se seleccionó la mezcla atenuada tras contrastar voz/fondo y revisar la señal real. Resultado: −18,1 LUFS integrados, −1,8 dBTP, voz 23,8777 dB RMS por encima de música durante habla. Fue revisión perceptiva automatizada, no escucha humana. [Procedencia, hash y atribución](../episodes/EP001/produccion/FUENTES_Y_DERECHOS.md).

## M03 · evidencia de EP021

Recorte desde 34 s, con ajuste de nivel y mezcla con narración. En el AAC final: −18,7 LUFS, −3,2 dBTP y voz 23,56 dB por encima de música durante actividad vocal. CLAP favoreció synthwave instrumental enérgico en 6/6 ventanas de pista aislada, con controles imperfectos; el QA trianguló evidencia y no fue escucha humana. [Fuentes/derechos](../episodes/EP021/produccion/FUENTES_Y_DERECHOS.md) y [QA final](../episodes/EP021/produccion/QA_FINAL_EP021.md). No extrapolar el resultado a otra edición de la pista.

## M01 · evidencia de EP030

Recorte desde 35 s, 109,97 s, del original Electric Dreams de Scott Buckley; −19,2 LUFS integrados, −3,2 dBTP, diferencia activa voz/música 22,63 dB. CLAP 6/6 música instrumental electrónica synthwave enérgico y 6/6 mezcla narrador masculino sobre fondo electrónico, con falsos positivos en control de voz. QA automatizado, no escucha humana; [corte final](../episodes/EP030/produccion/QA_FINAL_EP030.md).

## EP035 · Voltaic

Pista seleccionada y usada: Voltaic — Kevin MacLeod, ISRC USUAN1600056, 120 BPM, fuente/atribución [créditos](../CREDITOS.md); segmento desde 16 s, mezcla 22,02 dB voz/música. CLAP: 4/4 ventanas de música aislada synthwave enérgica. No repetir consecutivamente.


## EP013 · Brain Dance

Kevin MacLeod, ISRC USUAN2300006, 124 BPM. Recorte desde 16 s de MP3 oficial, CC BY 4.0. CLAP 8/8 ventanas de pista original y 6/6 fondo instrumental, AAC de mezcla -20,2 LUFS, -2,0 dBTP, separación 22,0715 dB. QA automatizado triangulado, no escucha humana; [QA](../episodes/EP013/produccion/pipeline/QA_FINAL_EP013.md).


## 24/12/2026 — Diez nuevas candidatas, aún no disponibles como audio autorizado

Metadatos de fuentes oficiales consultados; no se descargó ni reprodujo audio externo. CC BY 4.0 declarada, verificar licencia y cadena de derechos antes de utilizar. No afirmar que una pista candidata ya está incorporada o que todas son synthwave puro.

| Título | Autor | Duración | Estilo declarado | Fuente |
|---|---|---|---|---|
| Rhinoceros | Kevin MacLeod | 3:24 | Synth-pop retro / 8 bit, 126 BPM | [Autor](https://incompetech.com/music/royalty-free/index.html?Search=Search&isrc=USUAN1500040) |
| Reformat | Kevin MacLeod | 3:39 | Glitch retro, 140 BPM | [Autor](https://wwww.incompetech.com/music/royalty-free/index.html?Search=Search&isrc=USUAN1500020) |
| Cyborg Ninja | Kevin MacLeod | 3:00 | Videojuego retro, 160 BPM | [Autor](https://www1.incompetech.com/music/royalty-free/index.html?Search=Search&isrc=USUAN1600008) |
| Pinball Spring | Kevin MacLeod | 3:56 | Arcade, 116 BPM | [Autor](https://incompetech.com/music/royalty-free/index.html?Search=Search&isrc=USUAN1100741) |
| Voxel Revolution | Kevin MacLeod | 2:10 | Electrónica retro ochentera | [Autor](https://remote.incompetech.com/music/royalty-free/index.html?Search=Search&isrc=USUAN2000025) |
| Laser Groove | Kevin MacLeod | 2:48 | Synth ochentero/trap, 140 BPM | [Autor](https://remote.incompetech.com/music/royalty-free/index.html?Search=Search&isrc=USUAN1700017) |
| Killing Time | Kevin MacLeod | 3:24 | Electrónica con sintetizadores, 100 BPM | [Autor](https://www.incompetech.com/music/royalty-free/index.html?isrc=USUAN1100570) |
| Powers Rising | Mikael Hellman & Lennart 3000 | 3:18 | Synthwave épico, 136 BPM | [Autor](https://mikaelhellman.com/tracks/powers-rising/) |
| My Story | Mikael Hellman & Lennart 3000 | 2:00 | Synthwave relajado, 99 BPM | [Autor](https://mikaelhellman.com/tracks/my-story-synthwave/) |
| Synthwave Love | Mikael Hellman & Lennart 3000 | 3:29 | Retro, batería gated, 99 BPM | [Autor](https://mikaelhellman.com/tracks/true-love-synthwave/) |

Mikael Hellman declara asistencia de IA y licencia CC BY 4.0; cadena de derechos no auditada de manera independiente. Las diez Neon Husky ya registradas M04–M13 siguen siendo candidatas; no contarlas como nuevas. Antes de mezclar, confirmar archivo autorizado, licencia aplicable, recorte inédito y análisis de pista y mezcla reales. Revisión semanal o cada cinco nuevos videos. No usar fuentes de descarga ajenas a la biblioteca autorizada. No improvisar música por código.

El propietario exige que si se reutiliza una pista, el segmento no haya sido usado antes (18:34 AR). Antes de producir verificar el ledger de pista, archivo, SHA-256 y offsets históricos; usar solo grabaciones disponibles y autorizadas, con licencia y atribución verificadas; no descargar ni reproducir música externa. En EP038, Neon de Scott Buckley, archivo original de la reserva autorizada (SHA 3d0cb0662c74a33df9683a5650a862b4d84599affc71ccd060028f816586ff59), tramo 135–247,1333 s, fuera del tramo 48–134,4 s publicado en EP032. EP029 no publicado. Revisar diez candidatas nuevas y ampliar el catálogo periódicamente, cada cinco nuevos videos publicados o semanalmente; las candidatas no son archivos aprobados ni adquiridos. Mantener derechos y revisión perceptiva, sin servicios pagos.

## EP038 — Neon

Recorte publicado 135–247,133333 s, sin solapamiento con 48–134,4 s de EP032. Original autorizado SHA-256 `3d0cb0662c74a33df9683a5650a862b4d84599affc71ccd060028f816586ff59`. [QA final](../episodes/EP038/produccion/QA_FINAL_EP038.md). No reutilizar ninguno de estos intervalos.


## EP042 — Eighties Action y Brain Dance

Publicado 25/12/2026. Kevin MacLeod, ambas CC BY 4.0. Fuentes autorizadas existentes, Eighties Action SHA ae418a7f7e1b4ed77b0b3edb9ae416b34936777fd262e4c30cfe7483a8da45dd, usado 0–29, 79–99 y 141–170 s (antes EP012 30–78 y 100–140 s). Brain Dance SHA 59daa6423c9d61238dd9c31f7139606267238b6e448dc42e12e0d6d77d663b8e, usado 0–11,9666667 s (antes EP013 16–159,77 s). Sin solapamiento. No reutilizar estos intervalos. QA 22 dB, CLAP género musical 6/6 entre tres géneros instrumentales, 4/6 con etiquetas amplias; DNSMOS 2,997 vs degradada 1,698. Fuentes y atribución en [créditos EP042](../episodes/EP042/produccion/CREDITOS.md).


## EP039 — Exit the Premises y Nowhere Land

Publicado 25/12/2026. Kevin MacLeod, ambas CC BY 4.0. Fuentes autorizadas existentes: Exit the Premises SHA 441d1b594a15b0acdac531495e9c56906e3df5d4002fc651b5a0b763f679c70b, usado 0–15 y 164–210 s (EP014 16–163,57); Nowhere Land SHA b4439b5c329f23cd9a650e59c59b0023986e84eba812002dd4509e277e55d2c9, usado 0–15 y 91–94,9667 s (EP036 16–90,8). Sin solapamiento; no reutilizar intervalos. QA 22 dB, CLAP instrumental synthwave 5/6; DNSMOS 3,024 frente a degradado 1,696. [Créditos EP039](../episodes/EP039/produccion/CREDITOS.md).


## EP040 — Brain Dance y Voltaic

Publicado 25/12/2026. Kevin MacLeod, grabaciones autorizadas existentes. Brain Dance SHA 59daa6423c9d61238dd9c31f7139606267238b6e448dc42e12e0d6d77d663b8e, usado 160–214 s (antes EP013 16–159,77, EP042 0–11,9667). Voltaic SHA 98d6a79a8577c17648ffa533ab213f709005c3a3a51c32e2ad8bd38eb361b5df, usado 165–173,866667 s (antes EP035 16–98,8667; EP008 86–164,8667). Sin repetir intervalos previos en EP040. QA 22 dB y CLAP música 6/6, DNSMOS 2,921 vs 1,691. [Créditos EP040](../episodes/EP040/produccion/CREDITOS.md).


## EP009 — Nowhere Land y Voltaic

Publicado 25/12/2026. Kevin MacLeod, grabaciones autorizadas existentes. Nowhere Land SHA b4439b5c329f23cd9a650e59c59b0023986e84eba812002dd4509e277e55d2c9, usado 95–132 s; Voltaic SHA 98d6a79a8577c17648ffa533ab213f709005c3a3a51c32e2ad8bd38eb361b5df, usado 0–15 y 174–182 s. Sin solapamiento con intervalos previos de sus fuentes. QA 22 dB, CLAP música 6/6, DNSMOS 3,049 vs 1,685. [Créditos EP009](../episodes/EP009/produccion/CREDITOS.md).


## EP019 — Cloud Dancer y Neon

Publicado 25/12/2026. Cloud Dancer, Kevin MacLeod, SHA d329666f15f516b8742532d9dc45309e2019cc1505d4636fdadb7bf6000a8d5c, 181–219 s (EP037 usado 8–180,367). Neon, Scott Buckley, SHA 3d0cb0662c74a33df9683a5650a862b4d84599affc71ccd060028f816586ff59, 20–39,7333333 s (EP032 48–134,4 y EP038 135–247,1333). Fuentes existentes autorizadas CC BY 4.0, sin repetir intervalos. QA 22 dB, CLAP mezcla 6/6, género entre instrumentales 5/6 y DNSMOS 2,892 vs 1,704. [Créditos EP019](../episodes/EP019/produccion/CREDITOS.md).


## EP020 — Newer Wave, Voltaic y Neon

Publicado 25/12/2026. Newer Wave, Kevin MacLeod, SHA ba5ae64c93e83b66c978db7f97952e996603175832c242d51ba8f5953e761e77, 148–174 s; Voltaic, Kevin MacLeod SHA 98d6a79a8577c17648ffa533ab213f709005c3a3a51c32e2ad8bd38eb361b5df, 182–196 s; Neon, Scott Buckley, SHA 3d0cb0662c74a33df9683a5650a862b4d84599affc71ccd060028f816586ff59, 40–47 y 248–255,1666667 s. Fuentes autorizadas CC BY 4.0 sin solapamiento con intervalos publicados. QA 22 dB, CLAP mezcla y género 6/6, DNSMOS 3,148 vs 1,660. [Créditos EP020](../episodes/EP020/produccion/CREDITOS.md).


## EP022 — Electric Dreams

Publicado 25/12/2026. Scott Buckley, grabación original autorizada SHA 7c570cd7f2d0611fca3d6e411490bc22e1c95473a93583e93888cbb0472ddcb4. Recorte inédito 210–267,5666667 s; EP030 35–144,97 s. QA 22 dB; CLAP mezcla y género 6/6, DNSMOS OVRL 2,90145 vs 1,66475. [Créditos EP022](../episodes/EP022/produccion/CREDITOS.md). Primer candidato 146–203,7 no publicado; no se registra como intervalo publicado.


## EP023 — Electric Dreams

Publicado 25/12/2026. Scott Buckley, grabación original autorizada SHA 7c570cd7f2d0611fca3d6e411490bc22e1c95473a93583e93888cbb0472ddcb4. Recortes inéditos 8–34, 146–170 y 202–209 s; EP030 35–144,97 y EP022 210–267,5666667 s. QA 22 dB; CLAP mezcla y género instrumental 6/6 (etiquetas amplias 4/6), DNSMOS 2,93963 vs 1,66418. [Créditos EP023](../episodes/EP023/produccion/CREDITOS.md).

## EP024 — mezcla autorizada
Publicado 25/12/2026. Neon (9–19 y 0–9), Electric Dreams (171–178,6667 y 268–278), Cloud Dancer (0–7), Brain Dance (12–15,9). Duración total 47,5667 s; recortes inéditos. 22 dB voz:música, CLAP instrumental 5/6, DNSMOS 3,075 vs 1,697. SHA exactos y atribuciones en [CREDITOS](../episodes/EP024/produccion/CREDITOS.md) y `qa_final/plan.json`. Reserva energética autorizada restante insuficiente para toda la tanda: incorporar pistas originales autorizadas antes de nuevos montajes; no repetir ni obtener grabaciones protegidas de fuentes externas.


## EP051 — Circuito Reticular (original Intellecta)

Publicado el 25/12/2026. Composición synthwave original por síntesis procedural, sin muestras externas ni reconstrucción de ninguna obra; código [musica_original.py](../episodes/EP051/produccion/runtime_fuentes/musica_original.py). Semilla 5101, 108 BPM. Intervalo usado 0–61,633333 s; SHA-256 de pista mezclada con ganancia y fade `eec483396862817bee5172eef301f18b669f04879cdc6b6d872ecfcfd555b0f3`. No repetir este intervalo ni reutilizar este diseño/sus motivos como una pista diferente. 22 dB voz:música, mínimo por cue 18,68 dB; mezcla sin clipping, ASR AAC 14/14. QA acústica cuantitativa, no escucha humana, CLAP ni DNSMOS ejecutados en esta pieza. Mantener variación y ampliación periódica mediante nuevas composiciones originales o recursos autorizados.

## EP052 · Órbita de Acero (publicado 26/12/2026)

Composición original instrumental Intellecta por síntesis procedural, 116 BPM, semilla 5207, sin grabaciones externas ni muestras. Intervalo utilizado 0–66,2667 s; SHA-256 pista mezclada `6c97c0e7e9a73bc74a92bdc21adc365c8c61e8e0e0fa20a4c3dc81b942ff8551`. Nivel voz:música 22 dB, mínimo por cue 20,06 dB; no clipping. QA objetivo, sin escucha humana ni CLAP/DNSMOS. No reutilizar segmento o composición. [QA](../episodes/EP052/produccion/QA_FINAL_EP052.md).

## EP053 · Calor de Neón (publicado 26/12/2026)

Composición original instrumental Intellecta, síntesis procedural 99 BPM, semilla 5319, sin grabaciones externas ni muestras. Intervalo 0–66,5667 s publicado, SHA-256 pista mezclada `5e7b8aff8eb0aac3ac8dd077cd000101e0d7e56a3c4dbede49283eb6d4df97cf`. Nivel voz:música 22 dB, mínimo por cue 19,39 dB; sin clipping. QA objetivo, no escucha humana ni CLAP/DNSMOS. No reutilizar. [QA](../episodes/EP053/produccion/QA_FINAL_EP053.md).

## EP025 · Señal de Horizonte (publicado)

Composición original instrumental Intellecta, síntesis procedural 111 BPM, semilla 2526, sin muestras ni grabaciones externas. Intervalo publicado 0–68,0667 s, SHA-256 pista mezclada `778292043bf9127a907b700e5fde24f43d02dc7aa3bdc2c22c5a3d36ec90fe10`. Voz:música 22 dB; mínimo por cue 20,74 dB, −1,99 dBTP. QA objetivo, sin escucha humana ni CLAP/DNSMOS; no reutilizar. [QA](../episodes/EP025/produccion/QA_FINAL_EP025.md).

## EP057 · Curva de Luz (mezcla breve retirada, no publicada)

Composición original instrumental Intellecta, 104 BPM semilla5709, sin muestras externas. Intervalo del candidato retirado 0–37,6667 s, SHA-256 pista mezclada `61533387b4adba1f97a74c566ead79b3ab1603abf41ec65da2a45fa12a5437f5`; voz:música 22 dB, mínimo por cue 21,30 dB, −1,93 dBTP. QA visual, ASR y cuantitativo, no escucha humana ni CLAP/DNSMOS. No utilizar este candidato. Se conserva la composición solo para nueva versión de EP057 aún no publicada; registrar intervalo definitivo al concluir QA. [QA anterior](../episodes/EP057/produccion/QA_FINAL_EP057.md).

## EP058 · Vector Nocturno (publicada 26/12/2026)

Composición original instrumental Intellecta, 118 BPM, semilla 5817, sin muestras externas. Intervalo 0–76,3333 s; SHA-256 pista mezclada `1a31e47543ab82cfe8bfef04e04e41be418c7c7edd223294875ba9a9973acb3f`, voz:música 22 dB, mínimo por cue 19,94 dB, −1,94 dBTP. QA objetivo y ASR, no escucha humana; no repetir. [QA final](../episodes/EP058/produccion/QA_FINAL_EP058.md).

## EP057 v1.1 · Curva de Luz (publicada 26/12/2026)

Composición original instrumental Intellecta, 104 BPM, semilla 5709, sin muestras externas. Sustituye mezcla breve histórica nunca publicada: intervalo 0–67,4667 s; SHA-256 pista mezclada `6475690dea9450561bcd806cb96414ba80b904f49beb67486c1c233e26654675`, voz:música 22 dB, mínimo por cue 21,20 dB, −1,94 dBTP. QA objetivo y ASR, no escucha humana; no repetir. [QA final](../episodes/EP057/produccion/QA_FINAL_EP057.md).

## EP059 · Umbral Vertical (publicada 26/12/2026)

Composición original instrumental Intellecta, 112 BPM, semilla 5919, sin muestras externas. Intervalo 0–74,0667 s; SHA-256 pista mezclada `d6bb0fa65a7f567a08f55534b54a2d6a1d132947dc1e0db4ba4009ac5a00be1e`, voz:música 22 dB, mínimo por cue 20,56 dB, −1,89 dBTP. QA objetivo y ASR, no escucha humana; no repetir. [QA final](../episodes/EP059/produccion/QA_FINAL_EP059.md).


## Revisión de metadatos · 26/12/2026

Cinco candidatas adicionales de electrónica próxima al synthwave, no cinco pistas disponibles. Fuentes de autor consultadas solo por metadatos y licencia declarada CC BY 4.0; ni se descargó ni reprodujo audio externo. Confirmar fit, cadena de derechos, archivo autorizado, atribución compatible y QA antes de incorporar.

| Título | Autor | Estilo aproximado declarado | Fuente |
|---|---|---|---|
| Nightfall | Scott Buckley | Electrónica híbrida, pulso oscuro | [Autor](https://www.scottbuckley.com.au/library/nightfall/) |
| Machina | Scott Buckley | Electrónica ambiental retro-futurista | [Autor](https://www.scottbuckley.com.au/library/machina/) |
| Supernova | Scott Buckley | Pop electrónico con sintetizadores | [Autor](https://www.scottbuckley.com.au/library/supernova/) |
| Chip Rising | Mikael Hellman | Chiptune cinematográfico retro | [Autor](https://mikaelhellman.com/tracks/powers-rising-chip/) |
| Heart of Grace Waves | Mikael Hellman | Electrónica melódica ambiental | [Autor](https://mikaelhellman.com/tracks/hart-of-grace-electronica/) |

Las dos últimas tienen asistencia de IA declarada por el autor; verificar cadena de derechos y requisitos de atribución. No se amplió la reserva de audio real en esta revisión: la herramienta Sound no estaba disponible y no se descargan grabaciones externas. Se mantienen intervalos inéditos del material autorizado; EP025–027 ya publicados. Continuar búsqueda de otras candidatas y disponibilidad autorizada; no utilizar pistas con condiciones de licencia incompatibles ni confundir metadatos con QA.

## EP026 · Puertas de Neón (publicado)

Composición original procedural Intellecta, 106 BPM, semilla 2627, sin muestras ni grabaciones externas. Intervalo publicado 0–61,6 s; SHA-256 pista mezclada `8df43a69a11e5bc1ee71debed91b139b6c999def555ca48134565afb9274e815`. Voz:música 22 dB, mínimo por cue 22,29 dB, −1,92 dBTP; QA objetivo, no escucha humana, no reutilizar. [QA](../episodes/EP026/produccion/QA_FINAL_EP026.md).

## EP027 · Frecuencia de Cristal (publicado)

Composición original procedural Intellecta, 115 BPM, semilla 2713, sin muestras ni grabaciones externas, intervalo publicado 0–71,5667 s; SHA-256 pista mezclada `cd0dbca63a05f49f38b5133ce1b0d5ab0f683606d1b46b4837dfb0aa81c88062`. 22 dB voz:música, mínimo cue 22,68 dB, −1,91 dBTP, QA objetivo sin escucha humana. No reutilizar. [QA](../episodes/EP027/produccion/QA_FINAL_EP027.md).

## EP060 · Fase de Luz (reserva, no publicado)

Composición instrumental original Intellecta, 108 BPM semilla 6061, sin muestras externas. Intervalo 0–51,0333 s; SHA-256 pista mezclada `e758a30970cb8d5c46d0d96dfa620076a1bdef7b533da02a3a288ba457c19e97`. Voz:música 22 dB, mínimo cue 22,76 dB, −1,86 dBTP. QA objetiva, no escucha humana; no reutilizar. [QA](../episodes/EP060/produccion/QA_FINAL_EP060.md).

## EP060 · Fase de Luz (publicado)

Original procedural Intellecta 108 BPM semilla6061, sin muestras; intervalo 0–72 s, voz:música 22 dB, -1,85 dBTP. No reutilizar.

## EP061 · Transformación Estelar (publicado)

Original procedural Intellecta 118 BPM semilla6162, sin muestras; intervalo 0–55 s, voz:música 22 dB, -1,96 dBTP. SHA pista mezclada `d7f07cf3118f7bd933d9a7fafb1eab637acb06370265c9d13d2f2dbef8c5c34c`. No reutilizar.

## EP062 · Horizonte de Bell (publicado)

Original procedural Intellecta, 113 BPM, semilla6263, sin muestras; intervalo 0–48,4667 s, voz:música 22 dB, mínimo 22,28 dB, −1,91 dBTP. SHA pista mezclada `a4d8383a3bb76db5204b6f4eabffb3f1de849782c291f32a8f53ba1d8561e012`. No reutilizar.

## EP063 · Umbral Cuántico (publicado)

Original procedural Intellecta, 122 BPM semilla6377, sin muestras, intervalo 0–93,9333 s, voz:música 22 dB, mínimo cue 22,97 dB, −1,94 dBTP. SHA pista mezclada `5d45f76706681876afe68bcf4a7d05f3c8580c20d8089a430d10eaf8768de3eb`. No reutilizar.

## EP064 · Pulso Modular (publicado)

Original procedural Intellecta, 116 BPM semilla6481, sin muestras, intervalo 0–71,1667 s, voz:música 22 dB, mínimo cue 22,50 dB, −1,95 dBTP. SHA pista mezclada `11a8ab45096b9f7cab66eb504dfb9254f6362c5e49e156ef8c65d35ec21b2a63`. No reutilizar.

## EP065 · Firma de Neón (publicado)

Original procedural Intellecta, 119 BPM semilla6579, sin muestras, intervalo 0–70,6667 s, voz:música 22 dB, mínimo cue 21,92 dB, −1,88 dBTP. SHA pista mezclada `91e53b5c05c35616ceb7a53c9a0eb44e76bddd33a4827efc8f19c70e0d490d78`. No reutilizar.

## EP066 · Raíz Luminosa (publicado)

Original procedural Intellecta, 111 BPM semilla6687, sin muestras, intervalo 0–70,0333 s, voz:música 22 dB, mínimo cue 22,30 dB, −1,88 dBTP. SHA pista mezclada `0ebb9f305b92add60d131b3c02d77d6df45ae39ba2917f93fa9ae5a4db0f7822`. No reutilizar.

## Revisión de metadatos · 27/12/2026

Siete composiciones originales distintas del ciclo cuántico y PQC (EP060–066) incorporadas y publicadas, verificadas en sus recibos individuales. EP025/026/027 publicados al corte 20:39 AR. No son candidatas externas ni audio disponible para reutilización; preservar títulos y cortes usados.

Cinco candidatas nuevas próximas al género, **solo metadatos** del autor y licencia CC BY 4.0 declarada. No se descargó ni reprodujo material protegido ni se validó audio o licencia de uso efectiva. Priorizar música original o archivos autorizados; todas requieren examen de ajuste, derechos, atribución y fragmento. Las dos últimas son menos enérgicas o más próximas a chiptune; no se consideran synthwave puro ni se seleccionan por defecto.

| Pista | Autor | Descripción general | Fuente |
|---|---|---|---|
| Resonance | Scott Buckley | Electrónica oscura y ritmo progresivo | [Autor](https://www.scottbuckley.com.au/library/resonance/) |
| Emergent | Scott Buckley | Híbrido orquestal y synth, impulso dramático | [Autor](https://www.scottbuckley.com.au/library/emergent/) |
| Discovery | Scott Buckley | Híbrido electrónico/orquestal optimista | [Autor](https://www.scottbuckley.com.au/library/discovery/) |
| The Chip Spy | Mikael Hellman | Chiptune electrónico con pulso, asistencia IA declarada | [Autor](https://mikaelhellman.com/tracks/the-chip-spy-chip/) |
| Just Chilling | Mikael Hellman | Electrónica melódica suave para voz, alternativa de menor energía | [Autor](https://mikaelhellman.com/tracks/just-chilling/) |

Retro Gamer #1 no se incorpora a la lista: su página mostraba señales contradictorias sobre reclamos de Content ID; Retro Gamer #2 se descarta para narración larga por la propia descripción del autor. Ninguna candidata es evidencia de disponibilidad de audio.

## EP070 · Pulso Vectorial (TikTok público; Instagram pendiente)
Original procedural Intellecta, 117 BPM, seed7071, sin muestras, intervalo 0–91,3333 s, voz:música 22 dB, mínimo cue 22,10 dB, −1,85 dBTP. SHA pista mezclada `00e3090f92fc73994b56574a5a9cf75892a93da537d823010bf2567de0fb483b`. No reutilizar.

## EP071 · Atención de Neón (reserva privada, no publicado)
Original procedural Intellecta, 120 BPM, semilla 7173, sin muestras, intervalo 0–70,5667 s; voz:música 22 dB, mínimo por cue 23,07 dB, −1,94 dBTP. SHA-256 pista mezclada `c3ab724ff97b3f4252ad8424f58cba6f00547875c142692a64c6da3d742a1eb4`. No reutilizar.

## EP072 · Memoria de Cristal (reserva privada, no publicado)
Original procedural Intellecta, 114 BPM, semilla 72721, sin muestras, intervalo 0–89,7 s; voz:música 22 dB, mínimo por cue 22,36 dB, −1,86 dBTP. SHA-256 pista mezclada `515e4b0d565ab015edfbdece1312105670ea6d997d25bf6524652132af4a3665`. No reutilizar.
