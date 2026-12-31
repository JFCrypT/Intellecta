import sys,subprocess,json,hashlib
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
f=Path(sys.argv[1]);bound=json.loads(Path('ES001_v4_boundaries.json').read_text())
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(f)]))
streams=probe['streams'];assert len(streams)==1 and streams[0]['codec_type']=='video'
v=streams[0];assert (v['width'],v['height'],v['avg_frame_rate'])==(540,960,'24/1')
frames=int(v['nb_read_frames']);duration=float(v['duration'])
assert frames==round(bound[-1]*24)==round(duration*24)
subprocess.run(['ffmpeg','-nostdin','-v','error','-i',str(f),'-f','null','-'],check=True)
a=np.frombuffer(subprocess.check_output(['ffmpeg','-nostdin','-v','error','-i',str(f),'-vf','scale=135:240,format=gray','-f','rawvideo','-pix_fmt','gray','-']),dtype='uint8').reshape(-1,240,135)
assert len(a)==frames
diff=np.mean(np.abs(a[1:].astype('int16')-a[:-1].astype('int16')),axis=(1,2))
static=diff<.01
runs=[];start=None
for i,z in enumerate(static):
 if z and start is None:start=i
 if not z and start is not None:runs.append((i-start,start/24));start=None
if start is not None:runs.append((len(static)-start,start/24))
maxfreeze=max(runs,default=(0,0))
scenes=[]
for idx,(st,en) in enumerate(zip(bound,bound[1:])):
 z=diff[round(st*24):max(round(en*24)-1,round(st*24)+1)]
 scenes.append({'scene':idx+1,'start':st,'end':en,'duration':round(en-st,4),'active_frame_pct':round(float(np.mean(z>.01))*100,2),'avg_luma_change':round(float(np.mean(z)),3)})
times=[0,.6,1.5,3.,4.8,6.]
for st,en in zip(bound[1:-1],bound[2:]):times.extend([st+.08,(st+en)/2,en-.2])
sheet=Image.new('RGB',(225*5,420*((len(times)+4)//5)),'#061124');d=ImageDraw.Draw(sheet)
for k,t in enumerate(times):
 x=k%5*225;y=k//5*420;p=Path('/tmp')/f'es001v4_final_{k}.png'
 subprocess.run(['ffmpeg','-y','-nostdin','-v','error','-ss',str(t),'-i',str(f),'-frames:v','1','-vf','scale=225:400',str(p)],check=True)
 sheet.paste(Image.open(p),(x,y));d.text((x+7,y+402),f'{t:.2f} s',fill='white')
sheet.save('ES001_v4_contact.jpg',quality=95)
subprocess.run(['ffmpeg','-y','-nostdin','-v','error','-i',str(f),'-frames:v','1','ES001_v4_cover.png'],check=True)
qa={'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'frame_count':frames,'duration':duration,'width':540,'height':960,'fps':24,'audio_stream_count':0,'decode':'PASS','samples':times,'scene_motion':scenes,'longest_identical_frames_run_s':maxfreeze[0]/24,'longest_identical_frames_start_s':maxfreeze[1]}
assert maxfreeze[0]/24<2.25
assert all(x['active_frame_pct']>60 for x in scenes[:-1]),scenes
# Closing has a deliberately readable stationary epilogue; its motion score is reported as measured.
Path('ES001_v4_media_qa.json').write_text(json.dumps(qa,indent=2))
print(json.dumps(qa,indent=2))
