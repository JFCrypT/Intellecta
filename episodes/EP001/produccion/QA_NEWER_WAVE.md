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
| Texto | Se mantuvo el guion y la toma de voz. El ASR 111/111 de la revisión anterior no sustituye la comprobación del AAC de esta mezcla. |

## Comparación semántica exploratoria

[LAION CLAP](https://huggingface.co/laion/clap-htsat-unfused), revisión `8fa0f1c6d0433df6e97c127f64b2a1d6c0dcda8a`, compara similitud del audio con descripciones seleccionadas. Entre seis ventanas de *Electric Dreams*, «melancólica/ambient» predominó en energía en 4/6 y «ambient» en género en 2/6. En 16 ventanas de *Newer Wave* quedaron primeras «synthwave» y «enérgica/rítmica» en género y energía respectivamente. En las seis primeras ventanas (que empiezan en 1, 12, 23, 34, 45 y 54 s), la alternativa instrumental sin canto ganó 6/6. La ventana que comienza a los 164 s, fuera del recorte, favoreció una etiqueta de canto. Esto es una inferencia relativa al conjunto de descripciones, no una identificación musical exhaustiva, ni prueba de ausencia de canto, licencia o escucha humana. [Evidencia estructurada](QA_NEWER_WAVE.json).

**Estado: cuarentena.** No hay aprobación perceptiva de esta mezcla ni del acento, pronunciación o naturalidad. No publicar ni avanzar a otro episodio. El MP4, los stems y el MP3 no están en Git.
