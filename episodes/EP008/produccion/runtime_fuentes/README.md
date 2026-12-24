# Runtime remoto EP008
Estas fuentes reproducen el corte final con los modelos, voz y pista ya autorizados, en el workspace aislado de producción. Los medios y pesos no se versionan.
- El directorio de ejecución contiene los scripts, `cues_selected.json`, carpeta `modelos` (Orpheus/SNAC/Whisper), `qa-models` y `music/Voltaic_Kevin_MacLeod.mp3` con el SHA anotado.
- `INTELLECTA_EP008_SOURCE` apunta al directorio `episodes/EP008/produccion` del checkout. `PYTHONPATH` apunta a la raíz del checkout. `INTELLECTA_FONT_DIR` se obtiene con `scripts/preparar_fuentes.sh`. Usar fuentes y manifiesto originales; no reemplazar pistas por descargas externas.
- Las tomas seleccionadas están en `voice-cues` y sus metadatos SHA deben concordar con QA_VOZ_SELECCION.json. Regeneración estocástica no promete SHA idéntico. Las retomas conservan significado y fórmulas; se sustituyó verbalización ambigua de AES por “algoritmo simétrico”, conservando AES-GCM visible como ejemplo. Se mantienen los siete diseños aprobados.
- Ejecutar render_final_candidate.py; comprobar con los scripts QA y `ffprobe`, decodificación total FFmpeg y `ebur128=peak=true`. No publicar hasta aprobar las pruebas.
