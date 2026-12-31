"""Retain complete original phonations; Whisper endpoint is not an acoustic cut point."""
from pathlib import Path
import json,hashlib,subprocess,wave,shutil,numpy as np
base=Path(__file__).resolve().parent;voice=base/'voice';backup=voice/'pre_full_tails';backup.mkdir(exist_ok=True);SR=24000
def decode(p):return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-ac','1','-ar',str(SR),'-f','f32le','-']),dtype='<f4').copy()
def lastvoiced(x,sr):
 hop=max(1,round(.02*sr));r=[np.sqrt(np.mean(x[i:min(len(x),i+hop)]**2))for i in range(0,len(x),hop)]
 idx=np.flatnonzero(np.array(r)>max(.006,.025*max(r)))
 return min(len(x)/sr,(idx[-1]+1)*hop/sr+.02) if len(idx) else len(x)/sr
for i in (3,5,7):
 p=voice/f'cue{i:02}.wav';j=p.with_suffix('.json');z=json.loads(j.read_text());shutil.copyfile(p,backup/p.name);shutil.copyfile(j,backup/j.name)
 xs=[];words=[];at=0
 for k,part in enumerate(z['syntactic_subtakes']):
  q=voice/'split'/part['file'];assert hashlib.sha256(q.read_bytes()).hexdigest()==part['sha256']
  x=decode(q);fade=round(.008*SR);x[:fade]*=np.linspace(0,1,fade);x[-fade:]*=np.linspace(1,0,fade)
  ws=[{'word':w['word'],'start':at/SR+w['start'],'end':at/SR+w['end']}for w in part['words']]
  ws[-1]['end']=max(ws[-1]['end'],at/SR+lastvoiced(x,SR));words+=ws
  xs.append(x);at+=len(x)
  if k+1<len(z['syntactic_subtakes']):gap=np.zeros(round(.025*SR),np.float32);xs.append(gap);at+=len(gap)
 data=np.concatenate(xs)
 with wave.open(str(p),'wb')as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes(np.round(np.clip(data,-.999,.999)*32767).astype('<i2').tobytes())
 z['words']=words;z['sha256']=hashlib.sha256(p.read_bytes()).hexdigest();z['splice_gap_s']=.025;z['full_raw_subtake_waveforms_preserved']=True;z['prior_composite_sha256']=hashlib.sha256((backup/p.name).read_bytes()).hexdigest();j.write_text(json.dumps(z,ensure_ascii=False,indent=2));print(i,'full duration',len(data)/SR)
