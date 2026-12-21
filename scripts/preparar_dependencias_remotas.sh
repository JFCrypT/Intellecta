#!/usr/bin/env bash
# Solo ejecución remota previamente autorizada; no activa facturación.
set -euo pipefail
cd "$(dirname "$0")/.."
python -m pip install --no-cache-dir -r requirements.txt -r requirements-operacion.txt
python -m pip install --no-cache-dir --only-binary=:all: llama-cpp-python==0.3.38 \
  --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/cpu
python -m pip install --no-cache-dir torch==2.7.1 --index-url https://download.pytorch.org/whl/cpu
python -m pip install --no-cache-dir snac==1.2.1 faster-whisper==1.2.1
