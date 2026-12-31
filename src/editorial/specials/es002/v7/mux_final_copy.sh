#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
N=$(python -c 'import json;print(json.load(open("output/timeline.json"))["frame_count"])')
ffmpeg -v error -y -i visual/ES002_v7_silent.mp4 -i output/ES002_FINAL_AUDIO.m4a -vf "scale=1080:1920:flags=lanczos,ass=output/ES002_FINAL.ass" -map 0:v:0 -map 1:a:0 -c:v libx264 -threads 4 -preset veryfast -crf 17 -pix_fmt yuv420p -r 24 -frames:v "$N" -c:a copy -movflags +faststart output/ES002_MASTER.mp4
ffmpeg -v error -y -i output/ES002_MASTER.mp4 -frames:v 1 output/ES002_portada.png
ffmpeg -v error -threads 3 -i output/ES002_MASTER.mp4 -f null -
ffprobe -v error -count_frames -show_entries stream=codec_type,width,height,r_frame_rate,nb_read_frames,sample_rate,channels:format=duration -of json output/ES002_MASTER.mp4 > output/probe.json
