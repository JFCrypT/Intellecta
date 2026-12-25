"""Verifica candidatos dudosos contra ASR medium; conserva toma exacta."""
from pathlib import Path
import json,sys,re,unicodedata,hashlib,shutil,subprocess
import numpy as np
from faster_whisper import WhisperModel
ROOT=Path(__file__).resolve().parents[4];base=ROOT/'build/EP024/voice'
cues=json.loads((Path(__file__).parent/'cues.json').read_text())
model=WhisperModel(str(ROOT/'build/voz/modelos/whisper-medium'),device='cpu',compute_type='int8',cpu_threads=2)
mapping={'aes':'a e ese','ecb':'e ce be','cbc':'ce be ce','cfb':'ce efe be','ofb':'o efe be','ctr':'ce te erre','gcm':'ge ce eme','xor':'equis or'}
def norm(s):
 s=s.lower();s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))
 s=re.sub(r"\b0[,.]5\b","cero coma cinco",s);s=re.sub(r'\b(25|50|55|60|64|70|75)\s*%',r'\1 por ciento',s)
 s=re.sub(r"\b95[,.]83\s*%","noventa y cinco coma ochenta y tres por ciento",s)
 s=re.sub(r"\b95[,.]83\b","noventa y cinco coma ochenta y tres",s)
 s=re.sub(r"\b23\b","veintitres",s)
 s=' '.join(re.findall(r'[a-z0-9]+',s))
 for a,b in [('0','cero'),('1','uno'),('2','dos'),('4','cuatro'),('5','cinco'),('16','dieciseis'),('rungekutta','runge kutta')]:s=re.sub(r'\b'+a+r'\b',b,s)
 for a,b in [('25','veinticinco'),('50','cincuenta'),('75','setenta y cinco')]:s=re.sub(r'\b'+a+r'\b',b,s)
 s=re.sub(r'\b(iti|i te|ai ti)\b','it',s);s=re.sub(r'\b(o te|ou ti)\b','ot',s);s=re.sub(r'\b(pe ele ce|p l c)\b','plc',s);s=re.sub(r'\b70\b','setenta',s);s=re.sub(r'\b55\b','cincuenta y cinco',s);s=re.sub(r'\b15\b','quince',s)
 s=re.sub(r'\b20\b','veinte',s);s=re.sub(r'\b10\b','diez',s);s=re.sub(r'\b35\b','treinta y cinco',s);s=re.sub(r'\b40\b','cuarenta',s);s=re.sub(r'\bms\b','milisegundos',s)
 s=re.sub(r"\b60\b","sesenta",s);s=re.sub(r"\b64\b","sesenta y cuatro",s)
 s=re.sub(r"\bescada\b","scada",s)
 s=re.sub(r"\b(?:lin|leen)\b","lean",s);s=re.sub(r"\bsori\b","sorry",s)
 return s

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
(ROOT/'build/EP024/QA_VOZ.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('verified',sum(not r.get('failed') for r in report.values()),'/',len(cues))
