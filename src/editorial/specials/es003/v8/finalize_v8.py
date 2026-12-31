import json,subprocess,hashlib,math
from pathlib import Path
import numpy as np
p=Path(__file__).resolve().parent;visual=p.parent/'rendered/ES003_v8_narrative_visual.mp4';dest=p/'ES003_V8_MASTER.mp4';qa=p/'qa'
tim=json.loads((qa/'timing_narrativa.json').read_text());N=tim['frames']
subprocess.run(['ffmpeg','-y','-v','error','-i',str(visual),'-i',str(p/'mezcla.wav'),'-vf',f'scale=1080:1920:flags=lanczos,ass={p/"subtitulos.ass"}','-map','0:v','-map','1:a','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-threads','3','-frames:v',str(N),'-movflags','+faststart',str(dest)],check=True)
subprocess.run(['ffmpeg','-y','-v','error','-i',str(dest),'-frames:v','1',str(p/'portada.png')],check=True)
def run(*cmd):return subprocess.check_output(cmd)
def ff(*cmd):return run('ffmpeg','-v','error',*cmd)
probe=json.loads(run('ffprobe','-v','error','-show_streams','-show_format','-count_frames','-of','json',str(dest)))
v=next(s for s in probe['streams'] if s['codec_type']=='video');a=next(s for s in probe['streams'] if s['codec_type']=='audio')
assert int(v['nb_read_frames'])==N and v['r_frame_rate']=='24/1' and v['width']==1080 and v['height']==1920 and v['codec_name']=='h264'
assert a['codec_name']=='aac' and a['sample_rate']=='48000' and abs(float(v['duration'])-N/24)<.001
ff('-i',str(dest),'-f','null','-')
x=np.frombuffer(ff('-i',str(dest),'-vn','-ar','48000','-ac','1','-f','f32le','-'),np.float32)
y=np.frombuffer(ff('-i',str(p/'mezcla.wav'),'-ar','48000','-ac','1','-f','f32le','-'),np.float32);n=min(len(x),len(y));corr=float(np.corrcoef(x[:n],y[:n])[0,1])
assert corr>.99 and max(abs(x))<.9
frame=ff('-i',str(dest),'-frames:v','1','-pix_fmt','rgb24','-f','rawvideo','-')
cover=ff('-i',str(p/'portada.png'),'-frames:v','1','-pix_fmt','rgb24','-f','rawvideo','-')
assert frame==cover
subs=json.loads((qa/'subtitles.json').read_text());assert subs[0]['start']>0
for s in subs:s['cps']=len(s['text'])/max(.001,s['end']-s['start'])
q=dict(probe=probe,frame_count=N,duration=N/24,full_decode=True,aac_mix_correlation=corr,peak=float(max(abs(x))),cover_matches_frame0=True,subtitles_max_CPS=max(x['cps'] for x in subs),sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),status='WAIT_DECODED_ASR_AND_VISUAL_QA')
(qa/'AV_QA.json').write_text(json.dumps(q,indent=2));print(json.dumps({k:v for k,v in q.items() if k!='probe'},indent=2))
