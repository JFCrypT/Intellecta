"""Verifica candidatos dudosos contra ASR medium; conserva toma exacta."""
from pathlib import Path
import json,sys,re,unicodedata,hashlib,shutil,subprocess
import numpy as np
from faster_whisper import WhisperModel
ROOT=Path(__file__).resolve().parents[4];base=ROOT/'build/EP039/voice'
cues=json.loads((Path(__file__).parent/'cues.json').read_text())
model=WhisperModel(str(ROOT/'build/voz/modelos/whisper-medium'),device='cpu',compute_type='int8',cpu_threads=2)
mapping={'aes':'a e ese','ecb':'e ce be','cbc':'ce be ce','cfb':'ce efe be','ofb':'o efe be','ctr':'ce te erre','gcm':'ge ce eme','xor':'equis or'}
def norm(s):
 s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
 s=re.sub(r'[^a-z0-9 ]',' ',s);s=' '.join(s.split())
 for k,v in mapping.items():
  for form in [v,v.replace(' ','')]:
   s=re.sub(r'\b'+re.escape(form)+r'\b',k,s)
 s=re.sub(r'\b0\b','cero',s);s=re.sub(r'\b2\b','dos',s)
 s=re.sub(r'\bene\b','n',s)
 return s.replace('128','ciento veintiocho').replace('ciento veinte y ocho','ciento veintiocho').replace('256','doscientas cincuenta y seis').replace('24','veinticuatro').replace('8','ocho').replace('1 hz','un hercio').replace(' hz',' hercios').replace(' hertz',' hercios').replace(' hertzs',' hercios').replace(' herzio',' hercio').replace(' hercios',' hercios')
report={}
for i,c in enumerate(cues,1):
 dest=base/f'voz_{i:02}.wav';jd=dest.with_suffix('.json')
 if not jd.is_file():continue
 m=json.loads(jd.read_text())
 if m['exact']:report[str(i)]={'exact_small':True,'sha256':m['sha256']};continue
 if m.get('verified_medium'):report[str(i)]={'exact_medium':True,'sha256':m['sha256']};continue
 for wav in sorted((base/'trials').glob(f'voz_{i:02}_a*.wav')):
  meta=json.loads(wav.with_suffix('.json').read_text())
  assert hashlib.sha256(wav.read_bytes()).hexdigest()==meta['sha256']
  audio=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(wav),'-ar','16000','-ac','1','-f','f32le','-']),dtype='<f4').copy()
  seg,_=model.transcribe(audio,language='es',beam_size=5,word_timestamps=True,condition_on_previous_text=False)
  seg=list(seg);txt=' '.join(s.text.strip() for s in seg)
  print(i,wav.name,c['text'],'=>',txt,flush=True)
  if norm(txt)==norm(c['text']):
   meta.update(verified_medium=True,medium_transcription=txt,words=[{'word':w.word,'start':w.start,'end':w.end} for s in seg for w in s.words or []])
   shutil.copyfile(wav,dest);jd.write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
   report[str(i)]={'exact_medium':True,'sha256':meta['sha256']};break
 else:report[str(i)]={'failed':True}
(ROOT/'build/EP039/QA_VOZ.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('verified',sum(not r.get('failed') for r in report.values()),'/',len(cues))
