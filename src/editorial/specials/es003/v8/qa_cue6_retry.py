import json,subprocess,re,unicodedata
from pathlib import Path
import numpy as np
from faster_whisper import WhisperModel
p=Path(__file__).parent;rt=Path('./specials_master_runtime')
m=WhisperModel(str(rt/'modelos/whisper-small'),device='cpu',compute_type='int8',cpu_threads=3)
t=json.load(open(p/'qa/timing_narrativa.json'))['cues'][5]
def norm(x):
 x=''.join(c for c in unicodedata.normalize('NFD',x.lower()) if not unicodedata.combining(c));return ' '.join(re.findall('[a-z0-9]+',x))
out=[]
for ds,de in [(0,0),(-.06,.06),(.03,-.02),(-.12,.12),(-.2,.2)]:
 a=max(0,t['start']+ds);b=t['end']+de
 x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss',str(a),'-i',str(p/'ES003_V8_MASTER.mp4'),'-t',str(b-a),'-vn','-ac','1','-ar','16000','-f','f32le','-']),np.float32)
 for beam in [5,3,1,8]:
  segs,_=m.transcribe(x,language='es',beam_size=beam,condition_on_previous_text=False,word_timestamps=True)
  txt=' '.join(z.text.strip() for z in segs);q=dict(window=[a,b],beam=beam,text=txt,exact=norm(txt)==norm(t['text']));out.append(q);print(q,flush=True)
  (p/'qa/cue6_retry.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
  if q['exact']:raise SystemExit(0)
