from pathlib import Path
import subprocess,json,re,hashlib
import numpy as np
from PIL import Image,ImageDraw
root=Path(__file__).resolve().parent
for ep in ('091','092','093'):
 p=next((root/'media'/'videos'/'Senales_v3'/'960p24').glob(f'EP{ep}_v3_PRELIMINAR.mp4'))
 dest=root/f'EP{ep}';dest.mkdir(exist_ok=True);final=dest/p.name;final.write_bytes(p.read_bytes())
 probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,codec_type,width,height,r_frame_rate,nb_frames','-show_entries','format=duration,size','-of','json',str(final)]))
 marks=[{"scene":a,"start_s":float(b)} for a,b in re.findall(r"MARK\|([^|]+)\|(\d+\.\d+)",(root/f'render{ep}.log').read_text(errors='replace'))]
 times=[]
 for a,b in zip(marks,marks[1:]):
  a['end_s']=b['start_s']; dt=b['start_s']-a['start_s']
  for frac in (.10,.40,.85):times.append(a['start_s']+dt*frac)
 times=[0,.6,2.5]+times
 times=sorted(set(times))
 w,h=180,320; cols=5;rows=(len(times)+cols-1)//cols
 m=Image.new('RGB',(cols*w,rows*(h+22)),'#102433');d=ImageDraw.Draw(m)
 for i,t in enumerate(times):
  raw=subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(final),'-frames:v','1','-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','rgb24','-'])
  assert len(raw)==w*h*3
  x=(i%cols)*w;y=(i//cols)*(h+22);m.paste(Image.frombytes('RGB',(w,h),raw),(x,y));d.text((x+4,y+h+3),f'{t:.2f}s',fill='white')
 m.save(dest/f'EP{ep}_contact_sheet.jpg',quality=93)
 cover=dest/f'EP{ep}_00_portada.png';subprocess.run(['ffmpeg','-v','error','-y','-i',str(final),'-frames:v','1',str(cover)],check=True)
 subprocess.run(['ffmpeg','-v','error','-i',str(final),'-f','null','-'],check=True)
 raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(final),'-t','2','-vf','scale=180:320','-f','rawvideo','-pix_fmt','gray','-'])
 z=np.frombuffer(raw,np.uint8).reshape(-1,320,180).astype(np.float32)
 diff=np.abs(np.diff(z[:,65:235,10:170],axis=0)).mean((1,2))
 j={'probe':probe,'scene_marks':marks,'sha256':hashlib.sha256(final.read_bytes()).hexdigest(),'cover_sha256':hashlib.sha256(cover.read_bytes()).hexdigest(),'first_second_transitions_over_0.1_delta':int(sum(diff[:24]>.1)),'visual_samples_s':times,'all_frames_decoded':'PASS','review':'Await manual visual samples'}
 (dest/f'QA_EP{ep}_visual.json').write_text(json.dumps(j,indent=2))
 print(ep,probe['format']['duration'],probe['streams'][0]['nb_frames'],len(times),j['first_second_transitions_over_0.1_delta'])
