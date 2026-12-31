import json,sys,re,unicodedata,subprocess,os
import numpy as np
from pathlib import Path
from faster_whisper import WhisperModel
root=Path(__file__).parent.parent
rows=json.loads((root/'guion.json').read_text())
variant=os.environ.get('ASR_MODEL','small');m=WhisperModel(str(root/'runtime/models'/('whisper-'+variant)),device='cpu',compute_type='int8',cpu_threads=2,num_workers=1)
def norm(s):return ''.join(c for c in unicodedata.normalize('NFKD',s.lower()) if not unicodedata.combining(c) and (c.isalnum() or c.isspace())).split()
def dist(x,y):
 a=list(range(len(y)+1))
 for i,u in enumerate(x,1):
  b=[i]
  for j,v in enumerate(y,1):b.append(min(a[j]+1,b[-1]+1,a[j-1]+(u!=v)))
  a=b
 return a[-1]
def trans(p):
 x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-ac','1','-ar','16000','-f','f32le','-']),dtype='<f4').copy()
 seg,_=m.transcribe(x,language='es',beam_size=5,temperature=0,condition_on_previous_text=False,word_timestamps=True)
 s=list(seg);return ' '.join(x.text.strip() for x in s),[{'word':w.word,'start':w.start,'end':w.end} for x in s for w in (x.words or [])]
out={}
for i,r in enumerate(rows,1):
 if len(sys.argv)>1 and i not in [int(x)for x in sys.argv[1:]]:continue
 p=root/'final/voice'/f'voz_{i:02d}.wav'
 if not p.exists():continue
 t,words=trans(p);wer=dist(norm(r['spoken']),norm(t))/len(norm(r['spoken']));out[str(i)]={'expected':r['spoken'],'actual':t,'wer':wer,'words':words};print(i,round(wer,3),t,flush=True)
q=root/'final'/('ASR_VOZ.json' if variant=='small' else 'ASR_VOZ_MEDIUM.json');prev=json.loads(q.read_text())if q.exists()else {};prev.update(out);q.write_text(json.dumps(prev,ensure_ascii=False,indent=2))
