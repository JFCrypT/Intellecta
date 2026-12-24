"""Verifica el AAC del corte de revisión palabra por palabra por segmentos."""
from pathlib import Path
import numpy as np,json,subprocess,sys,re,unicodedata
from faster_whisper import WhisperModel
root=Path(__file__).parent;out=root/'final_candidate'
data=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(out/'EP037_CANDIDATO_FINAL.mp4'),'-vn','-ac','1','-ar','16000','-f','f32le','-']),dtype='<f4').copy()
plan=json.loads((out/'plan.json').read_text());rate=16000
kind=sys.argv[1] if len(sys.argv)>1 else 'small'
m=WhisperModel(str(root/'build/voz/modelos'/('whisper-'+kind)),device='cpu',compute_type='int8',cpu_threads=2,num_workers=1)
def norm(s):
 s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c));
 for a,b in [('mil veinticuatro','1024'),('quinientas mil','500000'),('cinco mil ciento veinte','5120'),('big o','bigo'),('merge sort','mergesort'),('merch sort','mergesort'),('esteta','es theta'),('teta','theta'),('ene','n')]:
  s=re.sub(r'\b'+a+r'\b',b,s)
 s=re.sub(r'(?<=\d)[.,](?=\d{3}\b)','',s)
 for a,b in [('uno','1'),('dos','2'),('tres','3'),('cuatro','4'),('cinco','5'),('seis','6'),('siete','7'),('ocho','8'),('nueve','9')]:s=re.sub(r'\b'+a+r'\b',b,s)
 return re.findall(r'\w+',s)
rows=[]
for p in plan['segments']:
 if kind=="medium" and (out/"QA_AJUSTE_AAC_small.json").exists() and next((r["exact"] for r in json.loads((out/"QA_AJUSTE_AAC_small.json").read_text()) if r["cue"]==p["cue"]),False):continue
 a=round(p['first_frame']/30*rate);b=round(p['last_frame_exclusive']/30*rate);x=data[a:b]
 seg,_=m.transcribe(x,language='es',beam_size=5,word_timestamps=True,condition_on_previous_text=False)
 ss=list(seg);obs=' '.join(s.text.strip() for s in ss);r={'cue':p['cue'],'exp':p['text'],'obs':obs,'exact':norm(obs)==norm(p['text']),'dur_s':len(x)/rate}
 rows.append(r);print(json.dumps(r,ensure_ascii=False),flush=True);(out/f'QA_AJUSTE_AAC_{kind}.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
