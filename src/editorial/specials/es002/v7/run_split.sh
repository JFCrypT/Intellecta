#!/bin/bash
set -eu
cd "$(dirname "$0")"
R="$(cd ../.. && pwd)/specials_master_runtime"
export PYTHONPATH="$R/python:$R/asr:$R/deps:$R/src"
export XDG_CACHE_HOME=/tmp/intellecta_es002_cache
flock "$(cd ../.. && pwd)/specials_master_voice.lock" python synth_split.py "$@"
