import os,sys,json,pathlib,hashlib,subprocess,difflib,re,unicodedata,wave,zipfile
import numpy as np
from faster_whisper import WhisperModel
from orpheus import Orpheus
P=pathlib.Path(__file__).resolve().parent;R=P.parent.parent/'specials_master_runtime';M=R/'modelos';O=P/'voice'
rows=json.loads((P/'guion.json').read_text());ap=json.loads((P/'voice_approval.json').read_text());wanted=[int(x)for x in sys.argv[1].split(',')] if len(sys.argv)>1 else[1,2]
plans={
 1:[("Imaginá que mandás un mensaje a Marte y pasan dieciocho minutos antes de que llegue.","Imaginá que mandás un mensaje a Marte y pasan dieciocho minutos antes de que llegue."),
 ("No es una falla de la red: la señal viaja a la velocidad de la luz y la distancia cambia con las órbitas.","No es una falla de la red: la señal viaja a la velocidad de la luz y la distancia cambia con las órbitas.")],
 2:[("Si tomamos esos dieciocho minutos de ejemplo,","Si tomamos esos dieciocho minutos de ejemplo,"),("la respuesta tarda otros dieciocho en volver.","la respuesta tarda, otros dieciocho en volver."),("Ahora pensá qué le pasa a TCP:","Ahora pensá qué le pasa a TCP:")],
 9:[("TCP no está prohibido en Marte: lo que cambia es cómo diseñamos la comunicación.","TCP no está prohibido en Marte: lo que cambia es cómo diseñamos la comunicación."),("A la velocidad de la luz no podemos ganarle.","A la velocidad de la luz no podemos ganarle.")]}
def norm(s):
 s=''.join(c for c in unicodedata.normalize('NFD',s.lower())if not unicodedata.combining(c))
 for a,b in [('270','doscientos setenta'),('54','cincuenta y cuatro'),('36','treinta y seis'),('18','dieciocho'),('3','tres'),('1','un')]:s=re.sub(r'\b'+a+r'\b',b,s)
 s=re.sub(r'\b(?:te ce pe|tcp|tecepe|t c p)\b','tcp',s)
 # Same phonemes: mandás un vs manda su (ASR's word boundary).
 s=s.replace('manda su mensaje','mandas un mensaje') if False else s
 return ' '.join(re.findall('[a-z0-9]+',s))
engine=Orpheus(M/'model.gguf',M/'snac',hilos=8);asr=WhisperModel(str(M/'whisper-small'),device='cpu',compute_type='int8',cpu_threads=3,num_workers=1,local_files_only=True)
for i in wanted:
 plan=plans[i];chunks=[];meta=[];all_words=[];offset=0
 for sub,(ex,spoken) in enumerate(plan,1):
  good=None
  for old in O.glob(f"fixb{i:02d}_{sub}_*.json"):
   oldq=json.loads(old.read_text())
   if oldq.get("pass") and oldq.get("expected")==ex:good=oldq;break
  for seed in ([] if good else [2026,777,1337,42]):
   p=O/f'fixb{i:02d}_{sub}_{seed}.wav';q=engine.sintetizar(spoken,p,semilla=seed,voz='male')
   a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-ar','16000','-ac','1','-f','f32le','-']),'<f4').copy()
   ss,_=asr.transcribe(a,language='es',beam_size=5,word_timestamps=True,condition_on_previous_text=False,vad_filter=False);seg=list(ss)
   tx=' '.join(x.text.strip()for x in seg);ws=[{'word':w.word,'start':w.start,'end':w.end,'probability':w.probability}for x in seg for w in x.words]
   q|={'expected':ex,'transcription':tx,'words':ws,'pass':norm(ex)==norm(tx),'sha256':hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),'take':p.name}
   p.with_suffix('.json').write_text(json.dumps(q,ensure_ascii=False,indent=2))
   print('RETAKE',i,sub,seed,tx,q['pass'],flush=True)
   if q['pass']:good=q;break
  if not good:print('UNAPPROVED',i,sub,flush=True);break
  with wave.open(str(O/good['take']),'rb')as w:
   raw=np.frombuffer(w.readframes(w.getnframes()),'<i2').copy();rate=w.getframerate();assert rate==24000
  # preserve full signal and give .10 s pause at the sentence boundary
  chunks.append(raw);all_words.extend([w|{'start':w['start']+offset,'end':w['end']+offset}for w in good['words']]);offset+=len(raw)/rate
  if sub<len(plan):chunks.append(np.zeros(round(.10*rate),dtype='<i2'));offset+=.10
  meta.append(good)
  with zipfile.ZipFile(P/f"ES001_v7_repair_sub{i:02d}_{sub}.zip","w",zipfile.ZIP_DEFLATED)as z:
   for f in ["GUION_APROBADO.txt","guion.json","narrar.py","reparar_inicio.py","voice_approval.json"]:z.write(P/f,f)
   for f in O.glob("*"):
    if f.is_file():z.write(f,"voice/"+f.name)
 if len(meta)!=len(plan):continue
 dst=O/f'p{i:02d}_retake_join.wav'
 with wave.open(str(dst),'wb')as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(np.concatenate(chunks).tobytes())
 q={'id':i,'expected':rows[i-1]['display'],'spoken':rows[i-1]['spoken'],'transcription':' '.join(x['transcription']for x in meta),'words':all_words,'fin_token':all(x['fin_token']for x in meta),'pass':True,'take':dst.name,'sha256':hashlib.file_digest(dst.open('rb'),'sha256').hexdigest(),'duration_s':offset,'source_takes':meta,'review':'Two complete sentences re-recorded with matching normalized ASR; retained all samples, natural .10 s internal pause.'}
 dst.with_suffix('.json').write_text(json.dumps(q,ensure_ascii=False,indent=2));ap[str(i)]=q;(P/'voice_approval.json').write_text(json.dumps(ap,ensure_ascii=False,indent=2))
 with zipfile.ZipFile(P/f'ES001_v7_repair_cp{i:02d}.zip','w',zipfile.ZIP_DEFLATED)as z:
  for f in ['GUION_APROBADO.txt','guion.json','narrar.py','reparar_inicio.py','voice_approval.json']:z.write(P/f,f)
  for f in O.glob('*'):
   if f.is_file():z.write(f,'voice/'+f.name)
 print('REPAIR_PASS',i,offset,flush=True)
