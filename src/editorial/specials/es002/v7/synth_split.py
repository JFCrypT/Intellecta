"""Retake long failed blocks by natural clause boundaries, preserving the original text.
Each subclip independently exact-ASR verified; composite word timing offset exactly by samples."""
from pathlib import Path
import json,hashlib,sys,subprocess,re,wave,argparse
import numpy as np
from synth import norm,transcribe,runtime,Orpheus,WhisperModel
base=Path(__file__).resolve().parent;voice=base/'voice';trials=voice/'split';trials.mkdir(parents=True,exist_ok=True)
a=argparse.ArgumentParser();a.add_argument('cue',type=int);a.add_argument('--seeds',default='777,2026,1337,42');args=a.parse_args()
c=json.loads((base/'cues.json').read_text())[args.cue-1];text=c['spoken']
# only clause boundaries, no word changes or omissions
parts={
3:['Si buscás a alguien que cumpla el mismo día que vos,','comparás veintidós parejas y, en nuestro modelo, la probabilidad es de apenas cinco coma ochenta y seis por ciento.'],
5:['¿Podemos entonces sumar sus probabilidades? No, porque algunos sucesos se superponen:','si Ana coincide con Bruno y Bruno con Carla, Ana también coincide con Carla.'],
6:['Por eso conviene calcular lo contrario: que nadie coincida.','Con fechas equiprobables e independientes, la primera persona puede ocupar cualquiera de las trescientas sesenta y cinco fechas.'],
7:['Para la segunda quedan trescientas sesenta y cuatro,','para la tercera trescientas sesenta y tres, y así sucesivamente.'],
8:['Multiplicamos esas probabilidades condicionales y restamos el resultado de uno.','Con veintitrés personas obtenemos cincuenta coma setenta y tres por ciento.'],
10:['Y si agregamos personas hasta superar las trescientas sesenta y cinco fechas, la coincidencia deja de ser probable:','con trescientas sesenta y seis personas, es seguro que al menos dos comparten cumpleaños.']
}.get(args.cue,[text])
assert ' '.join(parts)==text,(parts,text)
m=Orpheus(runtime/'modelos/model.gguf',runtime/'modelos/snac',hilos=7);asr=WhisperModel(str(runtime/'modelos/whisper-small'),device='cpu',compute_type='int8',cpu_threads=3)
accepted=[]
for i,s in enumerate(parts):
 ready=trials/f'cue{args.cue:02}_part{i+1}.json'
 if ready.exists():
  old=json.loads(ready.read_text());q=trials/old['file']
  if old['expected']==s and q.is_file()and hashlib.sha256(q.read_bytes()).hexdigest()==old['sha256']:accepted.append(old);continue
 for seed in [int(s)for s in args.seeds.split(',')]:
  q=trials/f'cue{args.cue:02}_part{i+1}_{seed}.wav';m.sintetizar(s,q,max_tokens=1400,semilla=seed,voz='male')
  for beam in [5,1]:
   tx,words=transcribe(asr,q,beam);ok=norm(tx)==norm(s)
   z={'expected':s,'transcription':tx,'words':words,'accepted':ok,'seed':seed,'beam':beam,'file':q.name,'sha256':hashlib.sha256(q.read_bytes()).hexdigest()}
   q.with_suffix(f'.beam{beam}.json').write_text(json.dumps(z,ensure_ascii=False,indent=2));print('SPLIT',args.cue,i+1,seed,beam,ok,tx,flush=True)
   if ok and words:ready.write_text(json.dumps(z,ensure_ascii=False,indent=2));accepted.append(z);break
  else:continue
  break
 else:raise SystemExit(f'REVIEW REQUIRED cue {args.cue}, part {i+1}')
SR=24000;xs=[];words=[];at=0
for i,z in enumerate(accepted):
 q=trials/z['file'];x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(q),'-ac','1','-ar',str(SR),'-f','f32le','-']),dtype='<f4').copy()
 a=0.;b=len(x)/SR;st=0;en=len(x);fade=min(round(.008*SR),len(x)//2);x[:fade]*=np.linspace(0,1,fade);x[-fade:]*=np.linspace(1,0,fade)
 for w in z['words']:words.append({'word':w['word'],'start':at/SR+max(0,w['start']-st/SR),'end':at/SR+max(0,w['end']-st/SR)})
 xs.append(x);at+=len(x)
 if i+1<len(accepted):gap=np.zeros(round(.025*SR),np.float32);xs.append(gap);at+=len(gap)
p=voice/f'cue{args.cue:02}.wav';data=np.concatenate(xs)
with wave.open(str(p),'wb')as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(np.round(np.clip(data,-.999,.999)*32767).astype('<i2').tobytes())
tx=' '.join(z['transcription']for z in accepted);assert norm(tx)==norm(text)
info={'expected':text,'transcription':tx,'words':words,'norm_expected':norm(text),'norm_transcript':norm(tx),'accepted':True,'seed':[z['seed']for z in accepted],'beam':[z['beam']for z in accepted],'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'model':'Orpheus Rioplatense 1795 male','syntactic_subtakes':accepted,'splice_gap_s':.025,'literal_subtakes_verified':True}
p.with_suffix('.json').write_text(json.dumps(info,ensure_ascii=False,indent=2));print('COMPOSITE PASS',args.cue,tx,flush=True)
