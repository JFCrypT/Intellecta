# Operación y validación remotas

**VIGENTE 28/12/2026 22:05 AR: C01 LLM cerrado, refactor musical anterior completo.** 59 publicaciones públicas por red en orden espejo; 58/134 piezas educativas publicadas, 76 pendientes. 132 archivos privados Drive verificados (41 MP4 y 91 PNG). El 29/12 comienza C02 Sistemas embebidos a las 09:00 AR. Solo synthwave instrumental existente, autorizado y validado, portada exacta del primer fotograma en ambas redes y carruseles silenciosos. Conservan vigencia aprobaciones, QA y orden prioritario. [Calendario](CALENDARIO_PUBLICACION.md) · [Refactor](REFACTOR_MUSICAL_20261228.md) · [Base musical](catalogo_musical_refactor_20261228.json).

Este archivo define el procedimiento reproducible y sus límites. Consultar [estado](ESTADO.md) y [orden](CATALOGO.md) antes de cada ejecución. [Prompt Maestro](Intellecta_Prompt_Maestro_v3.0.md) y [AGENTS](../AGENTS.md) fijan la política.

## 1. Inicio del ciclo
**Prioridad vigente:** consultar [bloque prioritario](PLAN_PRIORITARIO_20261227.md) antes de cualquier producción o envío. No intercalar ni producir piezas de la cola anterior (incluido GPU) hasta cerrar CS036; preservar aprobaciones y reserva. Los diez ciclos v1.1 fueron aprobados el 28/12 00:40 AR. Mandato posterior 11:16 AR: Un ciclo completo por día: videos a las 09:00, 12:30 y 18:30 AR; ficha a las 21:30 AR, C01 cerrado 28/12 por autorización expresa; C02–C10 del 29/12/2026 al 06/01/2027, cola original del 07/01 al 16/01. Publicar en orden tras QA PASS y respaldo, con espejo precedente verificado y archivado; si hay bloqueo, desplazar calendario sin agrupar.
1. Leer HEAD y los documentos vigentes; identificar la pieza activa de producción, la reserva QA PASS y la siguiente publicación en el orden prioritario o calendario ordinario, versión aprobada y último recibo de ambos destinos. No duplicar publicaciones ya confirmadas.
2. Comprobar acceso y recursos online, rutas privadas y disponibilidad real de modelos. No requerir equipo del propietario, no contratar nada.
3. Verificar manifiestos, bibliografía y cátedra cuando corresponda. Hacer pruebas numéricas independientes y corregir. La aprobación visual de la versión precede a síntesis, montaje y QA final; las aprobadas por tandas se utilizan en su turno. No confundir preparación con producción final.
4. Registrar control de progreso por etapas y pendientes (guion, visual, voz, música, render, QA, publicación, archivo y cierre). 
## 2. Producción y QA
- Python, NumPy, SciPy, Pillow/Mathtext y FFmpeg; seguir renderer y pruebas por ID bajo episodes/ y cheatsheets/. Mantener resolución y marca. No afirmar que una prueba no ejecutada pasó.
- Video: narración Orpheus Rioplatense 1795 `male`, separar texto hablado/visible, renderizar con duración real de voz, sincronizar subtítulos. Seleccionar grabación synthwave existente y autorizada con intervalo nuevo (nunca generar música), medir nivel y picos, mezclar con voz dominante. Comprobar H.264/AAC, dimensiones, FPS, duración, decodificación, cuadros, subtítulos, ASR por cue y contexto, niveles, música y licencias. Revisión visual y auditiva o perceptiva automatizada con limitaciones explícitas; no atribuir escucha humana si no ocurrió.
- **Portadas obligatorias:** extraer el fotograma decodificado inicial (00:00) del MP4 final y cargarlo explícitamente en ambos compositores; verificar portada pública en Instagram y TikTok antes de cerrar la pieza. Sin portada automática. Fichas: primera lámina original. Mantener EP052 intacto por decisión expresa del propietario.
- CS: reproducir PNG de la versión visual aprobada (habitualmente 1080×1350); verificar SHA, tamaño, orden, legibilidad, matemática, topologías/código, sin narración ni música. No transformarlo en video.
- Bibliografía confiable y material privado de estudio donde accesible, sin divulgar institución. Rechazar afirmaciones que no concluyan de pruebas. No cambiar diseño aprobado sin reevaluar.
- Tras QA PASS, guardar artefactos privados recuperables y SHA, versión, fecha y estado; no subir a Git ni al Drive definitivo antes de publicación. Continuar al siguiente ID de producción solo tras comprobar el checkpoint. Mantener reserva ordinaria objetivo 4–8 piezas, máximo 8; durante el bloque prioritario, producción continua y reserva privada temporal si la publicación está bloqueada.
## 3. Publicación nativa, sin Buffer
Consultar [calendario](CALENDARIO_PUBLICACION.md). Prioritarios: publicar un ciclo completo por día, 09:00, 12:30, 18:30 y 21:30 AR, en orden tras QA PASS y respaldo, sin romper sincronización ni agrupar por retrasos. Después de CS036, reanudar horarios y límites ordinarios.
Antes del primer envío de cada pieza, comprobar que ambos destinos están operativos, con los mismos medios y descripción preparados. No publicar deliberadamente en una sola red cuando la otra no está operativa. Preparar ambos destinos; verificar primero Instagram público antes de enviar TikTok. Si una red falla, detener envíos nuevos y conciliar exclusivamente el destino faltante. No reintentar acceso hasta que José indique que puede reanudarlo. Si un destino falla inesperadamente tras confirmar el otro, conciliar solo el fallido sin duplicar ni cerrar hasta completar el espejo; no retirar el confirmado sin autorización.

1. Comprobar perfil oficial `@intellecta.knowledge` y ausencia de duplicado, editor y formato. Instagram: Create/Post, seleccionar archivo(s), verificar recorte 9:16 en videos o 4:5 según CS, orden, subtítulos, vista previa y caption. Si el editor Instagram online falla, usar Meta Business Suite oficial (autorizado para Intellecta el 25/12/2026): Create post, destino exclusivo Instagram @intellecta.knowledge, añadir las fotos una por una si la carga múltiple falla, verificar cantidad, orden y caption, Boost desactivado. No crear anuncios ni habilitar otros destinos. TikTok Studio: video o photo post, subir medio(s) exactos, verificar caption, título si corresponde, visibilidad Everyone/public, etiquetas IA y controles de copyright/elegibilidad habilitados; no agregar audio en fotos.
2. Usar únicamente los controles legítimos disponibles; no eludir restricciones ni depender de Buffer. No activar recomendaciones musicales en los CS. Mantener descripción y archivos idénticos en ambas redes.
3. Enviar **una sola vez por destino**. Si aparece procesando o revisión, no reenviar; comprobar el nuevo enlace y visibilidad nativa. En caso de error, identificar etapa y recuperación razonable; no insistir en bucle ni saltar el editor. No declarar publicación por una carga o recibo intermedio.
4. Guardar `PUBLICACION.json` por pieza con versiones, fechas, URLs/IDs, verificación, etiqueta IA, métricas disponibles (no cero si desconocidas), hash y evidencia. El índice [PUBLICACIONES.md](PUBLICACIONES.md) recoge los enlaces históricos y vigentes. Reintentar solo el destino no confirmado, nunca duplicar el confirmado.
5. Tras ambos confirmados, archivar individualmente en Drive privado. No borrar publicaciones existentes por música.
## 4. Archivo y Git
- Localizar carpeta privada por ID y tema; no duplicar, verificar nombres, bytes y SHA-256 real, propietario/permisos privados. Actualizar índice privado. Conservar medios si falla subida y no afirmar entrega. No ZIP rutinario.
- Git solo código, documentos, guiones, tests, manifiestos textuales, recursos oficiales de marca. No MP4/WAV/PNG de episodios, pesos, tokens ni private IDs de almacenamiento. Validar cambios, commit/PR/merge conforme permisos y verificar main. 
- Para sincronizar copia local del propietario desde el repo: `git pull --ff-only origin main`; no forzar reset ni merge.
## Reproducir y verificar EP001 en Dot Cloud

Usar la [ficha de fuentes y derechos](../episodes/EP001/produccion/FUENTES_Y_DERECHOS.md), los pesos locales fijados y los procedimientos en [voz](VOZ_MASCULINA.md) y [QA final de EP001](../episodes/EP001/produccion/QA_FINAL_EP001.md). No usar el corte de revisión anterior como corte final. Ejemplos desde raíz en el entorno remoto, con rutas reales privadas:

```bash
# Recomponer el AAC de la variante seleccionada; no vuelve a codificar el video.
python -m scripts.ajustar_mezcla_ep001 \
  --video /ruta/revision_newer_wave.mp4 \
  --voz /ruta/narracion.wav --musica /ruta/musica.wav \
  --ganancia-musica 0.87 --objetivo-pico-dbtp -2 \
  --salida /ruta/EP001_final.mp4

# Comprobar el AAC del corte resultante con el plan del mismo montaje.
python -m scripts.verificar_asr_video \
  --video /ruta/EP001_final.mp4 --plan /ruta/sincronizacion.json \
  --modelo /ruta/snapshot-local-faster-whisper-small \
  --revision 536b0662742c02347bc0e980a01041f333bce120 \
  --salida /ruta/qa_asr_ep001.json
```

Usar destinos de salida nuevos. Confirmar hash, decodificación, sincronización y metadatos de la pieza que se va a publicar, no de una revisión anterior. Distinguir WER de coincidencia textual normalizada sin espacios. Para repetir la escena con discrepancia de segmentación, usar `--escena 3 --recorte-voz` y otro informe. ASR no acredita acento ni escucha. La aprobación de EP001 combinó evidencia científica, visual, técnica, legal y revisión perceptiva **automatizada sobre audio real**, sin escucha humana. No atribuir ese resultado a otro episodio.


## GitHub Actions: validación de software solamente

El repositorio es público. El workflow manual `validacion.yml` ejecuta pruebas, simulación y genera evidencia de texto; no descarga pesos ni publica. Confirmar cuota y **bloqueo efectivo de gasto adicional cero** antes de despachar. Un timeout ni la variable `INTELLECTA_PRESUPUESTO_CERO` por sí solos limitan cargos. Solo si se comprobó este requisito:

```bash
gh variable set INTELLECTA_PRESUPUESTO_CERO --body confirmado
gh workflow run validacion.yml --ref main
gh run list --workflow validacion.yml --limit 5
```

Tras identificar un ID real: `gh run watch ID_EJECUCION --exit-status` y, para la evidencia textual, `gh run download ID_EJECUCION -n evidencia-validacion -D evidencia-validacion`. Acciones y recibos de ese escenario son simulados. El fallo por ausencia de medios históricos se trata según las pruebas que se omiten, no bajando archivos privados al repositorio.

**Validación audiovisual histórica v0.4–v0.10:** el workflow manual `validacion-audiovisual.yml` se usó para validar software (casos `pendulo_invertido`, `rc_carga`, `pendulo_pid`, `circuitos_rc_rl_rlc` y `transformada_laplace`). El YAML histórico incluía MP4, WAV y SRT en los artefactos. La corrección separada limita la exportación a una lista explícita de JSON/TXT de evidencia, sin medios, subtítulos ni pesos. En esta revisión no se disparó ningún GitHub Action. No ejecutar el workflow automáticamente: antes de una prueba manual autorizada, comprobar en el YAML de `main` esa lista, la protección de gasto cero y que no haya material privado. La producción y la prueba con medios siguen en Dot Cloud, no en un repositorio público. Para esa regresión aislada están `scripts/preparar_dependencias_remotas.sh`, `scripts/preparar_fuentes.sh`, `scripts/descargar_modelos_voz.sh` y `scripts/validar_audiovisual.sh`; no ejecutar el render de un episodio fuera de la secuencia vigente. Los resultados históricos siguen siendo pruebas, no piezas finales o publicaciones.

Ver [condiciones de Actions](https://docs.github.com/es/site-policy/github-terms/github-terms-for-additional-products-and-features#actions), [uso incluido](https://docs.github.com/en/billing/reference/product-usage-included) y [facturación](https://docs.github.com/en/billing/concepts/product-billing/github-actions).

## 5. Dashboard reservado
Conservar prototipo FastAPI/SQLite, cola y adaptadores **simulados**; no desplegar, contratar ni exponerlo. La ejecución local futura se documenta en [MIGRACION_LOCAL.md](MIGRACION_LOCAL.md). No afirmar worker general ni API social integrada real.
## 6. Métricas y revisión
Medir desde Instagram Insights/TikTok Studio, clasificar por edad de publicación y formato, revisar diariamente y hacer balance semanal. Recuento nativo, no inferir cero de datos ausentes ni causalidad de correlaciones. No pagar publicidad. Seguir estrategia [ESTRATEGIA_CRECIMIENTO.md](ESTRATEGIA_CRECIMIENTO.md).
> Historial: las versiones completas anteriores se preservan en [Git, corte previo a la reorganización](https://github.com/JFCrypT/Intellecta/tree/8827ebce3caeedecdf13cb4aa21d465ce337e313) y [BITACORA.md](BITACORA.md). No son instrucciones operativas.

## Comprobación teórica posterior a aprobación visual (27/12)
Antes de publicar, revisar cada escena y lámina contra fuentes académicas y técnicas oficiales confiables, con sección/página y correspondencia concreta; verificar cálculos/código/práctica en forma independiente según corresponda. No es suficiente el QA de preproducción. Registrar resultado y evidencia por ID y versión. Si se detecta discrepancia material, corregir y volver a aprobación visual. Sin PASS posterior a aprobación visual no se publica.
