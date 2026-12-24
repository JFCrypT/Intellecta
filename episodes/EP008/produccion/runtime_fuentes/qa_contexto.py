import json,subprocess,numpy as np
from pathlib import Path
from faster_whisper import WhisperModel
root=Path(__file__).parent;out=root/'final_candidate'
p=json.loads((out/'plan.json').read_text())['segments']
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(out/'EP008_CANDIDATO_FINAL.mp4'),'-vn','-ac','1','-ar','16000','-f','f32le','-']),dtype='<f4').copy()
rows=[]
for kind in ('small','medium'):
 m=WhisperModel(str(root/'modelos'/('whisper-'+kind)),device='cpu',compute_type='int8',cpu_threads=2,num_workers=1)
 for i,j in [(1,3),(4,6),(7,10)]:
  a=round(p[i-1]['first_frame']/30*16000);b=round(p[j-1]['last_frame_exclusive']/30*16000)
  for mode,prompt in [('sin contexto editorial',None),('vocabulario técnico general','Diffie-Hellman. Alicia y Bruno. Aritmética modular, exponentes y clave compartida.')]:
   seg,_=m.transcribe(x[a:b],language='es',beam_size=5,condition_on_previous_text=False,initial_prompt=prompt)
   r={'kind':kind,'cues':[i,j],'mode':mode,'expected':' '.join(k['text'] for k in p[i-1:j]),'observed':' '.join(s.text.strip() for s in seg)}
   rows.append(r);print(r,flush=True)
 (out/'QA_AAC_CONTEXTO.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
