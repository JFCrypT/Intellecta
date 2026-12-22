#!/usr/bin/env bash
# Solo cómputo remoto autorizado. Las descargas se validan antes de usarse.
set -euo pipefail
cd "$(dirname "$0")/.."
DESTINO="${1:-build/voz/modelos}"
mkdir -p "$DESTINO/snac" "$DESTINO/whisper-small"

descargar() {
    local url="$1" destino="$2" sha="$3" limite="$4"
    if [ -f "$destino" ] && printf '%s  %s\n' "$sha" "$destino" | sha256sum -c --status ; then
        printf 'Verificado, reutilizado: %s\n' "$destino"
        return
    fi
    curl -fsSL --retry 1 --connect-timeout 25 --max-time "$limite" "$url" -o "$destino.part"
    printf '%s  %s\n' "$sha" "$destino.part" | sha256sum -c -
    mv "$destino.part" "$destino"
}

HF=https://huggingface.co
GGUF="$HF/mradermacher/Llama-3.2-3B-Orpheus-Rioplatense-1795-GGUF/resolve/main/Llama-3.2-3B-Orpheus-Rioplatense-1795.Q4_K_M.gguf"
SNAC="$HF/hubertsiuzdak/snac_24khz/resolve/d73ad176a12188fcf4f360ba3bf2c2fbbe8f58ec"
REV=536b0662742c02347bc0e980a01041f333bce120
ASR="$HF/Systran/faster-whisper-small/resolve/$REV"

descargar "$GGUF" "$DESTINO/model.gguf" 21f2e560a03a4ced4465b35aeb17ce79213ed0877eaf7b9e3999e8293153a63e 600
descargar "$SNAC/config.json" "$DESTINO/snac/config.json" e119b9366d4f5e73c6ca5f31137c4ff361578bbb132953a5203afe037c4012be 120
descargar "$SNAC/pytorch_model.bin" "$DESTINO/snac/pytorch_model.bin" 4b8164cc6606bfa627f1a784734c1e539891518f1191ed9194fe1e3b9b4bff40 180
descargar "$ASR/config.json" "$DESTINO/whisper-small/config.json" b55496ac7940a7ae47d2c01eab40edfd8701feec1229d9cce3b40014383fb828 120
descargar "$ASR/tokenizer.json" "$DESTINO/whisper-small/tokenizer.json" fb7b63191e9bb045082c79fd742a3106a12c99513ab30df4a0d47fa6cb6fd0ab 120
descargar "$ASR/vocabulary.txt" "$DESTINO/whisper-small/vocabulary.txt" 34ce3fe1c5041027b3f8d42912270993f986dbc4bb34cf27f951e34a1e453913 120
descargar "$ASR/model.bin" "$DESTINO/whisper-small/model.bin" 3e305921506d8872816023e4c273e75d2419fb89b24da97b4fe7bce14170d671 480

printf '%s\n' "$REV" > "$DESTINO/whisper-small/revision.txt"
