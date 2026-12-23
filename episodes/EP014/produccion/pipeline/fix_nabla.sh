#!/usr/bin/env bash
# Apply local typographic repair to scene 2; preserve AAC bitstream.
set -euo pipefail
a=$(python -c 'import json;p=json.load(open("final_candidate/plan.json"));print(min(x["first_frame"] for x in p["segments"] if x["scene"]==2))')
b=$(python -c 'import json;p=json.load(open("final_candidate/plan.json"));print(max(x["last_frame_exclusive"] for x in p["segments"] if x["scene"]==2)-1)')
ffmpeg -v error -y -i final_candidate/EP014_CANDIDATO_FINAL.mp4 -i final_candidate/patch_nabla.png -filter_complex "[0:v][1:v]overlay=88:968:enable='between(n,$a,$b)'[v]" -map '[v]' -map 0:a -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -threads 4 -c:a copy -movflags +faststart final_candidate/EP014_NABLA_CORREGIDA.mp4
