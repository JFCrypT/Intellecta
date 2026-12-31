from pathlib import Path
import sys,hashlib,json,re,unicodedata,subprocess,argparse,shutil
import numpy as np
base=Path(__file__).resolve().parent
runtime=base.parents[1]/'specials_master_runtime'
sys.path.insert(0,str(runtime/'src'))
from orpheus import Orpheus
from faster_whisper import WhisperModel

def norm(text):
 s=''.join(c for c in unicodedata.normalize('NFD',text.lower()) if not unicodedata.combining(c))
 s=re.sub(r'(?<=\d)[,.](?=\d)','decimal',s);s=re.sub(r'(?<=\d)\s+coma\s+(?=\d)','decimal',s);s=s.replace('%',' porciento ');s=re.sub(r'\bequi probables\b','equiprobables',s)
 s=re.sub(r'\bpor ciento\b','porciento',s)
 mapping=[('cincuenta coma setenta y tres','50decimal73'),('cinco coma ochenta y seis','5decimal86'),('doscientas cincuenta y tres','253'),('trescientas sesenta y cuatro','364'),('trescientas sesenta y tres','363'),('trescientas sesenta y cinco','365'),('trescientas sesenta y seis','366'),('trescientos sesenta y cinco','365'),('trescientos sesenta y seis','366'),('doscientos cincuenta y tres','253'),('cincuenta y siete','57'),('noventa y nueve','99'),('veintitres','23'),('veintidos','22'),('veinte y tres','23'),('veinte y dos','22'),('cincuenta','50'),('dos','2'),('una','1'),('uno','1'),('tres','3')]
 for a,b in mapping:s=re.sub(r'\b'+a+r'\b',b,s)
 s=re.sub(r'\bcon voz\b','con vos',s);s=re.sub(r'\bque voz\b','que vos',s);return ' '.join(re.findall('[a-z0-9]+',s))
def read_audio(p,sr=16000):
 return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-ac','1','-ar',str(sr),'-f','f32le','-']),dtype='<f4').copy()
def transcribe(engine,p,beam=5):
 arr=read_audio(p);segments,_=engine.transcribe(arr,language='es',beam_size=beam,word_timestamps=True,condition_on_previous_text=False,vad_filter=False)
 seg=list(segments);tx=' '.join(s.text.strip()for s in seg)
 words=[{'word':w.word,'start':w.start,'end':w.end}for s in seg for w in (s.words or [])]
 return tx,words

def main():
 a=argparse.ArgumentParser();a.add_argument('--first',type=int,default=1);a.add_argument('--last',type=int,default=11);a.add_argument('--seeds',default='42,123,917,2026');args=a.parse_args()
 model=runtime/'modelos'; m=Orpheus(model/'model.gguf',model/'snac',hilos=7); asr=WhisperModel(str(model/'whisper-small'),device='cpu',compute_type='int8',cpu_threads=3)
 out=base/'voice';out.mkdir(exist_ok=True); trials=out/'trials';trials.mkdir(exist_ok=True)
 cues=json.loads((base/'cues.json').read_text()); seeds=[int(x)for x in args.seeds.split(',')]
 for idx,c in enumerate(cues,1):
  if not (args.first<=idx<=args.last):continue
  p=out/f'cue{idx:02}.wav';j=p.with_suffix('.json')
  if p.exists() and j.exists():
   info=json.loads(j.read_text())
   if info.get('accepted') and info.get('expected')==c['spoken'] and info.get('sha256')==hashlib.sha256(p.read_bytes()).hexdigest():print('RECOVER',idx,flush=True);continue
  for seed in seeds:
   try:
    q=trials/f'cue{idx:02}_{seed}.wav'; result=m.sintetizar(c['spoken'],q,max_tokens=2200,semilla=seed,voz='male')
    for beam in (5,1):
     tx,words=transcribe(asr,q,beam);exact=norm(tx)==norm(c['spoken'])
     if words:
      used=max(.0,words[-1]['end']-max(0,words[0]['start']-.04))+.10
      available=c['end']-c['start']-.10; tempo=max(1.0,used/available)
     else:tempo=100
     record={'expected':c['spoken'],'transcription':tx,'words':words,'norm_expected':norm(c['spoken']),'norm_transcript':norm(tx),'accepted':bool(exact and 3.0<=used<=30.0),'seed':seed,'beam':beam,'sha256':hashlib.sha256(q.read_bytes()).hexdigest(),'tempo_if_fit':tempo,'model':'Orpheus Rioplatense 1795 male'}
     q.with_suffix(f'.beam{beam}.json').write_text(json.dumps(record,ensure_ascii=False,indent=2))
     print('CUE',idx,'seed',seed,'beam',beam,'exact',exact,'tempo',round(tempo,3),'transcript:',tx,flush=True)
     if record['accepted']:
      shutil.copyfile(q,p);j.write_text(json.dumps(record,ensure_ascii=False,indent=2));break
    else:continue
    break
   except Exception as e:print('RETAKE',idx,seed,repr(e),flush=True)
  else:print('REVIEW_REQUIRED',idx,flush=True)

if __name__=='__main__':main()
