"""Montaje final EP024: fuentes aprobadas, voces verificadas, música autorizada sin solapamientos."""
from pathlib import Path
import sys,json,hashlib,wave,math,subprocess,bisect,os
from functools import lru_cache
import numpy as np
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[4]
EP=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(EP));sys.path.insert(0,str(ROOT))
import animar_v3
from src.produccion.revision_didactica import font
BASE=ROOT/'build/EP024'
out=BASE/'final';out.mkdir(exist_ok=True)
SR=24000;FPS=30;N=SR//FPS
cues=json.loads((Path(__file__).parent/'cues.json').read_text())
voice=[]
for i,c in enumerate(cues,1):
 p=BASE/'voice'/f'voz_{i:02}.wav';j=json.loads(p.with_suffix('.json').read_text())
 assert (j['exact'] or j.get('verified_medium')) and j['expected']==c['text'],(i,j)
 assert hashlib.sha256(p.read_bytes()).hexdigest()==j['sha256']
 with wave.open(str(p),'rb') as f:
  assert (f.getnchannels(),f.getsampwidth(),f.getframerate())==(1,2,SR)
  x=np.frombuffer(f.readframes(f.getnframes()),dtype='<i2').astype(np.float32)/32768
 voice.append((c,x,j))
def writewav(path,x):
 with wave.open(str(path),'wb') as f:
  f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
parts=[];segments=[];cursor=0
for i,(c,x,j) in enumerate(voice,1):
 rms=np.sqrt(np.mean(x*x));peak=np.max(abs(x))
 x=x*min(.115/rms,.82/peak)
 before=round(.06*SR);after=round((.10 if i<len(voice) and c['scene']==voice[i][0]['scene'] else .22)*SR)
 frames=max(math.ceil((before+len(x)+after)/N),math.ceil(len(c['text'])*FPS/18.8),math.ceil(1.95*FPS))
 chunk=np.zeros(frames*N,np.float32);chunk[before:before+len(x)]=x
 parts.append(chunk)
 segments.append({'cue':i,'scene':c['scene'],'first_frame':cursor,'last_frame_exclusive':cursor+frames,'voice_start_s':cursor/FPS+before/SR,'voice_end_s':cursor/FPS+(before+len(x))/SR,'text':c['text'],'sha256':j['sha256']})
 cursor+=frames
narr=np.concatenate(parts);total=len(narr)/SR
assert 45<=total<=120,total
# Use only existing authorized recordings and unused source intervals; never reconstruct.
tracks=[
 ('Neon','Scott Buckley','Neon_Scott_Buckley.mp3','3d0cb0662c74a33df9683a5650a862b4d84599affc71ccd060028f816586ff59',[(9,19)]),
 ('Electric Dreams','Scott Buckley','electric-dreams.mp3','7c570cd7f2d0611fca3d6e411490bc22e1c95473a93583e93888cbb0472ddcb4',[(171,178.6666666667)]),
 ('Cloud Dancer','Kevin MacLeod','Cloud_Dancer.mp3','d329666f15f516b8742532d9dc45309e2019cc1505d4636fdadb7bf6000a8d5c',[(0,7)]),
 ('Neon','Scott Buckley','Neon_Scott_Buckley.mp3','3d0cb0662c74a33df9683a5650a862b4d84599affc71ccd060028f816586ff59',[(0,9)]),
 ('Electric Dreams','Scott Buckley','electric-dreams.mp3','7c570cd7f2d0611fca3d6e411490bc22e1c95473a93583e93888cbb0472ddcb4',[(268,278)]),
 ('Brain Dance','Kevin MacLeod','Brain_Dance.mp3','59daa6423c9d61238dd9c31f7139606267238b6e448dc42e12e0d6d77d663b8e',[(12,15.9)])]
music=np.zeros(len(narr),np.float32);mcur=0;used=[]
for title,author,name,sha,intervals in tracks:
 if mcur>=len(music):break
 path=BASE/'music'/name
 assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
 for start,end in intervals:
  if mcur>=len(music):break
  count=min(len(music)-mcur,round((end-start)*SR))
  data=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss',str(start),'-i',str(path),'-t',str(count/SR),'-ac','1','-ar',str(SR),'-f','f32le','-']),dtype='<f4').copy()
  assert len(data)>=count-2
  data=np.pad(data,(0,max(0,count-len(data))))[:count]
  # Brief taper at source joins; no repeated segment or generated continuation.
  fade=min(round(.20*SR),count//2)
  if fade:data[:fade]*=np.linspace(0,1,fade);data[-fade:]*=np.linspace(1,0,fade)
  music[mcur:mcur+count]=data
  used.append({'title':title,'author':author,'source_sha256':sha,'source_start_s':start,'source_end_s':start+count/SR})
  mcur+=count
assert mcur==len(music),'insufficient authorized music'
win=SR//10
mask=np.array([np.sqrt(np.mean(narr[j:j+win]**2))>.025 for j in range(0,len(narr)-win+1,win)])
idx=np.repeat(mask,win);idx=np.pad(idx,(0,len(narr)-len(idx)),constant_values=False)
ratio=np.sqrt(np.mean(narr[idx]**2))/np.sqrt(np.mean(music[idx]**2));music*=ratio/10**(22/20)
mix=narr+music;gain=min(1,.80/np.max(abs(mix)));mix*=gain;music*=gain;narr*=gain
for name,x in [('narracion',narr),('musica',music),('mezcla',mix)]:writewav(out/(name+'.wav'),x)
# Captions: exact approved words; safe lower text band, away from mathematical panel.
f=font(33,True)
def fits(t):return len(t)<=42 and f.getlength(t)<=875
def break_penalty(a,b):
 last=a[-1].lower().strip(".,;:¿?¡!");first=b[0].lower().strip(".,;:¿?¡!")
 if last=="o" and first=="exclusiva":return 1000
 if last in {"de","del","la","el","las","los","una","un","con","por","para","y","o","en","su","sus"}:return 45
 if a[-1].endswith((".",",",";","?",":")):return -20
 return 0
def wrap(words):
 s=' '.join(words)
 if fits(s):return [s]
 opts=[[' '.join(words[:j]),' '.join(words[j:])] for j in range(1,len(words))]
 opts=[a for a in opts if all(fits(x) for x in a)]
 return min(opts,key=lambda a:abs(len(a[0])-len(a[1]))+break_penalty(a[0].split(),a[1].split())) if opts else None
caps=[]
for s in segments:
 words=s['text'].split();ls=wrap(words);groups=[ls] if ls else []
 if not ls:
  choices=[]
  for j in range(1,len(words)):
   a,b=wrap(words[:j]),wrap(words[j:])
   if a and b:choices.append((abs(len(' '.join(a))-len(' '.join(b)))+break_penalty(words[:j],words[j:]),[a,b]))
  assert choices,s
  groups=min(choices,key=lambda v:v[0])[1]
 start=s['first_frame'];duration=s['last_frame_exclusive']-start
 denom=sum(len(' '.join(g)) for g in groups);elapsed=0
 for j,g in enumerate(groups):
  elapsed+=len(' '.join(g))
  end=s['last_frame_exclusive'] if j==len(groups)-1 else s['first_frame']+round(duration*elapsed/denom)
  assert end>start
  caps.append({'first_frame':start,'last_frame_exclusive':end,'lines':g,'cue':s['cue']})
  start=end
def mark(ms):
 h,r=divmod(ms,3600000);m,r=divmod(r,60000);s,ms=divmod(r,1000);return f'{h:02}:{m:02}:{s:02},{ms:03}'
(out/'SRT_FINAL.srt').write_text('\n\n'.join(f"{i}\n{mark(round(c['first_frame']/FPS*1000))} --> {mark(round(c['last_frame_exclusive']/FPS*1000))}\n"+'\n'.join(c['lines']) for i,c in enumerate(caps,1))+'\n')
plan={'duration_s':total,'frame_count':cursor,'music_source_sections':used,'active_ratio_dB':float(20*np.log10(np.sqrt(np.mean(narr[idx]**2))/np.sqrt(np.mean(music[idx]**2)))),'peak':float(np.max(abs(mix))),'segments':segments,'captions':caps}
(out/'plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n')
# Per-scene animation sampled into 36 meaningful stages; final frame equals approved base.
scene_bounds={}
for s in segments:
 scene_bounds.setdefault(s['scene'],[s['first_frame'],s['last_frame_exclusive']])[1]=s['last_frame_exclusive']
@lru_cache(maxsize=18)
def picture(i,phase,caption_id):
 im=animar_v3.frame(i,phase/36).copy()
 d=ImageDraw.Draw(im);d.rounded_rectangle((62,1736,960,1845),radius=16,fill='#071c29',outline='#285264',width=2)
 c=caps[caption_id]
 for k,line in enumerate(c['lines']):
  d.text((510,1747+41*k),line,fill='#f5f2e9',font=f,anchor='mt')
 # Credits: title/author and exact license in visible footer; source links recorded in dossier.
 if i==6 and phase>=25:
  titles=list(dict.fromkeys((x['title'],x['author']) for x in used))
  sb=' / '.join(t for t,a in titles if a=='Scott Buckley')
  km=' / '.join(t for t,a in titles if a=='Kevin MacLeod')
  d.text((510,1833),(sb+' · Scott Buckley') if sb else '',fill='#b5c7d0',font=font(21),anchor='mt')
  d.text((510,1855),(km+' · Kevin MacLeod') if km else '',fill='#b5c7d0',font=font(21),anchor='mt')
  d.text((510,1877),'scottbuckley.com.au · incompetech.com',fill='#b5c7d0',font=font(19),anchor='mt')
  d.text((510,1898),'creativecommons.org/licenses/by/4.0/ · Recorte y mezcla',fill='#b5c7d0',font=font(19),anchor='mt')
 return im.tobytes()
starts=[c['first_frame'] for c in caps]
cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',str(out/'mezcla.wav'),'-c:v','libx264','-preset','fast','-crf','22','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart','-shortest',str(out/'EP024_candidato.mp4')]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for n in range(cursor):
 ci=bisect.bisect_right(starts,n)-1;scene=segments[caps[ci]['cue']-1]['scene'];lo,hi=scene_bounds[scene]
 phase=min(36,round(36*(n-lo)/max(1,hi-lo-1)))
 p.stdin.write(picture(scene,phase,ci))
 if n%300==0:print(n,cursor,flush=True)
p.stdin.close();assert p.wait()==0
print('candidate',total,used,flush=True)
