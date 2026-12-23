from pathlib import Path
import json,subprocess,numpy as np
from faster_whisper import WhisperModel
r=Path(__file__).parent;o=r/'final_candidate'
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(o/'EP013_CANDIDATO_FINAL.mp4'),'-vn','-ac','1','-ar','16000','-f','f32le','-']),dtype='<f4').copy()
p=json.loads((o/'plan.json').read_text())
s={i['cue']:i for i in p['segments']}
rows=[]
for v in ('small','medium'):
 m=WhisperModel(str(r/'build/voz/modelos'/f'whisper-{v}'),device='cpu',compute_type='int8',cpu_threads=2,num_workers=1)
 for i in (15,26,27,28,35):
  a=s[i]; y=x[round(a['first_frame']/30*16000):round(a['last_frame_exclusive']/30*16000)]
  prompt='Matemáticas: hipótesis de Riemann, números primos, Euler, función zeta, ceros no triviales, recta crítica, Levent Alpöge, Claude, Lean, Mathlib, Clay Mathematics Institute.'
  seg,_=m.transcribe(y,language='es',beam_size=5,condition_on_previous_text=False,initial_prompt=prompt)
  row={'cue':i,'model':v,'exp':a['text'],'obs':' '.join(k.text.strip() for k in seg)}
  rows.append(row);print(row,flush=True)
  (o/'QA_AAC_CONTEXT.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
 del m
