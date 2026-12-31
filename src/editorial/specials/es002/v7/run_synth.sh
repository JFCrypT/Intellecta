#!/bin/bash
set -eu
cd "$(dirname "$0")"
R="$(cd ../.. && pwd)/specials_master_runtime"
export PYTHONPATH="$R/python:$R/asr:$R/deps:$R/src"
export XDG_CACHE_HOME=/tmp/intellecta_es002_cache
mkdir -p "$XDG_CACHE_HOME"
flock "$(cd ../.. && pwd)/specials_master_voice.lock" python synth.py --seeds 42,2026,1337,777 "$@"
