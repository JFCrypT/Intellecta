"""Concatenate complete syntactic blocks without time compression."""
import pathlib,json,hashlib,subprocess,math,wave,re
import numpy as np
from PIL import ImageFont
P=pathlib.Path(__file__).resolve().parent;rate=48000
rows=json.loads((P/'guion.json').read_text());approval=json.loads((P/'voice_approval.json').read_text())
assert len(approval)==9
sha=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
def pcm(path):return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-ar',str(rate),'-ac','1','-f','f32le','-']),'<f4').copy()
def wav(path,a):
 with wave.open(str(path),'wb')as w:w.setnchannels(1 if a.ndim==1 else a.shape[1]);w.setsampwidth(2);w.setframerate(rate);w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes())
# Natural boundary pauses: comma/linking colon shorter, sentence or paragraph modest.
pauses=[.16,.07,.10,.28,.15,.17,.13,.17,.45]
# Preserve word order and all content in subtitles even if a phonetic ASR spelling differs.
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',43)
blocks=[];out=[];timeline=[];cues=[];t=0
import difflib,unicodedata
def norm(s):
 s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
 return ''.join(re.findall('[a-z0-9]+',s))
def expand(w):
 # Map numbers and case; single ASR numeral can represent multiple spoken words.
 d={'18':['dieciocho'],'36':['treinta','y','seis'],'54':['cincuenta','y','cuatro'],'270':['doscientos','setenta'],'3':['tres'],'1':['un']}
 z=norm(w['word']);return d.get(z,[z])
def subtitle_words(expected,words):
 # Align approved printed words with word timestamps by sequence matcher and
 # interpolate only within the adjacent ASR span for known phonetic variants.
 target=expected.split();arr=[];sources=[]
 for w in words:
  ex=expand(w);n=len(ex)
  for i,k in enumerate(ex):arr.append(k);sources.append({'start':w['start']+(w['end']-w['start'])*i/n,'end':w['start']+(w['end']-w['start'])*(i+1)/n})
 a=[norm(x)for x in target];m=difflib.SequenceMatcher(None,a,arr,autojunk=False);mapped=[None]*len(a)
 for tag,i,j,k,l in m.get_opcodes():
  if tag=='equal':
   for e in range(j-i):mapped[i+e]=sources[k+e]
  elif j>i:
   st=sources[k]['start']if k<len(sources)else sources[-1]['end'];en=sources[l-1]['end']if l>k else st
   if en<=st:en=st+.06*(j-i)
   for e in range(j-i):mapped[i+e]={'start':st+(en-st)*e/(j-i),'end':st+(en-st)*(e+1)/(j-i)}
 assert all(mapped)
 return [x|{'word':w}for x,w in zip(mapped,target)]
def groups(ws):
 g=[];out=[]
 for w in ws:
  z=' '.join(x['word']for x in g+[w])
  if g and (len(z)>42 or font.getlength(z)>950 or w['end']-g[0]['start']>3.2):out.append(g);g=[]
  g.append(w)
  if len(z)>22 and w['word'][-1]in '.!?;':out.append(g);g=[]
 if g:out.append(g)
 if len(out)>1 and len(out[-1])==1 and len(out[-2])>=4:out[-1]=out[-2][-2:]+out[-1];out[-2]=out[-2][:-2]
 return out
# Digital timing in exact 24-fps frames, padding silence only. Every original voiced sample retained.
for r in rows:
 i=r['id'];q=approval[str(i)];f=P/'voice'/q['take'];assert sha(f)==q['sha256'] and q['fin_token'] and q['pass']
 x=pcm(f);x*=.14/max(np.sqrt(np.mean(x*x)),1e-6)
 if abs(x).max()>.80:x*=.80/abs(x).max()
 leading=.15 if i==1 else 0
 n=round((leading+len(x)/rate+pauses[i-1])*24);total=n*rate//24
 assert total>=round(leading*rate)+len(x)
 y=np.zeros(total,np.float32);idx=round(leading*rate);y[idx:idx+len(x)]=x;out.append(y)
 st=t+leading;en=st+len(x)/rate
 ws=subtitle_words(r['display'],q['words']);gs=groups(ws)
 for k,g in enumerate(gs):
  a=max(st,st+g[0]['start']-.035);b=min(en+.20,st+g[-1]['end']+.18,t+total/rate-.035)
  if k+1<len(gs):b=min(b,st+gs[k+1][0]['start']-.025)
  txt=' '.join(z['word']for z in g)
  if b<=a:b=min(t+total/rate-.01,a+.12)
  assert b>a and font.getlength(txt)<1000
  cues.append({'start':a,'end':b,'text':txt,'block':i,'cps':len(txt)/(b-a)})
 blocks.append({'id':i,'start':t,'end':t+total/rate,'frames':n,'voice_start':st,'voice_end':en,'duration_voice':len(x)/rate,'take':q['take'],'text':r['display']})
 t+=total/rate
raw=np.concatenate(out);wav(P/'narracion_continua.wav',raw)
j={'duration':len(raw)/rate,'frames':len(raw)//2000,'speech_duration':sum(x['duration_voice']for x in blocks),'word_count':sum(r['words']for r in rows),'blocks':blocks,'cues':cues,'peak':float(abs(raw).max()),'note':'Guion íntegro; empalmes sintácticos y silencios naturales. Sin time stretching, ninguna muestra vocal recortada durante ensamble.'}
(P/'schedule.json').write_text(json.dumps(j,ensure_ascii=False,indent=2));print(j['duration'],j['word_count'],j['speech_duration'],max(a['cps']for a in cues))
