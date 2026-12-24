"""Cotejar audio decodificado por cue; sin inferir escucha humana."""
from pathlib import Path
import re,sys,json,subprocess,unicodedata
from difflib import SequenceMatcher
import numpy as np
from faster_whisper import WhisperModel
root=Path(__file__).resolve().parent;out=root/'final_candidate'
variant=sys.argv[1] if len(sys.argv)>1 else 'small'
plan=json.loads((out/'plan.json').read_text())['segments']
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(out/'EP038_CANDIDATO_FINAL.mp4'),'-vn','-ac','1','-ar','16000','-f','f32le','-']),dtype='<f4').copy()
def norm(s):
 s=unicodedata.normalize('NFKD',s.lower())
 s=''.join(c for c in s if not unicodedata.combining(c))
 for a,b in [('a e s','aes')]:s=s.replace(a,b)
 s=re.sub(r'\ba[ ,]+e[ ,]+(?:ese|s)\b','aes',s)
 for old,new in [('doscientos cincuenta y seis','256'),('ciento noventa y dos','192'),('ciento veintiocho','128'),('dieciseis','16'),('catorce','14'),('doce','12'),('once','11'),('diez','10'),('mix columns','mixcolumns'),('exor','xor'),('efe dos','f2')]:
  s=re.sub(r'\b'+old+r'\b',new,s)
 for i,w in [(0,'cero'),(1,'uno'),(2,'dos'),(3,'tres'),(4,'cuatro'),(5,'cinco'),(6,'seis'),(7,'siete'),(8,'ocho'),(9,'nueve'),(15,'quince'),(19,'diecinueve'),(23,'veintitres')]:
  s=re.sub(r'\b'+w+r'\b',str(i),s)
 return re.findall(r'[a-z0-9]+',s)
def report():
 m=WhisperModel(str(root/'modelos'/('whisper-'+variant)),device='cpu',compute_type='int8',cpu_threads=2,num_workers=1)
 small={}
 if variant=='medium' and (out/'QA_AAC_small.json').exists():small={r['cue']:r for r in json.loads((out/'QA_AAC_small.json').read_text())}
 rows=[]
 for p in plan:
  i=p['cue']
  if i in small and small[i]['similarity']==1: continue
  a=round(p['first_frame']/30*16000);b=round(p['last_frame_exclusive']/30*16000)
  ss,_=m.transcribe(x[a:b],language='es',beam_size=5,condition_on_previous_text=False,vad_filter=False);obs=' '.join(s.text.strip() for s in ss)
  r={'cue':i,'expected':p['text'],'observed':obs,'similarity':SequenceMatcher(None,norm(p['text']),norm(obs)).ratio()}
  rows.append(r);print(r,flush=True)
  (out/f'QA_AAC_{variant}.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
if __name__=='__main__':report()
