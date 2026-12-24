from pathlib import Path
import json,subprocess,numpy as np
from faster_whisper import WhisperModel
p=Path(__file__).parent/'final_candidate'
def dec(f):return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(p/f),'-vn','-ac','1','-ar','16000','-f','f32le','-']),dtype='<f4').copy()
mix=dec('EP012_CANDIDATO_FINAL.mp4');music=dec('musica.wav');y=mix[:min(len(mix),len(music))]-music[:min(len(mix),len(music))]
plan=json.loads((p/'plan.json').read_text())['segments'];rows=[]
for v in ('small','medium'):
 m=WhisperModel(str(p.parent/'build/voz/modelos'/('whisper-'+v)),device='cpu',compute_type='int8',cpu_threads=3,num_workers=1)
 for i in (11,):
  s=plan[i-1];a=round(s['first_frame']/30*16000);b=round(s['last_frame_exclusive']/30*16000)
  ss,_=m.transcribe(y[a:b],language='es',beam_size=5,condition_on_previous_text=False,vad_filter=False);obs=' '.join(q.text.strip() for q in ss);r={'cue':i,'variant':v,'expected':s['text'],'observed':obs};rows.append(r);print(r,flush=True)
 del m
(p/'QA_AAC_RESIDUAL.json').write_text(json.dumps({'method':'Audio AAC decodificado menos stem musical original alineado, no mezcla publicada; corroboración de preservar locución.', 'rows':rows},ensure_ascii=False,indent=2))
