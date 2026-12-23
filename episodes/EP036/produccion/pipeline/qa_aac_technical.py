from pathlib import Path
import numpy as np,json,subprocess
from faster_whisper import WhisperModel
root=Path(__file__).parent;out=root/'final_candidate'
data=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(out/'EP036_AJUSTE_PICO.mp4'),'-vn','-ac','1','-ar','16000','-f','f32le','-']),dtype='<f4').copy()
plan=json.loads((out/'plan.json').read_text())
m=WhisperModel(str(root/'build/voz/modelos/whisper-medium'),device='cpu',compute_type='int8',cpu_threads=2,num_workers=1)
rows=[]
for p in plan['segments']:
 if p['cue']!=16:continue
 a=round(p['first_frame']/30*16000);b=round(p['last_frame_exclusive']/30*16000)
 for context in ['Matemática, circuitos y teoría de control. Convolución, transformada de Laplace, transformada Z, circuito RC, respuesta al impulso, capacitor.','Matemática: derivadas, Laplace, Fourier, convolución, filtros, resistencias, capacitores.']:
  seg,_=m.transcribe(data[a:b],language='es',beam_size=5,condition_on_previous_text=False,initial_prompt=context)
  row={'cue':16,'context':context,'expected':p['text'],'observed':' '.join(s.text.strip() for s in seg)}
  rows.append(row);print(row,flush=True)
(out/'QA_AJUSTE_AAC_TECHNICAL.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
