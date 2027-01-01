from pathlib import Path
import json, subprocess, re, unicodedata, difflib, hashlib
import numpy as np
from faster_whisper import WhisperModel
P=Path(__file__).resolve().parent.parent
model=WhisperModel(str(P/'source_assets/models/whisper-small'),device='cpu',compute_type='int8',cpu_threads=2,num_workers=1,local_files_only=True)
def normal(s):
 s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
 for a,b in [('0,20','cero coma veinte'),('0.20','cero coma veinte'),('0,15','cero coma quince'),('0.15','cero coma quince'),('35','treinta y cinco'),('90','noventa'),('20','veinte'),('15','quince'),('100','cien'),('5','cinco'),('0','cero'),('2','dos')]:
   s=re.sub(r'(?<![\w.,])'+re.escape(a)+r'(?![\w.,])',b,s)
 s=re.sub(r'\b(?:atan\s*dos|atan2|atan\s*2)\b','atan dos',s)
 return ' '.join(re.findall('[a-z0-9]+',s))
for ep in ('EP085','EP086','EP087'):
 d=P/'voz'/ep
 for j in sorted(d.glob('voz_*.json')):
  info=json.loads(j.read_text())
  if 'transcription' in info: continue
  p=j.with_suffix('.wav')
  assert hashlib.sha256(p.read_bytes()).hexdigest()==info['sha256']
  a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-ar','16000','-ac','1','-f','f32le','-']),'<f4').copy()
  seg,_=model.transcribe(a,language='es',beam_size=5,word_timestamps=True,condition_on_previous_text=False,vad_filter=False)
  ss=list(seg);tx=' '.join(x.text.strip() for x in ss)
  info['transcription']=tx
  info['words']=[dict(word=w.word,start=w.start,end=w.end,probability=w.probability) for s in ss for w in (s.words or [])]
  info['normalized_expected']=normal(info['texto']);info['normalized_asr']=normal(tx)
  info['ratio']=difflib.SequenceMatcher(None,info['normalized_expected'],info['normalized_asr']).ratio()
  info['exact_asr']=info['normalized_expected']==info['normalized_asr']
  j.write_text(json.dumps(info,ensure_ascii=False,indent=2))
  print(ep,p.name,info['ratio'],tx,flush=True)
