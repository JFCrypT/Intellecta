from pathlib import Path
import json,subprocess,hashlib
import numpy as np
root=Path(__file__).parent.parent;out=root/'final'; p=out/'Intellecta_ES001_TCP_IP_Marte.mp4'
t=json.loads((out/'TIMELINE.json').read_text());probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)]))
v=next(s for s in probe['streams']if s['codec_type']=='video');a=next(s for s in probe['streams']if s['codec_type']=='audio')
assert v['codec_name']=='h264' and a['codec_name']=='aac' and int(v['width'])==1080 and int(v['height'])==1920 and v['r_frame_rate']=='30/1'
assert int(v['nb_frames'])==t['frames']
pr=subprocess.Popen(['ffmpeg','-v','error','-i',str(p),'-vf','scale=135:240','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
n,blank=0,0;size=135*240*3;last=None;dups=0
while True:
 b=pr.stdout.read(size)
 if not b:break
 assert len(b)==size
 x=np.frombuffer(b,dtype=np.uint8);n+=1;blank+=int(x.std()<3)
 dups+=int(last==b);last=b
assert pr.wait()==0 and n==t['frames'] and blank==0,(n,blank)
subprocess.run(['ffmpeg','-y','-v','error','-i',str(p),'-frames:v','1',str(out/'PORTADA_ES001.png')],check=True)
def sha(f):return hashlib.file_digest(f.open('rb'),'sha256').hexdigest()
meta={'codec':v['codec_name'],'audio_codec':a['codec_name'],'resolution':[v['width'],v['height']],'fps':v['r_frame_rate'],'duration_s':t['duration_s'],'decoded_frames':n,'blank_frames':blank,'unchanged_thumbnail_frames':dups,'video_sha256':sha(p),'bytes':p.stat().st_size,'cover_sha256':sha(out/'PORTADA_ES001.png'),'status':'PASS technical; manual contact-sheet visual review still required.'}
(out/'QA_VIDEO_TECNICA.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2));print(meta)
