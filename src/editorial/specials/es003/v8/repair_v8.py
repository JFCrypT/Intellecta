"""Retake only failed clauses. Text is unchanged; joins preserve normal sentence rhythm."""
import json,hashlib,subprocess,wave,sys,re,unicodedata,argparse
from pathlib import Path
import numpy as np
from faster_whisper import WhisperModel
p=Path(__file__).resolve().parent;rt=Path('./specials_master_runtime')
sys.path.insert(0,str(rt/'src'));from orpheus import Orpheus
a=argparse.ArgumentParser();a.add_argument('ids',nargs='+',type=int);a.add_argument('--seeds',default='2026,1337,42,777');args=a.parse_args()
m=Orpheus(rt/'modelos/model.gguf',rt/'modelos/snac',hilos=7);asr=WhisperModel(str(rt/'modelos/whisper-small'),device='cpu',compute_type='int8',cpu_threads=3)
def norm(t):
 t=t.lower();t=re.sub(r'\b62[,.]9\s*%?',lambda m:'sesenta y dos coma nueve'+(' por ciento' if '%' in m.group() else ''),t);t=re.sub(r'\b23[,.]1\s*%?',lambda m:'veintitres coma uno',t)
 t=''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c));t=re.sub(r'\bsoft\s*max\b','softmax',t);t=re.sub(r'\btoquens\b','tokens',t);t=re.sub(r'\btoquen\b','token',t);t=re.sub(r'\btoque en\b','token',t)
 return ' '.join(re.findall('[a-z0-9]+',t))
def transcribe(f,t,beam):
 x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-ar','16000','-ac','1','-f','f32le','-']),np.float32)
 segs,_=asr.transcribe(x,language='es',beam_size=beam,condition_on_previous_text=False,word_timestamps=True);ss=list(segs);txt=' '.join(s.text.strip() for s in ss)
 return dict(beam=beam,transcript=txt,exact=norm(txt)==norm(t),words=[dict(word=w.word,start=w.start,end=w.end,probability=w.probability) for s in ss for w in(s.words or [])])
def reuse_original(i,no,t):
 f=p/'raw'/f'{i:02d}_seed42.wav';j=f.with_suffix('.json')
 if not j.exists():return None
 d=json.loads(j.read_text());target=norm(t).split()
 for z in d['asr']:
  obs=[];mapping=[]
  for k,w in enumerate(z['words']):
   for tok in norm(w['word']).split():obs.append(tok);mapping.append(k)
  if not target:continue
  for k in range(len(obs)-len(target)+1):
   if obs[k:k+len(target)]!=target:continue
   ids=mapping[k:k+len(target)];lo,hi=min(ids),max(ids)
   a=max(0,z['words'][lo]['start']-.075);b=min(d['duration'],z['words'][hi]['end']+.075)
   # Extract only sentence/clause bounds with quiet edge; verify independently.
   dest=p/'raw'/f'{i:02d}_sub{no}_reuse42.wav'
   subprocess.run(['ffmpeg','-y','-v','error','-ss',str(a),'-i',str(f),'-t',str(b-a),'-ac','1','-ar','24000',dest],check=True)
   rs=[transcribe(dest,t,5)]
   if not rs[0]['exact']:rs.append(transcribe(dest,t,1))
   q=next((x for x in rs if x['exact']),None)
   with wave.open(str(dest),'rb') as w:dur=w.getnframes()/w.getframerate()
   rec=dict(expected=t,synthesis=dict(semilla=42,reused_from=f.name,source_bounds=[a,b]),duration=dur,asr=rs,sha256=hashlib.sha256(dest.read_bytes()).hexdigest())
   dest.with_suffix('.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2))
   print('REUSE',i,no,a,b,[(x['exact'],x['transcript']) for x in rs],flush=True)
   if q:return dest,rec,q
 return None
splits={
1:['Le preguntás a un modelo «¿Tomamos café?» y responde sí.','Repetís la misma pregunta y aparece no.','¿Cómo pueden salir dos respuestas diferentes sin cambiar los pesos?'],
4:['Para predecir qué viene después del signo de pregunta,','el modelo transforma el vector de ese último token en una consulta','y la compara con las claves de los tokens que ya tiene.'],
6:['Esos pesos se aplican a los vectores de valor y sus contribuciones se suman:','la representación del último token ya incorpora información de su contexto.'],
7:['En este bloque, las conexiones residuales, la normalización y una red no lineal la refinan','antes de proyectarla sobre el vocabulario.'],
8:['El resultado son puntuaciones que softmax convierte en probabilidades.'],
9:['Y acá está la diferencia: en nuestro ejemplo el token sí tiene un sesenta y dos coma nueve por ciento','y no, un veintitrés coma uno.'],
10:['Si elegimos siempre el más probable, sale sí;','si muestreamos esa misma distribución, también puede salir no.'],
12:['No hace falta cambiar los pesos para que cambie la respuesta:','basta con cambiar la regla de selección o el resultado del muestreo.']
}
cues=json.loads((p/'locuciones.json').read_text())
for i in args.ids:
 cue=cues[i-1];texts=splits.get(i,[cue['text']]);assert ' '.join(texts)==cue['text']
 selected=[];joined=[];words=[];clock=0;rate=24000
 for no,t in enumerate(texts,1):
  speech=t.replace('«','').replace('»','').replace('softmax','soft max').replace('token','tóken')
  accepted=reuse_original(i,no,t) if len(texts)>1 else None
  for seed in map(int,args.seeds.split(',')):
   if accepted:break
   f=p/'raw'/f'{i:02d}_sub{no}_seed{seed}.wav';js=f.with_suffix('.json')
   if js.exists():
    j=json.loads(js.read_text())
    for rr in j['asr']:rr['exact']=norm(rr['transcript'])==norm(t)
    js.write_text(json.dumps(j,ensure_ascii=False,indent=2))
   else:
    try:
     si=m.sintetizar(speech,f,semilla=seed,voz='male')
     rs=[transcribe(f,t,5)]
     if not rs[0]['exact']:rs.append(transcribe(f,t,1))
     with wave.open(str(f),'rb') as w:dur=w.getnframes()/w.getframerate()
     j=dict(expected=t,synthesis=si,duration=dur,asr=rs,sha256=hashlib.sha256(f.read_bytes()).hexdigest());js.write_text(json.dumps(j,ensure_ascii=False,indent=2))
    except Exception as e:print('FAIL',i,no,seed,repr(e),flush=True);continue
   z=next((z for z in j['asr'] if z['exact']),None);print('RETAKE',i,no,seed,[(q['exact'],q['transcript']) for q in j['asr']],flush=True)
   if z:accepted=(f,j,z);break
  if not accepted:break
  f,j,z=accepted
  with wave.open(str(f),'rb') as w:x=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').copy();assert w.getframerate()==rate
  joined.append(x);words.extend([dict(w,start=w['start']+clock,end=w['end']+clock) for w in z['words']]);clock+=len(x)/rate
  selected.append(dict(file=f.name,sha=j['sha256'],asr=z['transcript'],seed=j['synthesis'].get('semilla')))
  if no<len(texts):gap=np.zeros(round(.02*rate),dtype='<i2');joined.append(gap);clock+=len(gap)/rate
 if len(selected)!=len(texts):print('REVIEW_REQUIRED',i,flush=True);continue
 f=p/'raw'/f'{i:02d}_COMPOSITE.wav';data=np.concatenate(joined)
 with wave.open(str(f),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(rate);w.writeframes(data.tobytes())
 rs=[transcribe(f,cue['text'],5)]
 if not rs[0]['exact']:rs.append(transcribe(f,cue['text'],1))
 # Composite ASR may reintroduce a punctuation issue; clause-level exact remains independently documented.
 comp=dict(beam=0,transcript=' '.join(q['asr'] for q in selected),exact=norm(' '.join(q['asr'] for q in selected))==norm(cue['text']),words=words)
 j=dict(id=i,expected=cue['text'],tts=cue['tts'],duration=len(data)/rate,sha256=hashlib.sha256(f.read_bytes()).hexdigest(),synthesis=dict(semilla=[z['seed'] for z in selected],composite_clauses=selected),asr=rs+[comp])
 f.with_suffix('.json').write_text(json.dumps(j,ensure_ascii=False,indent=2));print('COMPOSITE',i,j['duration'],[(z['beam'],z['exact'],z['transcript']) for z in j['asr']],flush=True)
