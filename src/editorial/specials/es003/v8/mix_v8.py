"""Mix existing locally-authorized CC0 soundtrack excerpts, all with positive historical CLAP windows."""
import json,hashlib,subprocess,wave,math
from pathlib import Path
import numpy as np
p=Path(__file__).parent;rate=48000
tim=json.loads((p/'qa/timing_narrativa.json').read_text());n=tim['samples'];dur=n/rate
def ff(cmd):return subprocess.check_output(['ffmpeg','-v','error',*cmd])
def write(nm,x):
 with wave.open(str(p/nm),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(rate);w.writeframes(np.rint(np.clip(x,-1,1)*32767).astype('<i2').tobytes())
def rms(x):return float(np.sqrt(np.mean(x*x)))
voice=np.frombuffer(ff(['-i',str(p/'narracion_unmixed.wav'),'-f','f32le','-']),np.float32)
assert len(voice)==n
cands=json.loads((p/'qa/music_candidates_v8.json').read_text())
used=[];mixmusic=None;fade=round(.7*rate);end=0
maxs=[round(q['duration_available']*rate) for q in cands]; ktracks=next((k for k in range(1,len(cands)+1) if sum(maxs[:k])-(k-1)*fade>=n),None)
assert ktracks is not None,('No fully validated music reservoir long enough',dur)
required=n+(ktracks-1)*fade;lengths=maxs[:ktracks];lengths[-1]=required-sum(lengths[:-1])
if ktracks>1 and lengths[-1]<10*rate:
 delta=10*rate-lengths[-1];lengths[0]-=delta;lengths[-1]+=delta
assert all(q>0 and q<=m for q,m in zip(lengths,maxs))
for k,r in enumerate(cands[:ktracks]):
 if end>=n:break
 a=r['offset'];maxlen=round(r['duration_available']*rate)
 # Bound duration to validated source windows and actual narration.
 length=lengths[k]
 if length<round(7*rate) and k>0:raise ValueError('Last very short clip; adjust preceding cuts for coherent musical transition')
 src=p/'music'/r['local'];assert hashlib.sha256(src.read_bytes()).hexdigest()==r['sha256']
 stop=a+length/rate
 rows=[z for z in r['rows'] if z['time']<stop and z['time']+10>a]
 assert rows and all(z['margin']>0 for z in rows)
 assert rows[0]['time']<=a and rows[-1]['time']+10>=stop-1e-6
 assert all(b['time']-a1['time']<=10 for a1,b in zip(rows,rows[1:]))
 full=np.frombuffer(ff(['-i',str(src),'-ac','1','-ar',str(rate),'-f','f32le','-']),np.float32);start_sample=round(a*rate);raw=full[start_sample:start_sample+length].copy();assert len(raw)==length
 levels=[rms(raw[j:j+rate]) for j in range(0,len(raw)-rate+1,rate)];assert min(levels)>.014
 raw*=.23/rms(raw)
 if mixmusic is None:mixmusic=raw;output_start=0
 else:
  # equal-power crossfade inside existing authorized, non-overlapping source excerpts
  x=np.linspace(0,np.pi/2,fade);blend=mixmusic[-fade:]*np.cos(x)+raw[:fade]*np.sin(x)
  output_start=end-fade;mixmusic=np.r_[mixmusic[:-fade],blend,raw[fade:]]
 end=len(mixmusic)
 used.append(dict(title=r['title'],author=r['author'],source=r['source'],license=r['license'],sha256=r['sha256'],source_start=a,source_end=stop,timeline_start=output_start/rate,timeline_end=end/rate,min_1s_rms=min(levels),clap_rows=rows,margin_min=min(z['margin'] for z in rows),prior_use=r['used_prior']))
assert len(mixmusic)==n,(len(mixmusic),n)
f=round(.25*rate);mixmusic[:f]*=np.linspace(0,1,f);mixmusic[-f:]*=np.linspace(1,0,f)
idx=np.zeros(n,bool)
for j in range(0,n,rate//10):
 if rms(voice[j:j+rate//10])>.025:idx[j:j+rate//10]=True
mixmusic*=rms(voice[idx])/rms(mixmusic[idx])/10**(24/20)
mix=voice+mixmusic;g=min(1,.8/max(abs(mix)))
voice=voice*g;mixmusic=mixmusic*g;mix=mix*g
for nm,x in [('narracion.wav',voice),('musica.wav',mixmusic),('mezcla.wav',mix)]:write(nm,x)
qa=dict(tracks=used,crossfade_s=.7,ratio_db=20*math.log10(rms(voice[idx])/rms(mixmusic[idx])),mix_peak=float(max(abs(mix))),note='CC0 locally authorized existing recordings; exact source SHA; historical 10s CLAP windows cover each cut in positive 5s grid; not human audition. No invented music.')
(p/'qa/MUSIC_V8_QA.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2))
base=(p.parent/'approved/CAPTION.txt').read_text().splitlines()[:-1]
credit=['Música: '+r['title']+' — '+r['author']+' (CC0). '+r['source'] for r in used]
(p/'CAPTION_V8.txt').write_text('\n'.join(base+credit)+'\n')
print(json.dumps(qa,ensure_ascii=False,indent=2))
