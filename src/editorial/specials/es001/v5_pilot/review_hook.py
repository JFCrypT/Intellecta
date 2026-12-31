from pathlib import Path
from PIL import Image,ImageDraw
import subprocess,json,hashlib,sys
import numpy as np
p=Path(sys.argv[1])
meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',str(p)]))
assert len(meta['streams'])==1
v=meta['streams'][0];assert v['codec_type']=='video'
fps=24;n=int(v['nb_read_frames']);dur=float(v['duration'])
assert (v['width'],v['height'],v['avg_frame_rate'])==(540,960,'24/1')
assert 8<=dur<=10 and n==round(dur*fps)
subprocess.run(['ffmpeg','-v','error','-i',str(p),'-f','null','-'],check=True)
raw=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-vf','scale=135:240,format=gray','-f','rawvideo','-pix_fmt','gray','-']),dtype=np.uint8).reshape(-1,240,135)
assert len(raw)==n
diff=np.mean(np.abs(raw[1:].astype(np.int16)-raw[:-1].astype(np.int16)),axis=(1,2))
times=list(np.linspace(0,dur-.06,15))
contact=Image.new('RGB',(216*5,405*3),'#081527');d=ImageDraw.Draw(contact)
for j,t in enumerate(times):
 f=Path('/tmp')/('mars_cinema_%02d.png'%j)
 subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(p),'-frames:v','1','-vf','scale=216:384',str(f)],check=True)
 x=(j%5)*216;y=(j//5)*405
 contact.paste(Image.open(f),(x,y));d.text((x+5,y+385),f'{t:.2f}s',fill='white')
contact.save('ES001_hook_contact.jpg',quality=95)
subprocess.run(['ffmpeg','-v','error','-y','-i',str(p),'-frames:v','1','ES001_hook_cover.png'],check=True)
status={'decode':'PASS','sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'frames':n,'duration':dur,'width':540,'height':960,'fps':fps,'audio_streams':0,'pixel_motion_fraction':float(np.mean(diff>.01)),'visual_samples':times}
Path('ES001_hook_media_QA.json').write_text(json.dumps(status,indent=2))
print(status)
