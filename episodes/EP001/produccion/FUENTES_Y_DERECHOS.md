# EP001 · Fuentes, música y voz de la validación privada

- Control angular: [University of Michigan, Inverted Pendulum: PID Controller Design](https://ctms.engin.umich.edu/CTMS/?example=InvertedPendulum&section=ControlPID). Se usa como referencia pedagógica, no como fuente de parámetros ni de material visual. La animación usa un sistema propio carro-péndulo sin fricción con masa puntual y varilla ideal; el ángulo se mide desde la vertical superior, positivo hacia la derecha. Se usa e = θ − 0 con la convención de fuerza positiva hacia la derecha; las tres contribuciones se expresan en N. No se garantiza posición del carro, saturación, seguimiento ni estabilidad global.
- Música: *Electric Dreams*, Scott Buckley, [fuente y licencia del autor](https://www.scottbuckley.com.au/library/electric-dreams/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Descarga: 21/12/2026 (Argentina). SHA-256 del MP3 original: `7c570cd7f2d0611fca3d6e411490bc22e1c95473a93583e93888cbb0472ddcb4`. Cambios: selección de un tramo, mezcla mono, nivel adaptativo y fundidos. La atribución se conserva con la entrega y en una eventual descripción de publicación.
- Voz de revisión: Orpheus Rioplatense 1795 GGUF Q4_K_M, voz de catálogo solicitada `male`, sin grabación de referencia ni clonación. [Ficha del modelo](https://huggingface.co/surus-ai/Llama-3.2-3B-Orpheus-Rioplatense-1795), [modelo base multilingüe](https://huggingface.co/canopylabs/3b-es_it-ft-research_release), [dataset citado por la ficha](https://huggingface.co/datasets/ylacombe/google-argentinian-spanish), [dataset SLR61](https://www.openslr.org/61/). La ficha del ajuste declara Llama 3.2 y SLR61 declara CC BY-SA 4.0. Registrar estas licencias no equivale a dar por cerrada la cadena de derechos/condiciones de salida comercial. No redistribuir los pesos. No publicar.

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

La síntesis por lotes está en `scripts/sintetizar_ep001_lotes.py`: usa el mismo GGUF y SNAC que la versión serial y una implementación explícita del muestreo de tokens, no impone equivalencia de muestras. Evaluar cada frase con ASR y revisión auditiva, conservar semillas y hashes de los archivos efectivos. No interpretar el registro de `male` como aprobación perceptiva del acento.
