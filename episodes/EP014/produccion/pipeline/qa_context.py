from pathlib import Path
import json,wave,numpy as np
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
root=Path('.');m=WhisperModel(str(root/'build/voz/modelos/whisper-medium'),device='cpu',compute_type='int8',cpu_threads=1,num_workers=1)
contexts=['Matemática aplicada: Navier–Stokes, Lean, Euler, viscosidad, Clay Mathematics Institute, formalización.','Lenguaje Lean, OpenAI, ecuaciones de Navier-Stokes, problemas del milenio.']
rows=[]
for i in (3,25,34,37,42):
 p=root/'voice-cues'/f'voz_{i:02}.wav'
 if not p.exists():continue
 with wave.open(str(p),'rb') as f:x=np.frombuffer(f.readframes(f.getnframes()),dtype='<i2').astype(np.float32)/32768
 x=resample_poly(x,2,3).astype(np.float32)
 for ctx in contexts:
  ss,_=m.transcribe(x,language='es',beam_size=5,condition_on_previous_text=False,initial_prompt=ctx)
  row={'cue':i,'context':ctx,'observed':' '.join(s.text.strip() for s in ss)};rows.append(row);print(row,flush=True)
(root/'QA_CONTEXT.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
