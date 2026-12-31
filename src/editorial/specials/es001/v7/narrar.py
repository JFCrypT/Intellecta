import os,sys,json,pathlib,hashlib,subprocess,zipfile,re,unicodedata,difflib
import numpy as np
from faster_whisper import WhisperModel
from orpheus import Orpheus
P=pathlib.Path(__file__).resolve().parent;R=P.parent.parent/'specials_master_runtime';O=P/'voice';O.mkdir(exist_ok=True);M=R/'modelos'
rows=json.loads((P/'guion.json').read_text());wanted=list(map(int,sys.argv[1].split(','))) if len(sys.argv)>1 else list(range(1,10));seeds=list(map(int,os.environ.get('SEEDS','42').split(',')))
def norm(s):
 s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
 for a,b in [('270','doscientos setenta'),('54','cincuenta y cuatro'),('36','treinta y seis'),('18','dieciocho'),('3','tres'),('1','un')]:s=re.sub(r'\b'+a+r'\b',b,s)
 s=re.sub(r'\b(?:te ce pe|tcp|tecepe|t c p)\b','tcp',s)
 s=re.sub(r'\b(?:mega baits|megabaites|mega bytes|megabyte|megabytes)\b','megabytes',s)
 return ' '.join(re.findall('[a-z0-9]+',s))
ap=json.loads((P/'voice_approval.json').read_text()) if (P/'voice_approval.json').exists() else {}
engine=Orpheus(M/'model.gguf',M/'snac',hilos=8);asr=WhisperModel(str(M/'whisper-small'),device='cpu',compute_type='int8',cpu_threads=3,num_workers=1,local_files_only=True)
for r in rows:
 i=r['id'];k=str(i)
 if i not in wanted or (k in ap and not os.environ.get('FORCE')):continue
 for seed in seeds:
  dst=O/f'p{i:02d}_{seed}.wav'
  try:
   q=engine.sintetizar(r['spoken'],dst,max_tokens=1600,semilla=seed,voz='male')
  except Exception as e:print('TTS_FAIL',i,seed,str(e),flush=True);continue
  a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(dst),'-ar','16000','-ac','1','-f','f32le','-']),'<f4').copy()
  ss,_=asr.transcribe(a,language='es',beam_size=5,word_timestamps=True,condition_on_previous_text=False,vad_filter=False)
  seg=list(ss);tx=' '.join(x.text.strip() for x in seg);ws=[{'word':w.word,'start':w.start,'end':w.end,'probability':w.probability}for x in seg for w in x.words]
  ex,ac=norm(r['display']),norm(tx)
  q|={'id':i,'sha256':hashlib.file_digest(dst.open('rb'),'sha256').hexdigest(),'expected':r['display'],'spoken':r['spoken'],'transcription':tx,'normalized_expected':ex,'normalized_asr':ac,'ratio':difflib.SequenceMatcher(None,ex,ac).ratio(),'words':ws,'pass':ex==ac,'take':dst.name}
  dst.with_suffix('.json').write_text(json.dumps(q,ensure_ascii=False,indent=2))
  print('ASR_RESULT',json.dumps({a:q[a] for a in ['id','semilla','duracion_s','ratio','transcription','pass']},ensure_ascii=False),flush=True)
  if q['pass']:ap[k]=q;(P/'voice_approval.json').write_text(json.dumps(ap,ensure_ascii=False,indent=2));break
 with zipfile.ZipFile(P/f'ES001_v7_voice_cp{i:02d}.zip','w',zipfile.ZIP_DEFLATED)as z:
  for f in ['GUION_APROBADO.txt','guion.json','narrar.py','crear_guion.py','voice_approval.json']:
   if (P/f).exists():z.write(P/f,f)
  for f in O.glob('*'):
   if f.is_file():z.write(f,'voice/'+f.name)
print('EXACT',list(ap),flush=True)
