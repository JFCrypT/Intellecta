"""Natural-rate narration. Derive the visual runtime from the actual accepted voice."""
from pathlib import Path
import json,math,hashlib,subprocess,wave
import numpy as np
base=Path(__file__).resolve().parent;out=base/'output';out.mkdir(exist_ok=True)
SR=48000;FR=24
cs=json.loads((base/'cues.json').read_text()); plans=[]; samples=[]
at=round(.12*SR)
for i,c in enumerate(cs,1):
 p=base/'voice'/f'cue{i:02}.wav'; j=json.loads(p.with_suffix('.json').read_text())
 assert j['accepted'] and j['expected']==c['spoken'] and j['sha256']==hashlib.sha256(p.read_bytes()).hexdigest()
 words=j['words']; assert words
 x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-ac','1','-ar',str(SR),'-f','f32le','-']),dtype='<f4').copy()
 # Preserve complete finite Orpheus waveform, not estimated ASR endpoint.
 a=0.;b=len(x)/SR
 hop=round(.02*SR);rs=[np.sqrt(np.mean(x[k:min(len(x),k+hop)]**2))for k in range(0,len(x),hop)]
 ix=np.flatnonzero(np.array(rs)>max(.006,.025*max(rs)))
 if len(ix):words[-1]['end']=max(words[-1]['end'],min(b,(ix[-1]+1)*hop/SR+.02))
 x=x[round(a*SR):round(b*SR)]
 fade=min(round(.008*SR),len(x)//2);x[:fade]*=np.linspace(0,1,fade);x[-fade:]*=np.linspace(1,0,fade)
 rms=float(np.sqrt(np.mean(x*x)));x*=min(.115/max(rms,1e-9),.72/max(float(np.max(np.abs(x))),1e-9))
 end=at+len(x);samples.append((at,x))
 # natural brief inter-sentence break, no arbitrary scene slot or speed alteration.
 plan={'i':i,'start':at/SR,'end':end/SR,'words':[{'word':w['word'],'start':at/SR+max(0,w['start']-a),'end':at/SR+max(0,w['end']-a)}for w in words],'spoken':c['spoken'],'raw_transcript':j['transcription'],'raw_sha256':j['sha256'],'tempo':1.0,'full_raw_waveform_preserved':True,'sample_count':len(x)}
 if j.get('syntactic_subtakes'):
  ranges=[];k=0
  for part in j['syntactic_subtakes']:
   nwords=len(part['words']);pw=plan['words'][k:k+nwords];assert len(pw)==nwords
   ranges.append({'expected':part['expected'],'start':pw[0]['start'],'end':pw[-1]['end']});k+=nwords
  assert k==len(plan['words']);plan['subtake_ranges']=ranges
 plans.append(plan);at=end+round(.09*SR)
NFR=math.ceil((at/SR+.28)*FR); N=NFR*SR//FR
voice=np.zeros(N,dtype=np.float32); mask=np.zeros(N,dtype=np.uint8)
for a,x in samples:voice[a:a+len(x)]=x;mask[a:a+len(x)]=1
with wave.open(str(out/'narration.wav'),'wb')as f:
 f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes(np.round(voice*32767).astype('<i2').tobytes())
np.save(out/'voice_mask.npy',mask)
# Segment boundaries are exact frame indices; action begins with relevant spoken clause.
bounds=[0]+[round(p['start']*FR) for p in plans[1:]]+[NFR]
result={'duration_s':NFR/FR,'frame_count':NFR,'fps':FR,'boundaries_frames':bounds,'segments':plans,'narration_sha256':hashlib.sha256((out/'narration.wav').read_bytes()).hexdigest(),'voice_active_rms':float(np.sqrt(np.mean(voice[mask>0]**2))),'words':sum(len(c['spoken'].split()) for c in cs),'wpm':60*sum(len(c['spoken'].split())for c in cs)/(NFR/FR)}
(out/'timeline.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(json.dumps({k:v for k,v in result.items() if k!='segments'},indent=2))
