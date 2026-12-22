# EP001 · Revisión privada con Newer Wave · 22/12/2026

Se mantuvieron el guion, la narración Orpheus Rioplatense 1795 `male`, la animación y el logo. Se cambió la cortina y se actualizó el crédito del último cuadro. Esta revisión no sustituye ni invalida el registro de la [revisión previa](QA_MARCA_REVISION.md).

## Evidencia

| Control | Resultado |
| --- | --- |
| MP4 privado | `Intellecta_EP001_PID_Newer_Wave_revision.mp4`; SHA-256 `acaadf4c9cd6cab656a29b223289cc0b991074c25442e8ce152829832cd2da98`; 3.269.754 bytes. |
| Formato y decodificación | 66,000 s; 1.980 cuadros de 1080 × 1920 a 30 fps; H.264 y AAC mono 48 kHz. Decodificación integral sin errores. |
| Crédito | Se inspeccionó el cuadro final: logo y crédito «Newer Wave · Kevin MacLeod · CC BY 4.0» correctos. |
| Mezcla nueva | EBU R128: −17,8 LUFS integrado y −1,3 dBTP de pico verdadero. Los stems dieron 22,668 dB RMS de voz por encima de la música durante habla; amplitud pico absoluta de la mezcla PCM 0,8431. |
| Pista | M14, [fuente del autor](https://incompetech.com/music/royalty-free/index.html?Search=Search&isrc=USUAN2000024) y [copia con crédito documentado](https://www.storeglaze.com/licenses); se usaron 0–66 s. Ver [fuentes, derechos y reproducción](FUENTES_Y_DERECHOS.md). |
| ASR del AAC final | 111 palabras de referencia, 2 ediciones, WER 1,80%. 11/12 escenas coinciden por palabras; 12/12 (555/555 caracteres) al eliminar espacios después de normalizar. |

## Comparación semántica exploratoria

[LAION CLAP](https://huggingface.co/laion/clap-htsat-unfused), revisión `8fa0f1c6d0433df6e97c127f64b2a1d6c0dcda8a`, compara similitud del audio con descripciones seleccionadas. Entre seis ventanas de *Electric Dreams*, «melancólica/ambient» predominó en energía en 4/6 y «ambient» en género en 2/6. En 16 ventanas de *Newer Wave* quedaron primeras «synthwave» y «enérgica/rítmica» en género y energía respectivamente. En las seis primeras ventanas (que empiezan en 1, 12, 23, 34, 45 y 54 s), la alternativa instrumental sin canto ganó 6/6. La ventana que comienza a los 164 s, fuera del recorte, favoreció una etiqueta de canto. Esto es una inferencia relativa al conjunto de descripciones, no una identificación musical exhaustiva, ni prueba de ausencia de canto, licencia o escucha humana. [Evidencia estructurada](QA_NEWER_WAVE.json).

## ASR en la mezcla nueva y controles

Se decodificó el AAC del MP4 final y se evaluaron sus 12 escenas completas con Systran/faster-whisper-small, revisión `536b0662742c02347bc0e980a01041f333bce120`. La única discrepancia fue que el ASR escribió «Me dimos» por «Medimos» en la escena 3, también al recortar la voz con márgenes de 0,10 s antes y 0,15 s después. La separación produce dos ediciones en el cálculo por palabras; la cadena de caracteres sin espacios es la misma. No declarar WER cero ni inferir fonemas, pronunciación o naturalidad de la coincidencia ortográfica.

En un control sintético no publicable (ganancias lineales 0,025 para voz y 18 para música, con limitación a \([-1,1]\) antes del remuestreo), el ASR no reprodujo correctamente ninguna de las tres escenas seleccionadas: confundió «péndulo» en la primera y generó texto de subtítulos ajeno en las escenas 5 y 9. Es un control extremo de sensibilidad del ASR frente al enmascaramiento, no una prueba de qué mezcla percibe como natural un oyente. No se versionó la señal de control.

En seis controles de [SLR61 Weather](https://www.openslr.org/61/) (tres grupos de Argentina y tres de España, una muestra por grupo), la reconstrucción CommonAccent acertó **GELU: 2/3 Argentina y 3/3 España; ReLU: 2/3 Argentina y 2/3 España**. Ambas dieron la clase rioplatense para los cuatro grupos de EP001. Al ser un cabezal reconstruido y una muestra exploratoria pequeña, el resultado corroborativo no acredita acento, no es una validación oficial y no habilita aprobación.

El WAV de narración es idéntico en ambas revisiones, SHA-256 `601d2dc571375576a3d3755161328772c9f9abde15601c42781907ca5f9abd78`. Las 60 muestras de video a 1 fps antes del segundo 60 también coincidieron; no se compararon todos los fotogramas. La suite completa en `8d6cd8e` ejecutó 91 pruebas: 88 aprobadas y 3 omitidas. Esta suite verifica software, no aprobación del episodio.

### Repetir el ASR sin descargar ni subir medios

```bash
python -m scripts.verificar_asr_video \
  --video /ruta/Intellecta_EP001_PID_Newer_Wave_revision.mp4 \
  --plan /ruta/sincronizacion.json \
  --modelo /ruta/snapshot-local-faster-whisper-small \
  --revision 536b0662742c02347bc0e980a01041f333bce120 \
  --salida /ruta/nuevo-informe-asr.json
```

Para repetir el recorte de escena 3, agregar `--escena 3 --recorte-voz` y usar otro nombre de salida. El comando requiere Python, FFmpeg/ffprobe, dependencias de voz y un snapshot local. `--revision` etiqueta el resultado; no comprueba el origen del snapshot.

**Estado de esta revisión inicial:** no seleccionada como final. La aprobación automatizada se documenta para la [variante atenuada](QA_FINAL_EP001.md). No publicar este corte. MP4, stems y MP3 permanecen fuera de Git.
