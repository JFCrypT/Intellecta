from pathlib import Path
from PIL import Image,ImageDraw
import subprocess,json,hashlib,sys
import numpy as np
p=Path(sys.argv[1]);intro=Path('ES001_hook_approved.mp4')
def probe(f):
    return json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',str(f)]))['streams']
v=probe(p)
assert len(v)==1 and v[0]['codec_type']=='video'
v=v[0];dur=float(v['duration']);n=int(v['nb_read_frames']);assert (v['width'],v['height'],v['avg_frame_rate'])==(540,960,'24/1')
assert 45<=dur<=60 and n==round(dur*24),(dur,n)
def hashes(f,count):
    data=subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-frames:v',str(count),'-f','framemd5','-']).decode()
    return [line.split(',')[-1].strip() for line in data.splitlines() if not line.startswith('#') and line.strip()]
assert hashlib.sha256(intro.read_bytes()).hexdigest()=="1e4126e38133232f60912f3d18f7b9edf09d03e6441b12b46661548c15f83688"
assert len(hashes(intro,233))==233 and hashes(intro,233)==hashes(p,233),"Opening changed"
subprocess.run(['ffmpeg','-v','error','-i',str(p),'-f','null','-'],check=True)
intro_d=233/24
b=json.loads(Path('extension_boundaries.json').read_text())
bound=[0,intro_d]+[intro_d+x for x in b[1:]]
assert len(bound)==9,(bound,b)
assert abs(bound[-1]-dur)<.06,(bound,dur)
times=[]
for q,(a,z) in enumerate(zip(bound,bound[1:])):
    times.extend([a+.035,a+(z-a)*.28,a+(z-a)*.66,z-.18])
contact=Image.new('RGB',(216*4,404*8),'#071324');d=ImageDraw.Draw(contact)
for j,t in enumerate(times):
    f=Path('/tmp')/('marsfull_%02d.png'%j)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(p),'-frames:v','1','-vf','scale=216:384',str(f)],check=True)
    x=(j%4)*216;y=(j//4)*404;contact.paste(Image.open(f),(x,y));d.text((x+5,y+385),f'{t:.2f}s   escena {j//4+1}',fill='white')
contact.save('ES001_v6_contact.jpg',quality=95)
subprocess.run(['ffmpeg','-v','error','-y','-i',str(p),'-frames:v','1','ES001_v6_cover.png'],check=True)
raw=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-vf','scale=135:240,format=gray','-f','rawvideo','-pix_fmt','gray','-']),dtype=np.uint8).reshape(-1,240,135)
assert len(raw)==n
diff=np.mean(np.abs(raw[1:].astype('int16')-raw[:-1].astype('int16')),axis=(1,2))
moves=[]
for k,(a,z) in enumerate(zip(bound,bound[1:])):
    v=diff[round(a*24):round(z*24)-1]
    moves.append({'scene':k+1,'start':a,'end':z,'active_frame_pct':float(np.mean(v>.01)*100)})
status={'decode':'PASS','opening_first_233_frame_hashes':'EXACT_MATCH','sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'frames':n,'duration':dur,'width':540,'height':960,'fps':24,'audio_streams':0,'scene_boundaries':bound,'visual_samples':times,'motion_by_scene':moves}
Path('ES001_v6_media_QA.json').write_text(json.dumps(status,indent=2))
print(json.dumps(status,indent=2))
