#!/usr/bin/env bash
# Exclusivamente para cómputo remoto autorizado. No publica contenido.
set -euo pipefail
cd "$(dirname "$0")/.."
: "${INTELLECTA_FONT_DIR:?Configurar carpeta remota de fuentes Inter Regular y Bold}"
MODELOS="${1:-build/voz/modelos}"
DESTINO="${2:-build/EP001/v0.3}"
mkdir -p "$DESTINO"
python -m src.voz.orpheus --pesos "$MODELOS/model.gguf" --snac "$MODELOS/snac" \
    --srt episodes/EP001/subtitles/subtitulos.srt --salida "$DESTINO/inicial" \
    --voz male --semillas 43,42,42,42,42,42,43,44
python -m src.voz.seleccion --pesos "$MODELOS/model.gguf" --snac "$MODELOS/snac" \
    --asr "$MODELOS/whisper-small" --origen "$DESTINO/inicial" --salida "$DESTINO/seleccion" --intentos 3
python -m src.voz.montaje --voces "$DESTINO/seleccion" --salida "$DESTINO/montaje"
