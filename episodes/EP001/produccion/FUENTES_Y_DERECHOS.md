# EP001 · Fuentes, música y voz de la validación privada

- Control angular: [University of Michigan, Inverted Pendulum: PID Controller Design](https://ctms.engin.umich.edu/CTMS/?example=InvertedPendulum&section=ControlPID). Se usa como referencia pedagógica, no como fuente de parámetros ni de material visual. La animación usa un sistema propio carro-péndulo sin fricción con masa puntual y varilla ideal; el ángulo se mide desde la vertical superior, positivo hacia la derecha. Se usa e = θ − 0 con la convención de fuerza positiva hacia la derecha; las tres contribuciones se expresan en N. No se garantiza posición del carro, saturación, seguimiento ni estabilidad global.
- Música: *Electric Dreams*, Scott Buckley, [fuente y licencia del autor](https://www.scottbuckley.com.au/library/electric-dreams/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Descarga: 21/12/2026 (Argentina). SHA-256 del MP3 original: `7c570cd7f2d0611fca3d6e411490bc22e1c95473a93583e93888cbb0472ddcb4`. Cambios: selección de un tramo, mezcla mono, nivel adaptativo y fundidos. La atribución se conserva con la entrega y en una eventual descripción de publicación.
- Voz de revisión y motor elegido por el propietario: **Orpheus Rioplatense 1795, GGUF Q4_K_M, voz de catálogo `male`**. Síntesis directa en cómputo remoto autorizado, sin muestra de referencia, clonación ni cambio de proveedor. SHA-256 del GGUF utilizado: `21f2e560a03a4ced4465b35aeb17ce79213ed0877eaf7b9e3999e8293153a63e`. Mantener este modelo y corregir las tomas que no pasen QA.

## Voz: derechos y alcance de la revisión pública · 22/12/2026

| Componente | Evidencia y condiciones |
| --- | --- |
| Ajuste rioplatense y GGUF | La [ficha original de marianbasti](https://huggingface.co/marianbasti/Llama-3.2-3B-Orpheus-Rioplatense-1795) declara Llama 3.2 y documenta el linaje de ajuste. [mradermacher publica la cuantización](https://huggingface.co/mradermacher/Llama-3.2-3B-Orpheus-Rioplatense-1795-GGUF); cuantizar no reemplaza los términos de las fuentes. |
| Base Meta | La [Llama 3.2 Community License](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) permite uso comercial sujeto a sus condiciones, legislación aplicable y [política de uso aceptable](https://www.llama.com/llama3_2/use-policy). Sus obligaciones de redistribución no se eluden mediante la cuantización. Intellecta no empaqueta ni redistribuye pesos. |
| Ajuste intermedio Canopy | La [ficha pública](https://huggingface.co/canopylabs/3b-es_it-ft-research_release) declara Apache 2.0. No se observó en la ficha una cláusula pública no comercial o exclusivamente de investigación. Los archivos están sujetos a un acceso condicionado; no se verificaron independientemente los términos visibles tras autenticarse. No asumir que el nombre `research_release` prueba una restricción ni que la etiqueta de licencia elimina las condiciones efectivamente aplicables. |
| Corpus de entrenamiento citado | La ficha refiere al [dataset de ylacombe](https://huggingface.co/datasets/ylacombe/google-argentinian-spanish), procedente de [OpenSLR SLR61](https://www.openslr.org/61/). [El estudio de Guevara-Rukoz et al.](https://aclanthology.org/2020.lrec-1.801.pdf#page=2) describe el corpus para TTS, con grabaciones de 13 hablantes varones y 31 mujeres en Buenos Aires. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) permite usos comerciales y exige atribución y compartir igual si se difunde material adaptado. No se incorporaron clips del corpus. |
| Decodificador | La ficha de [SNAC 24 kHz](https://huggingface.co/hubertsiuzdak/snac_24khz) declara MIT. |

**Control de originalidad textual:** se compararon las 12 tomas del guion vigente con los 5.739 registros de transcripción SLR61, normalizando el texto. No hay tomas completas idénticas ni una oración completa del corpus de siete palabras o más contenida en las tomas. Esto respalda que el guion es propio; no es una comparación de audio, no descarta memorización o parecido acústico y no certifica derechos de voz. El episodio usa guion original y síntesis nueva sin clips identificados del corpus.

**Conclusión de trabajo:** para esta narración nueva y sin redistribuir corpus ni modelos, el uso comercial es compatible con los términos públicos revisados, condicionado a respetar licencias, términos de acceso efectivamente aplicables, derechos de terceros y las reglas vigentes del destino. [Creative Commons](https://creativecommons.org/using-cc-licensed-works-for-ai-training-2/) distingue las obligaciones del corpus y las de una salida que reproduzca o adapte material licenciado. Conservar atribuciones y no asumir que toda salida sea automáticamente una adaptación, ni lo contrario. Si aparece material reconocible o un término incompatible, no publicar hasta resolverlo. La revisión no concede garantías ni sustituye derechos de imagen, voz, personalidad o privacidad que puedan aplicar por separado.

**Créditos y divulgación:** identificar la narración como voz sintética de catálogo y aplicar el etiquetado de IA cuando corresponda. Conservar el crédito del ajuste rioplatense, del corpus SLR61 con enlace y CC BY-SA 4.0, y el crédito musical separado. El permiso documental no aprueba acento, naturalidad, semejanza acústica ni el montaje.

## Reproducción del montaje de revisión

En un entorno remoto autorizado con Python, FFmpeg, Inter y las dependencias de `requirements*.txt`:

```bash
export INTELLECTA_FONT_DIR="$(bash scripts/preparar_fuentes.sh)"
bash scripts/descargar_modelos_voz.sh
python -m src.voz.orpheus --pesos build/voz/modelos/model.gguf --snac build/voz/modelos/snac --voz male --srt episodes/EP001/produccion/guion.srt --salida build/ep001/inicial
python -m src.voz.seleccion --pesos build/voz/modelos/model.gguf --snac build/voz/modelos/snac --asr build/voz/modelos/whisper-small --origen build/ep001/inicial --salida build/ep001/seleccion --intentos 5
python -m scripts.montar_ep001 --raiz build/ep001 --musica /ruta/Electric_Dreams.mp3
```

Usar una carpeta de salida nueva para cada intento. La música de regresión histórica del repositorio no sustituye a la pista con derechos documentados. Descargar el original solo desde la fuente del autor, comprobar su hash y conservar el crédito.

### Pendientes antes de publicar

La síntesis por lotes está en `scripts/sintetizar_ep001_lotes.py`: usa el mismo GGUF y SNAC que la versión serial y una implementación explícita del muestreo de tokens, no impone equivalencia de muestras. Evaluar cada frase con ASR y revisión auditiva, conservar semillas y hashes de los archivos efectivos. No interpretar el registro de `male` ni la coincidencia ASR como aprobación perceptiva del acento. Revisar escucha real, prosodia, pronunciación y calidad del audio montado; si algo falla, seleccionar o regenerar la toma con el mismo modelo. EP001 permanece en revisión privada hasta superar todos los controles.
