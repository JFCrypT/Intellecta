import argparse,json,re,sys,unicodedata,wave,hashlib,subprocess
import numpy as np
from pathlib import Path
from difflib import SequenceMatcher
from faster_whisper import WhisperModel
p=argparse.ArgumentParser()
p.add_argument('--first',type=int,default=1);p.add_argument('--last',type=int,default=12)
p.add_argument('--seeds',default='42,2026,1337,777');p.add_argument('--threads',type=int,default=7)
p.add_argument('--runtime',default='./specials_master_runtime')
a=p.parse_args();out=Path(__file__).parent;rt=Path(a.runtime)
sys.path.insert(0,str(rt/'src'));from orpheus import Orpheus
motor=Orpheus(rt/'modelos/model.gguf',rt/'modelos/snac',hilos=a.threads)
asr=WhisperModel(str(rt/'modelos/whisper-small'),device='cpu',compute_type='int8',cpu_threads=3)
def norm(t):
 t=t.lower(); t=re.sub(r'\b62[,.]9\s*%?',lambda m:'sesenta y dos coma nueve'+(' por ciento' if '%' in m.group() else ''),t)
 t=re.sub(r'\b23[,.]1\s*%?',lambda m:'veintitres coma uno'+(' por ciento' if '%' in m.group() else ''),t)
 t=''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c))
 t=re.sub(r'\bsoft\s*max\b','softmax',t)
 t=re.sub(r'\btoquens\b','tokens',t);t=re.sub(r'\btoquen\b','token',t)
 return ' '.join(re.findall(r'[a-z0-9]+',t))
def transcribe(f,beam):
 x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-ar','16000','-ac','1','-f','f32le','-']),dtype=np.float32)
 segs,_=asr.transcribe(x,language='es',beam_size=beam,word_timestamps=True,condition_on_previous_text=False)
 segs=list(segs); txt=' '.join(s.text.strip() for s in segs)
 words=[dict(word=w.word,start=w.start,end=w.end,probability=w.probability) for s in segs for w in (s.words or [])]
 return dict(beam=beam,transcript=txt,exact=norm(txt)==norm(t),ratio=SequenceMatcher(None,norm(txt),norm(t)).ratio(),words=words)
for c in json.loads((out/'locuciones.json').read_text()):
 i=c['id'];t=c['text'];speech=c['tts']
 if not a.first<=i<=a.last:continue
 for seed in map(int,a.seeds.split(',')):
  f=out/'raw'/f'{i:02d}_seed{seed}.wav';j=f.with_suffix('.json')
  if j.exists():
   info=json.loads(j.read_text())
   if any(x['exact'] for x in info['asr']):break
   continue
  try:
   if f.exists():
    si=None
    for log in out.glob('voice_v8*.log'):
     for ln in log.read_text(errors='ignore').splitlines():
      if not ln.startswith('{'):continue
      try: r=json.loads(ln)
      except ValueError:continue
      if r.get('texto')==speech and r.get('semilla')==seed and r.get('fin_token'):si=r
    if si is None:raise RuntimeError('Existing raw voice lacks complete synthesis receipt; quarantine or retry')
   else:si=motor.sintetizar(speech,f,semilla=seed,voz='male')
   with wave.open(str(f),'rb') as w:dur=w.getnframes()/w.getframerate()
   results=[transcribe(f,5)]
   if not results[0]['exact']:results.append(transcribe(f,1))
   info=dict(id=i,expected=t,tts=speech,duration=dur,sha256=hashlib.sha256(f.read_bytes()).hexdigest(),synthesis=si,asr=results)
   j.write_text(json.dumps(info,ensure_ascii=False,indent=2,default=str))
   print('CUE',i,'SEED',seed,'DUR',dur,'ASR',[(x['beam'],x['exact'],x['ratio'],x['transcript']) for x in results],flush=True)
   if any(x['exact'] for x in results):break
  except Exception as e: print('FAIL',i,seed,repr(e),flush=True)
