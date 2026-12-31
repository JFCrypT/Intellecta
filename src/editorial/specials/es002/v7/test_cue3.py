from pathlib import Path
import json,subprocess,wave,hashlib
import numpy as np
from synth import norm,transcribe,runtime
from faster_whisper import WhisperModel
base=Path(__file__).resolve().parent;out=base/'output';T=json.loads((out/'timeline.json').read_text());p=T['segments'][2];SR=48000
def dec(p,ac):return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-ac',str(ac),'-ar',str(SR),'-f','f32le','-']),dtype='<f4').reshape(-1,ac).copy()
def write(p,y):
 with wave.open(str(p),'wb')as f:f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes(np.round(np.clip(y,-.999,.999)*32767).astype('<i2').tobytes())
v=dec(out/'narration.wav',1);m=dec(out/'music_mix.wav',2);asr=WhisperModel(str(runtime/'modelos/whisper-small'),device='cpu',compute_type='int8',cpu_threads=2)
a=max(0,round((p['start']-.025)*SR));b=min(len(v),round((p['end']+.025)*SR));q0=out/'test3.wav'
for bitrate,duck in [('192k',0),('320k',0),('256k',8),('192k',8),('256k',14),('192k',14),('256k',24)]:
 fac=np.ones(len(v),np.float32);start=round((p['start']-.1)*SR);end=round((p['end']+.1)*SR);fade=round(.12*SR);g=10**(-duck/20);fac[start:start+fade]=np.linspace(1,g,fade);fac[start+fade:end-fade]=g;fac[end-fade:end]=np.linspace(g,1,fade);mix=v+m*fac[:,None]
 write(q0,mix[a:b]);m4a=out/f'test3_{bitrate}_{duck}.m4a';subprocess.run(['ffmpeg','-v','error','-y','-i',str(q0),'-c:a','aac','-b:a',bitrate,str(m4a)],check=True)
 rr=[]
 for beam in [5,1]:
  tx,_=transcribe(asr,m4a,beam);ok=norm(tx)==norm(p['spoken']);rr.append({'beam':beam,'text':tx,'exact':ok});print(bitrate,duck,beam,ok,tx,flush=True)
  if ok:
   write(out/'mix_cue3_corrected.wav',mix);write(out/'music_mix_cue3_corrected.wav',m*fac[:,None]);(out/'QA_cue3_test.json').write_text(json.dumps({'bitrate':bitrate,'duck_db':duck,'speech_unchanged':True,'trial':rr,'sha256':hashlib.sha256((out/'mix_cue3_corrected.wav').read_bytes()).hexdigest()},ensure_ascii=False,indent=2));raise SystemExit(0)
raise SystemExit(1)
