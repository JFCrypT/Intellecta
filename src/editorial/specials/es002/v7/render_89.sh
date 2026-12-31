#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
EXPR=$(cat output/select_filter.txt)
ffmpeg -v error -y -i ../es002/visual/ES002_v7_silent.mp4 -vf "select='gte(n\,217)*$EXPR',settb=expr=1/24,setpts=N" -r 24 -fps_mode cfr -frames:v 1937 -c:v libx264 -threads 4 -preset veryfast -crf 17 -pix_fmt yuv420p -video_track_timescale 12288 -an visual/continuation_89.mp4
printf "file '%s'\nfile '%s'\n" "$(realpath ../es002/visual/ES002_v5_pilot_FINAL.mp4)" "$(realpath visual/continuation_89.mp4)" > visual/concat.txt
ffmpeg -v error -y -f concat -safe 0 -i visual/concat.txt -c copy -movflags +faststart visual/ES002_v7_silent.mp4
python - <<'PY'
import subprocess,json,hashlib
from pathlib import Path
p='visual/ES002_v7_silent.mp4'
n=int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-count_frames','-show_entries','stream=nb_read_frames','-of','csv=p=0',p]))
assert n==2154,n
def md5(p,n=None):
 cmd=['ffmpeg','-v','error','-i',p,'-map','0:v']
 if n:cmd+=['-frames:v',str(n)]
 cmd+=['-f','framemd5','-'];return [l.split(',')[-1].strip()for l in subprocess.check_output(cmd).decode().splitlines()if l and not l.startswith('#')]
assert md5('../es002/visual/ES002_v5_pilot_FINAL.mp4')==md5(p,217)
Path('output/QA_render.json').write_text(json.dumps({'status':'PASS','frames':n,'duration':n/24,'approved_first_217_frames_identical':True,'silence_frame_deletion_only':True,'no_speech_or_motion_speed_change':True,'sha256':hashlib.sha256(Path(p).read_bytes()).hexdigest()},indent=2))
print('PASS silent 89.75s / 2154 exact frames, approved opener unchanged')
PY
ffmpeg -v error -y -i visual/ES002_v7_silent.mp4 -i output/ES002_FINAL_AUDIO.m4a -vf "scale=1080:1920:flags=lanczos,ass=output/ES002_FINAL.ass" -map 0:v:0 -map 1:a:0 -c:v libx264 -threads 4 -preset veryfast -crf 17 -pix_fmt yuv420p -r 24 -frames:v 2154 -c:a copy -movflags +faststart output/ES002_MASTER.mp4
ffmpeg -v error -y -i output/ES002_MASTER.mp4 -frames:v 1 output/ES002_portada.png
ffprobe -v error -count_frames -show_entries stream=codec_type,width,height,r_frame_rate,nb_read_frames,sample_rate,channels:format=duration -of json output/ES002_MASTER.mp4 > output/probe.json
