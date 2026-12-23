"""Cotejo de WAV por cue, evitando incompatibilidad PyAV con ndarray 16k."""
import os,json,pathlib,wave,hashlib,re,unicodedata,numpy as np
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
root=pathlib.Path(__file__).parent;out=root/os.getenv('INTELLECTA_CUE_DIR','voice-cues')
def norm(s):
 return re.findall(r'\w+', ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)))
m=WhisperModel(str(root/'build/voz/modelos/whisper-medium'),device='cpu',compute_type='int8',cpu_threads=2,num_workers=1)
for p in sorted(out.glob('voz_*.wav')):
 i=int(p.stem.split('_')[-1]);
 if i not in (6,11,16,17,19,20,22,23):continue
 asr=out/f'asr_medium_{i:02}.json';meta=out/f'voz_{i:02}.json'
 if not meta.exists():continue
 z=json.loads(meta.read_text());sha=hashlib.sha256(p.read_bytes()).hexdigest()
 if sha!=z['sha256']:raise ValueError(f'hash mismatch {p}')
 if asr.exists() and json.loads(asr.read_text()).get('sha256')==sha:continue
 with wave.open(str(p),'rb') as f:
  assert f.getnchannels()==1 and f.getsampwidth()==2 and f.getframerate()==24000
  x=np.frombuffer(f.readframes(f.getnframes()),dtype='<i2').astype(np.float32)/32768
 x=resample_poly(x,2,3).astype(np.float32)
 segments,_=m.transcribe(x,language='es',beam_size=5,word_timestamps=True,condition_on_previous_text=False)
 ss=list(segments);obs=' '.join(s.text.strip() for s in ss)
 r={'cue':i,'sha256':sha,'expected':z['texto'],'transcription':obs,'exact_normalized':norm(z['texto'])==norm(obs),'words':[{'text':w.word,'start':w.start,'end':w.end,'probability':w.probability} for s in ss for w in s.words]}
 asr.write_text(json.dumps(r,ensure_ascii=False,indent=2));print(json.dumps({k:r[k] for k in ['cue','expected','transcription','exact_normalized']},ensure_ascii=False),flush=True)

