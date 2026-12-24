import json,subprocess,numpy as np,hashlib
from pathlib import Path
from faster_whisper import WhisperModel
root=Path(__file__).parent;out=root/'final_candidate'
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(out/'EP037_CANDIDATO_FINAL.mp4'),'-vn','-ac','1','-ar','16000','-f','f32le','-']),dtype='<f4').copy()
plan=json.loads((out/'plan.json').read_text())['segments'];rows=[]
for v in ('small','medium'):
 m=WhisperModel(str(root/'build/voz/modelos'/('whisper-'+v)),device='cpu',compute_type='int8',cpu_threads=3,num_workers=1)
 for i in (4,10,19,21):
  p=plan[i-1];a=round(p['first_frame']/30*16000);b=round(p['last_frame_exclusive']/30*16000)
  for name,params in [('direct_nonwordtime',{}),('ctx',{'initial_prompt':'Informática: algoritmos, complejidad computacional, notación Big O, omega, theta, búsquedas y estructuras de datos.'})]:
   ss,_=m.transcribe(x[a:b],language='es',beam_size=5,condition_on_previous_text=False,vad_filter=False,**params);obs=' '.join(s.text.strip() for s in ss)
   r={'cue':i,'model':v,'mode':name,'expected':p['text'],'observed':obs}
   rows.append(r);print(r,flush=True)
   (out/'QA_AAC_DIRIGIDO.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
 del m
