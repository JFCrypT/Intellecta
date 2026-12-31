#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
A="$1";B="$2";NAME=$(printf '%02d_%02d' "$A" "$B")
export PYTHONPATH=/tmp/intellecta_manim_restore/python
export XDG_CACHE_HOME=/tmp/intellecta_es002_cache
mkdir -p "$XDG_CACHE_HOME"
export ES002_PLAN_PATH="$(pwd)/output/render_frames_plan_$NAME.json"
cd visual
python -m manim --disable_caching -n "$A,$B" -r 540,960 --fps 24 --media_dir "../manim_v7_batch_$NAME" es002_v7.py ES002V7 > "../render_$NAME.log" 2>&1
cd ..
mkdir -p partials
find "manim_v7_batch_$NAME" -name 'uncached_*.mp4' -exec cp {} partials/ \;
python - "$A" "$B" <<'PY'
from pathlib import Path
import sys
a,b=map(int,sys.argv[1:])
for i in range(a,b+1):assert Path(f'partials/uncached_{i:05}.mp4').stat().st_size>1000
print('PASS batch',a,b)
PY
zip -q "ES002_v7_render_batch_$NAME.zip" "output/render_frames_plan_$NAME.json" "render_$NAME.log" $(printf 'partials/uncached_%05d.mp4 ' $(seq "$A" "$B"))
sha256sum "ES002_v7_render_batch_$NAME.zip"
