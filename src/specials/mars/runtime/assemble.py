from pathlib import Path
import json,subprocess
root=Path(__file__).parent.parent;out=root/'final';tim=json.loads((out/'TIMELINE.json').read_text())
media=root/'media_final/videos/final_manim/1920p30';partials=media/'partial_movie_files/MarsFinal';paths=[]
def frames(p):
 return int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames','-of','csv=p=0',str(p)]).decode().strip())
def run(x):subprocess.run(x,check=True)
# Each animation is exact to the voice frame lattice. Correct only rounding at partial endpoints.
for i,target in enumerate(tim['animation_frames']):
 p=partials/f'uncached_{i:05d}.mp4';assert p.is_file();n=frames(p)
 if n!=target:
  assert abs(n-target)<=2,(i,n,target)
  q=out/f'part_{i:02d}_aligned.mp4'
  run(['ffmpeg','-y','-v','error','-i',str(p),'-vf',f'tpad=stop_mode=clone:stop_duration=0.1,trim=end_frame={target},setpts=N/(30*TB)','-an','-c:v','libx264','-preset','fast','-crf','17','-r','30','-pix_fmt','yuv420p',str(q)]);assert frames(q)==target;p=q
 paths.append(p)
concat=out/'concat.txt';concat.write_text('\n'.join(f"file '{p.resolve()}'" for p in paths)+'\n')
# Decode and burn ASS captions at native 1080x1920. AAC source is the exact frame-aligned mix.
p=out/'Intellecta_ES001_TCP_IP_Marte.mp4'
run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(concat),'-i',str(out/'mix.wav'),'-vf',f'ass={str(out/"subtitulos.ass")}','-map','0:v:0','-map','1:a:0','-frames:v',str(tim['frames']),'-c:v','libx264','-crf','20','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-metadata','title=ES001 — ¿Por qué TCP/IP no funciona igual en Marte?',str(p)])
assert frames(p)==tim['frames']
print(p,frames(p),p.stat().st_size)
