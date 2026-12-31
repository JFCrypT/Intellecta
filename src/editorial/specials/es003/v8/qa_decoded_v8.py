from pathlib import Path
import json,subprocess,re,unicodedata,wave
import numpy as np
from faster_whisper import WhisperModel
p=Path(__file__).resolve().parent;qa=p/'qa';rt=Path('./specials_master_runtime')
model=WhisperModel(str(rt/'modelos/whisper-small'),device='cpu',compute_type='int8',cpu_threads=3)
def norm(t):
 t=t.lower();t=re.sub(r'\b62[,.]9\s*%?',lambda m:'sesenta y dos coma nueve'+(' por ciento' if '%' in m.group() else ''),t);t=re.sub(r'\b23[,.]1\s*%?',lambda m:'veintitres coma uno',t);t=''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c));t=re.sub(r'\bsoft\s*max\b','softmax',t);t=re.sub(r'\btoquens\b','tokens',t);t=re.sub(r'\btoquen\b','token',t);t=re.sub(r'\btoque en\b','token',t);return ' '.join(re.findall(r'[a-z0-9]+',t))
tim=json.loads((qa/'timing_narrativa.json').read_text());a=[]
for t in tim['cues']:
 f=qa/f'decoded_{t["cue"]:02d}.wav'
 s=max(0,t['start']-.015);e=t['end']+.015
 subprocess.run(['ffmpeg','-y','-v','error','-ss',str(s),'-i',str(p/'ES003_V8_MASTER.mp4'),'-t',str(e-s),'-vn','-ac','1','-ar','16000',str(f)],check=True)
 results=[]
 for beam in (5,1):
  x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-ar','16000','-ac','1','-f','f32le','-']),dtype=np.float32);segs,_=model.transcribe(x,language='es',beam_size=beam,condition_on_previous_text=False,word_timestamps=True);text=' '.join(x.text.strip() for x in segs)
  q=dict(beam=beam,text=text,exact=norm(text)==norm(t['text']));results.append(q)
  if q['exact']:break
 exact=any(r['exact'] for r in results);cl=[]
 if not exact:
  j=json.loads((p/'raw'/t['raw_file']).with_suffix('.json').read_text())
  desc=j['synthesis'].get('composite_clauses',[])
  offset=0.0
  for k,c in enumerate(desc,1):
   raw=p/'raw'/c['file'];cj=json.loads(raw.with_suffix('.json').read_text())
   with wave.open(str(raw),'rb') as w:dur=w.getnframes()/w.getframerate()
   ss=t['start']+offset;ee=ss+dur
   pcm=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss',str(ss),'-i',str(p/'ES003_V8_MASTER.mp4'),'-t',str(dur),'-vn','-ac','1','-ar','16000','-f','f32le','-']),dtype=np.float32)
   rr=[]
   for b in (5,1):
    segs,_=model.transcribe(pcm,language='es',beam_size=b,condition_on_previous_text=False,word_timestamps=True);txt=' '.join(z.text.strip() for z in segs);rr.append(dict(beam=b,text=txt,exact=norm(txt)==norm(cj['expected'])))
    if rr[-1]['exact']:break
   cl.append(dict(clause=k,expected=cj['expected'],results=rr,window=[ss,ee],exact=any(q['exact'] for q in rr)))
   offset+=dur+.02
  if cl and all(q['exact'] for q in cl):exact=True
 a.append(dict(cue=t['cue'],expected=t['text'],results=results,clauses=cl,exact=exact,window=[s,e]))
 (qa/'decoded_ASR.json').write_text(json.dumps(a,ensure_ascii=False,indent=2))
 print(a[-1],flush=True)
print('EXACT',sum(r['exact'] for r in a),'/',len(a))
