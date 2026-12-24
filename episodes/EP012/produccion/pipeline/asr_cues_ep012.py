"""Per-cue independent ASR; no claim of identity or human listening."""
import json, sys, re, wave, unicodedata, hashlib
from pathlib import Path
from difflib import SequenceMatcher
import numpy as np
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
ROOT=Path(__file__).resolve().parent
variant=sys.argv[1] if len(sys.argv)>1 else 'small'
model=WhisperModel(str(ROOT/'build/voz/modelos'/f'whisper-{variant}'), device='cpu',compute_type='int8',cpu_threads=1,num_workers=1)
def norm(s):
 s=unicodedata.normalize('NFKD',s.lower())
 s=''.join(c for c in s if not unicodedata.combining(c))
 for a,b in [('diecinueve','19'),('dos mil veintiseis','2026'),('open ai','openai'),('open ei ai','openai'),('open a i','openai'),('em ai ti','mit'),('m i t','mit'),('funcion ele','funcion l'),('en ese igual','en s igual')]:
  s=s.replace(a,b)
 s=re.sub(r'(?<=\d)[.,](?=\d{3}\b)','',s)
 for a,b in [('cero','0'),('uno','1'),('dos','2'),('tres','3'),('cuatro','4'),('cinco','5'),('seis','6'),('siete','7'),('ocho','8'),('nueve','9')]:s=re.sub(r'\b'+a+r'\b',b,s)
 return re.findall(r'[a-z0-9]+',s)
cues=json.loads((ROOT/'cues.json').read_text())
out=ROOT/f'ASR_{variant}.json'
rows=json.loads(out.read_text()) if out.exists() else []
old={x['cue']:x for x in rows}
for c in cues:
 i=c['cue'];p=ROOT/'voice-cues'/f'voz_{i:02}.wav';meta=p.with_suffix('.json')
 if not p.exists() or not meta.exists():continue
 if json.loads(meta.read_text())['texto']!=c['text']:continue
 if variant=='medium' and (ROOT/'ASR_small.json').exists():
  sm=next((x for x in json.loads((ROOT/'ASR_small.json').read_text()) if x['cue']==i),None)
  if sm and sm['similarity']==1.0 and sm['sha256']==hashlib.sha256(p.read_bytes()).hexdigest():continue
 sha=hashlib.sha256(p.read_bytes()).hexdigest()
 if old.get(i,{}).get('sha256')==sha:continue
 with wave.open(str(p),'rb') as f:
  sr=f.getframerate();assert sr==24000 and f.getnchannels()==1 and f.getsampwidth()==2
  x=np.frombuffer(f.readframes(f.getnframes()),dtype='<i2').astype(np.float32)/32768
 x=resample_poly(x,2,3).astype(np.float32)
 segs,info=model.transcribe(x,language='es',beam_size=5,condition_on_previous_text=False,vad_filter=False)
 obs=' '.join(s.text.strip() for s in segs)
 a,b=norm(c['text']),norm(obs); ratio=SequenceMatcher(None,a,b).ratio()
 row={'cue':i,'scene':c['scene'],'text':c['text'],'synthesis':c['synth'],'observed':obs,'similarity':ratio,'duration_s':len(x)/16000,'sha256':sha}
 old[i]=row;out.write_text(json.dumps(list(old.values()),ensure_ascii=False,indent=2));print(row,flush=True)
