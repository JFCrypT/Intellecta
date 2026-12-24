import json,pathlib,wave,hashlib,re,unicodedata,numpy as np,sys
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
root=pathlib.Path(__file__).parent;out=root/'voice-cues/retakes';kind=sys.argv[1] if len(sys.argv)>1 else 'small'
def norm(s):
 s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
 for w,n in [('veintitrés',23),('veintitres',23),('diecinueve',19),('quince',15),('ocho',8),('seis',6),('cinco',5),('dos',2)]:s=re.sub(r'\b'+w+r'\b',str(n),s)
 s=re.sub(r'\ba[ ,]+e[ ,]+(?:ese|s)\b','aes',s)
 return re.findall(r'\w+',s)
m=WhisperModel(str(root/'modelos'/('whisper-'+kind)),device='cpu',compute_type='int8',cpu_threads=2,num_workers=1)
for p in sorted(out.rglob('voz_*.wav')):
 meta=p.with_suffix('.json');qa=p.parent/f'asr_{kind}.json'
 if not meta.exists():continue
 z=json.loads(meta.read_text());sha=hashlib.sha256(p.read_bytes()).hexdigest();assert sha==z['sha256']
 if qa.exists() and json.loads(qa.read_text()).get('sha256')==sha:continue
 with wave.open(str(p),'rb') as f:x=np.frombuffer(f.readframes(f.getnframes()),dtype='<i2').astype(np.float32)/32768
 ss,_=m.transcribe(resample_poly(x,2,3).astype(np.float32),language='es',beam_size=5,condition_on_previous_text=False)
 obs=' '.join(t.text.strip() for t in ss)
 r={'cue':z['cue'],'sha256':sha,'expected':z['texto'],'transcription':obs,'exact_normalized':norm(z['texto'])==norm(obs)}
 qa.write_text(json.dumps(r,ensure_ascii=False,indent=2));print(r,flush=True)
