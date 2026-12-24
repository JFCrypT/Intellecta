from pathlib import Path
import json,subprocess,re,unicodedata
import numpy as np
from faster_whisper import WhisperModel
root=Path(__file__).resolve().parent;out=root/'final_candidate'
plan=json.loads((out/'plan.json').read_text())['segments']
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(out/'EP038_CANDIDATO_FINAL.mp4'),'-vn','-ac','1','-ar','16000','-f','f32le','-']),dtype='<f4').copy()
model=WhisperModel(str(root/'modelos/whisper-medium'),device='cpu',compute_type='int8',cpu_threads=2)
result=[]
for scene in sorted(set(p['scene'] for p in plan)):
 cues=[p for p in plan if p['scene']==scene]
 a=int(cues[0]['first_frame']/30*16000);b=int(cues[-1]['last_frame_exclusive']/30*16000)
 seg,_=model.transcribe(x[a:b],language='es',beam_size=5,condition_on_previous_text=False,word_timestamps=True)
 ss=list(seg)
 result.append({'scene':scene,'expected':' '.join(p['text'] for p in cues),'decoded':' '.join(s.text.strip() for s in ss),'words':[{'word':w.word,'start':w.start+a/16000,'end':w.end+a/16000} for s in ss for w in s.words or []]})
 print(scene,result[-1]['decoded'],flush=True)
(out/'QA_AAC_CONTEXTO.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
