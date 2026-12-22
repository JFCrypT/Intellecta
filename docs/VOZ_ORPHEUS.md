# Intellecta — Motor de voz rioplatense y montaje EP001 v0.2
> Registro histórico. Sigue vigente el mismo Orpheus Rioplatense 1795 en voz de catálogo `male`, sin referencia ni clonación; ver [decisión vigente](VOZ_MASCULINA.md) y [revisión documental de derechos](../episodes/EP001/produccion/FUENTES_Y_DERECHOS.md). La muestra `female` y sus pendientes corresponden solo a este piloto.
Fecha: 21/12/2026

## Estado
La API de SURUS quedó bloqueada por una configuración del dominio (Cloudflare 1014). Se conserva el adaptador anterior, pero esta prueba no depende de SURUS: la síntesis se ejecutó directamente en CPU del entorno remoto de ChatGPT con pesos públicos, sin una cuenta ni una API de pago. Este entorno es efímero; no es una infraestructura productiva permanente.

Modelo GGUF Q4_K_M de Orpheus Rioplatense 1795, 2,09 GB. Se solicitó el identificador de voz de catálogo `female`; la respuesta de voz requiere revisión auditiva. No se usó grabación de referencia, clonación ni entrenamiento. Se verificaron los hashes de los pesos del modelo y el decodificador SNAC antes de la inferencia. La cuantización procede de mradermacher. La licencia declarada del modelo es Llama 3.2; el conjunto SLR61 publicado por OpenSLR tiene CC BY-SA 4.0. Las condiciones del modelo base, del fine-tuning, del conjunto de datos y de las salidas deben aclararse antes de uso comercial. El primer video permanece en cuarentena.

## Reproducción del piloto
**Ejecutar los siguientes comandos solo en un entorno de cómputo remoto autorizado**, tras verificar su disponibilidad y que no pueda generar cargos adicionales. No instalar ni ejecutar en la notebook del propietario.

Python 3.12, FFmpeg con libx264/AAC, tipografías Inter Regular y Bold (archivos Inter-Regular.otf e Inter-Bold.otf en INTELLECTA_FONT_DIR), dependencias científicas originales y las nuevas dependencias de voz. Crear un entorno remoto y, en la raíz del repositorio:

```bash
python -m pip install -r requirements.txt
python -m pip install --only-binary=:all: llama-cpp-python==0.3.38 --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/cpu
python -m pip install torch==2.7.1 --index-url https://download.pytorch.org/whl/cpu
python -m pip install snac==1.2.1 faster-whisper==1.2.1

bash scripts/descargar_modelos_voz.sh

python -m src.voz.orpheus \
    --pesos build/voz/modelos/model.gguf \
    --snac build/voz/modelos/snac \
    --salida build/EP001/voz \
    --srt episodes/EP001/subtitles/subtitulos.srt \
    --voz female \
    --semillas 43,42,42,42,42,42,43,44

python -m src.voz.montaje \
    --voces build/EP001/voz \
    --salida build/EP001/narrado
```

Las semillas corresponden a las tomas seleccionadas en la prueba efectiva. No se promete identidad byte a byte al cambiar librerías, hardware o compilación. El motor sintetiza cada frase y verifica el token de fin y los siete slots SNAC. El montaje reevalúa cada fotograma según la duración de cada toma, normaliza el volumen y crea subtítulos por frase con tolerancia de silencio de entrada/salida. El video conserva las animaciones de la v0.1, no las reemplaza por fotografías. Los modelos y archivos de trabajo viven en build/, excluido de Git; no versionar pesos.

Para evaluación de la transcripción, disponer en el runtime de un snapshot local de Systran/faster-whisper-small (modelo de ASR, no TTS):
```bash
python -m src.voz.qa_transcripcion \
    --modelo build/voz/modelos/whisper-small \
    --voces build/EP001/voz \
    --guion build/EP001/voz/narracion.json \
    --salida build/EP001/qa_transcripcion.json
```

El reconocedor small alcanzó coincidencia textual normalizada en las 53 palabras del guion después de seleccionar variantes con semillas 43 y 44. Es un control de inteligibilidad automático, no una prueba del acento, la calidad humana, prosodia o fidelidad absoluta; se normalizaron acentos, mayúsculas y puntuación. El resultado técnico no habilita publicación.

## Resultados
Ver episodes/EP001/versiones/v0.2/. Conserva las evidencias de la versión narrada, separadas de los archivos de v0.1. Incluye WAV de ocho frases, sincronización, metadatos del modelo, comparación ASR, análisis FFprobe y MP4. El MP4 y WAV se excluyen de Git por .gitignore y se entregan en el ZIP. Sin servicios contratados ni cuentas de publicación creadas.

## Validación pendiente
- Evaluación auditiva humana de timbre, acento argentino, pronunciación y consistencia.
- Derechos de explotación comercial de las salidas y obligaciones aplicables.
- Aprobación comparativa visual y prueba móvil.
- Runtime persistente autorizado con presupuesto cero o presupuesto expresamente aprobado.
- No publicar mientras estos filtros críticos no estén aprobados.

## Fuentes
- https://huggingface.co/surus-ai/Llama-3.2-3B-Orpheus-Rioplatense-1795
- https://huggingface.co/mradermacher/Llama-3.2-3B-Orpheus-Rioplatense-1795-GGUF
- https://huggingface.co/hubertsiuzdak/snac_24khz
- https://github.com/canopyai/Orpheus-TTS
- https://github.com/abetlen/llama-cpp-python
- https://www.openslr.org/61
- https://huggingface.co/Systran/faster-whisper-small
