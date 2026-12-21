#!/usr/bin/env bash
# Ejecutar exclusivamente en cómputo remoto autorizado.
set -euo pipefail

cd "$(dirname "$0")/.."
DESTINO="${1:-build/voz/modelos}"
mkdir -p "$DESTINO/snac"

MODELO="https://huggingface.co/mradermacher/Llama-3.2-3B-Orpheus-Rioplatense-1795-GGUF/resolve/main/Llama-3.2-3B-Orpheus-Rioplatense-1795.Q4_K_M.gguf"
SNAC="https://huggingface.co/hubertsiuzdak/snac_24khz/resolve/d73ad176a12188fcf4f360ba3bf2c2fbbe8f58ec"

curl -fL --retry 1 --connect-timeout 25 --max-time 600 "$MODELO" -o "$DESTINO/model.gguf.part"
echo "21f2e560a03a4ced4465b35aeb17ce79213ed0877eaf7b9e3999e8293153a63e  $DESTINO/model.gguf.part" | sha256sum -c -
mv "$DESTINO/model.gguf.part" "$DESTINO/model.gguf"

curl -fL --max-time 120 "$SNAC/config.json" -o "$DESTINO/snac/config.json"
curl -fL --max-time 120 "$SNAC/pytorch_model.bin" -o "$DESTINO/snac/pytorch_model.bin.part"
echo "4b8164cc6606bfa627f1a784734c1e539891518f1191ed9194fe1e3b9b4bff40  $DESTINO/snac/pytorch_model.bin.part" | sha256sum -c -
mv "$DESTINO/snac/pytorch_model.bin.part" "$DESTINO/snac/pytorch_model.bin"
