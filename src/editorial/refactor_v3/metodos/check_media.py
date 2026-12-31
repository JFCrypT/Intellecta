from pathlib import Path
from PIL import Image,ImageDraw
import subprocess,json,numpy as np
p=Path(__file__).resolve().parent
out={}
for ep in ['EP007','EP010','EP011']:
 f=p/'media/videos/metodos_v3/960p24'/f'{ep}.mp4'
 meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(f)]))
 v=[s for s in meta['streams'] if s['codec_type']=='video'][0]; dur=float(meta['format']['duration'])
 assert (v['width'],v['height'],v['r_frame_rate'])==(540,960,'24/1')
 assert len(meta['streams'])==1
 sample=np.linspace(0,max(0,dur-.3),10)
 sh=Image.new('RGB',(5*216,2*402),'#071A28');d=ImageDraw.Draw(sh)
 for k,t in enumerate(sample):
  raw=subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(f),'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'])
  im=Image.frombytes('RGB',(540,960),raw)
  if k==0:im.save(p/f'{ep}_cover.png')
  x=k%5*216;y=k//5*402;sh.paste(im.resize((216,384)),(x,y));d.text((x+5,y+384),f'{t:.1f}s',fill='white')
 sh.save(p/f'{ep}_contact.jpg',quality=94)
 # decode total frames; quantify motion in non-header region.
 data=subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-vf','scale=135:240','-f','rawvideo','-pix_fmt','rgb24','-'])
 frames=np.frombuffer(data,np.uint8).reshape(-1,240,135,3)
 m=(np.abs(np.diff(frames[:,38:224].astype(np.int16),axis=0)).mean(axis=(1,2,3)))
 out[ep]={'duration_s':dur,'decoded_frames':len(frames),'frame_rate':v['r_frame_rate'],'dimensions':[540,960],'audio':False,'fraction_frames_motion_mae_gt_0.04':float((m>.04).mean()),'motion_mae_p95':float(np.quantile(m,.95)),'size_bytes':f.stat().st_size}
 print(ep,out[ep])
(p/'qa_media.json').write_text(json.dumps(out,indent=2))
