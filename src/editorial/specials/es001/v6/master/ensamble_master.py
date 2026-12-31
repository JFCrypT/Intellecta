import json, subprocess as sp, pathlib,hashlib,math,wave,re,sys
import numpy as np
from PIL import ImageFont
O=pathlib.Path(__file__).resolve().parent;rate=48000
pre=O/'approved/ES001_v6r3_preliminar.mp4';expected_sha='a74236bea7ce7422417d4ef9d4e040f1c92e3efdba6be25a79916f6b04a2be40'
sha=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
assert sha(pre)==expected_sha
n=1295*rate//24
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',42)
def pcm(path,tempo=1,channels=1):
 cmd=['ffmpeg','-v','error','-i',str(path)]
 if abs(tempo-1)>1e-10:cmd+=['-af',f'atempo={tempo:.9f}']
 return np.frombuffer(sp.check_output(cmd+['-ar',str(rate),'-ac',str(channels),'-f','f32le','-']),np.float32).copy().reshape(-1,channels)
def write_wav(path,x):
 if x.ndim==1:x=x[:,None]
 with wave.open(str(path),'wb') as f:f.setnchannels(x.shape[1]);f.setsampwidth(2);f.setframerate(rate);f.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
def timestamp(x,ass=False):
 if ass:
  n=round(x*100);h,n=divmod(n,360000);m,n=divmod(n,6000);s,cs=divmod(n,100);return f'{h}:{m:02}:{s:02}.{cs:02}'
 n=round(x*1000);h,n=divmod(n,3600000);m,n=divmod(n,60000);s,ms=divmod(n,1000);return f'{h:02}:{m:02}:{s:02},{ms:03}'
def typography(s,scene,first=False):
 s=re.sub(r'\bTocas\b','Tocás',s,flags=re.I);s=re.sub(r'\bte ce pe\b','TCP',s,flags=re.I);s=re.sub(r'\bde te ene\b','DTN',s,flags=re.I)
 s=re.sub(r'(\d)\s+,\s*(\d)',r'\1,\2',s)
 s=re.sub(r'\brelay\b','relé',s,flags=re.I)
 if scene in [3,8]:s=re.sub(r'\btcp\b','TCP',s,flags=re.I)
 if scene in [7,8]:s=re.sub(r'\bdtn\b','DTN',s,flags=re.I)
 if s and first:s=s[0].upper()+s[1:]
 return s
def chunks(words,scene,tempo):
 result=[];cur=[]
 for w in words:
  t=typography(' '.join(k['word'].strip() for k in cur+[w]),scene)
  if cur and (len(t)>43 or font.getlength(t)>960 or (w['end']-cur[0]['start'])/tempo>3.1):
   result.append(cur);cur=[]
  cur.append(w)
  if len(t)>23 and w['word'].strip().endswith(('.', '?','!',';')):result.append(cur);cur=[]
 if cur:result.append(cur)
 if len(result)>1 and len(result[-1])==1 and len(result[-2])>=4:
  result[-1]=result[-2][-2:]+result[-1];result[-2]=result[-2][:-2]
 return result
rows=json.load(open(O/'guion.json'));ap=json.load(open(O/'voice_approval.json'))
assert sorted(map(int,ap))==list(range(1,9)),sorted(ap)
bands={1:1660,2:490,3:550,4:1710,5:510,6:475,7:475,8:530}
narration=np.zeros(n,np.float32);cues=[];details=[]
for i,row in enumerate(rows,1):
 a=ap[str(i)];p=O/'voice'/a['take'];assert sha(p)==a['sha256'] and a['pass'] and a['fin_token']
 assert a['expected']==row['spoken'],i
 t0,t1=row['start'],row['end'];start=t0+.18;available=t1-start-.16
 raw=pcm(p)[:,0];tempo=max(1,len(raw)/rate/available);assert tempo<=1.17,(i,tempo)
 x=pcm(p,tempo)[:,0];assert len(x)/rate<=available+.045
 x=x[:round(available*rate)];x=x*.14/max(float(np.sqrt(np.mean(x*x))),.0001)
 if abs(x).max()>.80:x*=.80/abs(x).max()
 ii=round(start*rate);narration[ii:ii+len(x)]=x
 words=a['words'];assert words;groups=chunks(words,i,tempo)
 for k,g in enumerate(groups):
  st=max(start,start+g[0]['start']/tempo-.03)
  en=min(t1-.035,start+g[-1]['end']/tempo+.23)
  if k+1<len(groups):en=min(en,start+groups[k+1][0]['start']/tempo-.035)
  txt=typography(' '.join(w['word'].strip()for w in g),i,first=(k==0))
  assert en>st and font.getlength(txt)<1000,(i,txt,st,en)
  cps=len(txt)/(en-st)
  cues.append({'start':st,'end':en,'text':txt,'scene':i,'y':bands[i],'chars_per_s':cps})
 details.append({'scene':i,'tempo':tempo,'start':start,'end':start+len(x)/rate,'sha256':sha(p),'transcript':a['transcription'],'expected':a['expected']})
assert cues[0]['start']>=.18 and all(a['end']<=b['start']+.006 for a,b in zip(cues,cues[1:]))
music=pcm(O/'music_unmixed.wav',channels=2);assert len(music)==n
active=np.abs(narration)>.006;v=float(np.sqrt(np.mean(narration[active]**2)));m=float(np.sqrt(np.mean(music**2)));music*=v/m*10**(-24/20)
mix=np.stack([narration,narration],axis=1)+music
if abs(mix).max()>.85:mix*=.85/abs(mix).max()
write_wav(O/'narracion_final.wav',narration);write_wav(O/'mezcla.wav',mix)
srt=[];ass=[]
for i,c in enumerate(cues,1):
 srt.append(f"{i}\n{timestamp(c['start'])} --> {timestamp(c['end'])}\n{c['text']}\n")
 txt=c['text'].replace('{','').replace('}','')
 ass.append(f"Dialogue: 0,{timestamp(c['start'],True)},{timestamp(c['end'],True)},Sub,,0,0,0,,{{\\an5\\pos(540,{c['y']})}}{txt}")
(O/'subtitulos.srt').write_text('\n'.join(srt))
(O/'subtitulos.ass').write_text("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,DejaVu Sans,42,&H00FAF8F5,&H00FAF8F5,&H00071A28,&H00071A28,-1,0,0,0,100,100,0,0,3,5,0,5,44,44,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""+'\n'.join(ass)+'\n')
master=O/'ES001_V6_MASTER.mp4'
sp.run(['ffmpeg','-y','-v','error','-threads','2','-i',str(pre),'-i',str(O/'mezcla.wav'),'-vf',f"scale=1080:1920:flags=lanczos,ass={O/'subtitulos.ass'}",'-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p','-threads','3','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',str(master)],check=True)
sp.run(['ffmpeg','-y','-v','error','-i',str(master),'-frames:v','1',str(O/'ES001_PORTADA_FRAME0.png')],check=True)
meta={'status':'PENDING_DECODED_AAC_QA','approved_prelim_sha256':expected_sha,'master_sha256':sha(master),'duration_s':n/rate,'frames':1295,'fps':24,'visual_resolution':'1080x1920 upscaled from approved 540x960 via Lanczos; no new animation, preserved timing; only synced captions','caption_cues':cues,'voice_cues':details,'mix_voice_music_db_target':24,'mix_peak':float(np.max(np.abs(mix))),'max_chars_per_s':max(c['chars_per_s']for c in cues),'portada_sha256':sha(O/'ES001_PORTADA_FRAME0.png')}
(O/'QA_FINAL_PRELIM.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2));print(json.dumps({k:meta[k]for k in ['master_sha256','duration_s','frames','fps','mix_peak','max_chars_per_s']},indent=2))
