import json, sys, wave, numpy as np, hashlib
from pathlib import Path
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
ROOT=Path(__file__).resolve().parent
p=Path(sys.argv[1]);meta=json.loads(p.with_suffix('.json').read_text())
with wave.open(str(p),'rb') as f:x=np.frombuffer(f.readframes(f.getnframes()),dtype='<i2').astype(np.float32)/32768
x=resample_poly(x,2,3).astype(np.float32)
r={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'expected':meta['texto'],'synthesis':meta['synthesis_text'],'results':{}}
for v in ('small','medium'):
 m=WhisperModel(str(ROOT/'build/voz/modelos'/f'whisper-{v}'),device='cpu',compute_type='int8',cpu_threads=1,num_workers=1)
 for c in (None,'Matemáticas: hipótesis de Riemann, números primos, Euler, función zeta, Levent Alpöge, Claude, Lean, Mathlib, Clay Mathematics Institute.'):
  ss,_=m.transcribe(x,language='es',beam_size=5,condition_on_previous_text=False,initial_prompt=c)
  r['results'][v+('_ctx' if c else '')]=' '.join(s.text.strip() for s in ss)
  print(v,c,r['results'][v+('_ctx' if c else '')],flush=True)
 del m
p.with_suffix('.asr.json').write_text(json.dumps(r,ensure_ascii=False,indent=2))
