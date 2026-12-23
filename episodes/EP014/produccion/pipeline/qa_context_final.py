from pathlib import Path
import json,numpy as np,subprocess
from faster_whisper import WhisperModel
root=Path('.');out=root/'final_candidate'
m=WhisperModel(str(root/'build/voz/modelos/whisper-medium'),device='cpu',compute_type='int8',cpu_threads=2,num_workers=1)
data=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(out/'EP014_NABLA_CORREGIDA.mp4'),'-vn','-ac','1','-ar','16000','-f','f32le','-']),dtype='<f4').copy()
plan=json.loads((out/'plan.json').read_text())
contexts=['Matemática aplicada: Navier–Stokes, Lean, Euler, viscosidad, Clay Mathematics Institute, formalización.','Lenguaje Lean, OpenAI, ecuaciones de Navier-Stokes, problemas del milenio.']
rows=[]
for p in plan['segments']:
 if p['cue'] not in (3,25,34,37):continue
 a=round(p['first_frame']/30*16000);b=round(p['last_frame_exclusive']/30*16000)
 for ctx in contexts:
  ss,_=m.transcribe(data[a:b],language='es',beam_size=5,condition_on_previous_text=False,initial_prompt=ctx)
  row=dict(cue=p['cue'],expected=p['text'],context=ctx,observed=' '.join(s.text.strip() for s in ss));rows.append(row);print(row,flush=True)
(out/'QA_CONTEXT_FINAL.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
