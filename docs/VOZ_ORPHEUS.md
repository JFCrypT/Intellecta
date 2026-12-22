# Orpheus Rioplatense 1795: ejecución remota directa

## Ruta vigente · 22/12/2026

Usar [Orpheus Rioplatense 1795 GGUF Q4_K_M](https://huggingface.co/mradermacher/Llama-3.2-3B-Orpheus-Rioplatense-1795-GGUF), preset de catálogo `male`, más el decodificador [SNAC 24 kHz](https://huggingface.co/hubertsiuzdak/snac_24khz) local al entorno cloud. No hay muestras de referencia, clonación, entrenamiento ni llamadas a una API de voz. No ejecutar en la notebook del propietario ni contratar servicios. La disponibilidad de la CPU remota se observa por ejecución; no presupone infraestructura permanente, garantía de cuota ni tiempos de producción.

- Archivo GGUF: 2.092.569.056 bytes. SHA-256: `21f2e560a03a4ced4465b35aeb17ce79213ed0877eaf7b9e3999e8293153a63e`.
- La descarga del repo verifica el GGUF y SNAC; comprobar el snapshot de ASR usado y registrar versiones/hashes efectivos. No subir pesos, cachés ni archivos de audio a Git.
- El original y la cuantización declaran Llama 3.2; el precursor Canopy declara Apache 2.0 y está sujeto a control de acceso. SNAC declara MIT. El corpus OpenSLR SLR61 es CC BY-SA 4.0 (permite uso comercial; no presume que toda salida sea una adaptación). La [evidencia de licencias](../episodes/EP001/produccion/FUENTES_Y_DERECHOS.md) registra también los límites: no se verificaron términos adicionales tras autenticación del precursor y no hay garantía de derechos de terceros.

## Síntesis reproducible

En una nube autorizada, desde la raíz, preparar un entorno aislado con Python 3.12, FFmpeg y las dependencias de `requirements*.txt`. Las versiones de CPU comprobadas en EP001 fueron `llama-cpp-python==0.3.38`, `torch==2.7.1`, `snac==1.2.1` y `faster-whisper==1.2.1`. Para dibujar y montar, preparar Inter con `scripts/preparar_fuentes.sh` donde corresponda. Ejemplo serial para reproducir el **guion de producción** de EP001 en una carpeta nueva, no para recrear byte a byte el MP4 aprobado:

```bash
bash scripts/descargar_modelos_voz.sh
python -m src.voz.orpheus \
  --pesos build/voz/modelos/model.gguf --snac build/voz/modelos/snac \
  --voz male --srt episodes/EP001/produccion/guion.srt \
  --salida build/ep001/reproduccion-voz
```

Para selección/ASR y montaje, seguir los [pasos de producción](../episodes/EP001/produccion/FUENTES_Y_DERECHOS.md); la variante final tiene [su propia evidencia](../episodes/EP001/produccion/QA_FINAL_EP001.md). La síntesis serial verifica fin y los siete slots SNAC. El modo por lotes usa el mismo modelo y decodificador, con un muestreador explícito, sin prometer muestras idénticas. Registrar semillas, texto, tiempos y hashes de WAV elegidos. No sobrescribir tomas validadas; reprocesar solo las necesarias y redeterminar tiempos de subtítulo al cambiar audio.

Si el entorno expira, retomar desde WAV/evidencias persistentes en almacenamiento privado y verificar hashes. Un error de DNS o ausencia de caché describe esa ejecución; intentar otra ruta remota autorizada sin bucles y sin otra voz. Consultar [controles de narración](VOZ_MASCULINA.md) antes de aprobar.

## Piloto v0.2 · historial no operativo

El piloto del 21/12 usó `female`, ocho tomas y análisis textual de 53 palabras; no aprobó aquella voz ni la publicación. Se conserva el [procedimiento original](https://github.com/JFCrypT/Intellecta/blob/4bda446e6d9752a6e313835dffec71f17cfbd535/docs/VOZ_ORPHEUS.md) para reproducirlo cuando corresponda, no como instrucción del flujo activo.
