from pathlib import Path
import json,re,subprocess,hashlib,wave,math,unicodedata
import numpy as np
base=Path(__file__).resolve().parent;out=base/'output';T=json.loads((out/'timeline.json').read_text());SR=48000;FR=24;NFR=T['frame_count'];D=T['duration_s'];N=NFR*SR//FR
def decode(p,ac=1):return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-ac',str(ac),'-ar',str(SR),'-f','f32le','-']),dtype='<f4').reshape(-1,ac).copy()
def write(path,y):
 y=np.asarray(y);ch=1 if y.ndim==1 else y.shape[1]
 with wave.open(str(path),'wb')as f:f.setnchannels(ch);f.setsampwidth(2);f.setframerate(SR);f.writeframes(np.round(np.clip(y,-.999,.999)*32767).astype('<i2').tobytes())
def cap(s):
 s=s.strip()
 for a,b in [('cincuenta coma setenta y tres por ciento','50,73%'),('cinco coma ochenta y seis por ciento','5,86%'),('trescientas sesenta y cinco','365'),('trescientas sesenta y seis','366'),('trescientas sesenta y cuatro','364'),('trescientas sesenta y tres','363'),('doscientas cincuenta y tres','253'),('cincuenta y siete','57'),('noventa y nueve por ciento','99%'),('veintitrés','23'),('veintidós','22'),('con voz','con vos'),('que voz','que vos')]:s=re.sub(r'\b'+a+r'\b',b,s,flags=re.I)
 return s
def norm(text):
 s=''.join(c for c in unicodedata.normalize('NFD',text.lower()) if not unicodedata.combining(c))
 s=re.sub(r'(?<=\d)[,.](?=\d)','decimal',s);s=re.sub(r'(?<=\d)\s+coma\s+(?=\d)','decimal',s);s=s.replace('%',' porciento ');s=re.sub(r'\bequi probables\b','equiprobables',s)
 s=re.sub(r'\bpor ciento\b','porciento',s)
 mapping=[('cincuenta coma setenta y tres','50decimal73'),('cinco coma ochenta y seis','5decimal86'),('doscientas cincuenta y tres','253'),('trescientas sesenta y cuatro','364'),('trescientas sesenta y tres','363'),('trescientas sesenta y cinco','365'),('trescientas sesenta y seis','366'),('trescientos sesenta y cinco','365'),('trescientos sesenta y seis','366'),('doscientos cincuenta y tres','253'),('cincuenta y siete','57'),('noventa y nueve','99'),('veintitres','23'),('veintidos','22'),('veinte y tres','23'),('veinte y dos','22'),('cincuenta','50'),('dos','2'),('una','1'),('uno','1'),('tres','3')]
 for a,b in mapping:s=re.sub(r'\b'+a+r'\b',b,s)
 s=re.sub(r'\bcon voz\b','con vos',s);s=re.sub(r'\bque voz\b','que vos',s);return ' '.join(re.findall('[a-z0-9]+',s))

def exact_caption_words(p):
 expected=cap(p['spoken']).split();actual=p['words'];j=0;result=[]
 for token in expected:
  target=norm(token)
  matched=False
  for k in range(j+1,min(len(actual),j+7)+1):
   candidate=''.join(w['word'] for w in actual[j:k])
   got=norm(candidate)
   if target=='vos' and got=='voz':got='vos'
   if target=='ana' and got=='anna':got='ana'
   if got==target:
    result.append({'word':(' ' if result else '')+token,'start':actual[j]['start'],'end':actual[k-1]['end']});j=k;matched=True;break
  assert matched,(p['i'],token,j,[w['word']for w in actual[max(0,j-2):j+5]])
 assert j==len(actual),(p['i'],j,len(actual),actual[j:])
 return result

def st(t):
 ms=max(0,round(t*1000));h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);s,ms=divmod(ms,1000);return f'{h:02}:{m:02}:{s:02},{ms:03}'
def at(t):
 cs=max(0,round(t*100));h,cs=divmod(cs,360000);m,cs=divmod(cs,6000);s,cs=divmod(cs,100);return f'{h}:{m:02}:{s:02}.{cs:02}'
voice=decode(out/'narration.wav').reshape(-1);mask=np.load(out/'voice_mask.npy').astype(bool);assert len(voice)==len(mask)==N
mus=decode(out/'music_source.wav',2)
assert abs(len(mus)-N)<=2400
if len(mus)<N:mus=np.pad(mus,((0,N-len(mus)),(0,0)))
mus=mus[:N];vrms=np.sqrt(np.mean(voice[mask]**2));mrms=np.sqrt(np.mean(mus[mask]**2));gain=float(vrms/mrms)*10**(-23/20)
m=mus*gain;fi=round(.08*SR);fo=round(.4*SR);m[:fi]*=np.linspace(0,1,fi)[:,None];m[-fo:]*=np.linspace(1,0,fo)[:,None]
mix=np.repeat(voice[:,None],2,axis=1)+m;assert np.max(np.abs(mix))<.98
write(out/'mix.wav',mix);write(out/'music_mix.wav',m)
subs=[]
for p in T['segments']:
 i=p['i'];words=exact_caption_words(p);groups=[];g=[]
 for w in words:
  trial=g+[w];text=cap(''.join(z['word']for z in trial));dur=trial[-1]['end']-trial[0]['start']
  if g and (len(text)>36 or dur>2.7):groups.append(g);g=[w]
  else:g=trial
 if g:groups.append(g)
 for k,g in enumerate(groups):
  text=cap(''.join(w['word']for w in g));a=max(.12,g[0]['start']);b=max(a+.09,g[-1]['end']+.06)
  next_a=groups[k+1][0]['start'] if k+1<len(groups) else min(D,p['end']+.06)
  b=max(b,min(next_a,a+len(text)/20));b=min(b,next_a)
  y=445 if i in (6,7) or (i==8 and a<=p['start']+.52*(p['end']-p['start'])) else 333 if i in (8,9) else 355
  subs.append({'i':i,'start':a,'end':b,'text':text,'y':y})
for a,b in zip(subs,subs[1:]):
 if a['end']>b['start']:a['end']=b['start']-.01
assert all(0<s['start']<s['end']<=D for s in subs)
(out/'ES002_FINAL.srt').write_text('\n\n'.join(f"{i}\n{st(s['start'])} --> {st(s['end'])}\n{s['text']}"for i,s in enumerate(subs,1))+'\n')
ass='''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,43,&H00FFFFFF,&H00FFFFFF,&H10041018,&H80041018,-1,0,0,0,100,100,0,0,3,5,0,8,40,40,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
for s in subs:
 tex=s['text'].replace('{','(').replace('}',')')
 ass+=f"Dialogue: 0,{at(s['start'])},{at(s['end'])},Default,,0,0,0,,{{\\an8\\pos(540,{s['y']})}}{tex}\n"
(out/'ES002_FINAL.ass').write_text(ass)
qa={'cue_timing':[{'cue':p['i'],'start_s':p['start'],'end_s':p['end'],'expected':p['spoken'],'raw_transcript':p['raw_transcript'],'raw_sha256':p['raw_sha256']}for p in T['segments']],'subtitles':subs,'peak':float(np.max(np.abs(mix))),'voice_rms':float(vrms),'music_rms_active':float(np.sqrt(np.mean(m[mask]**2))),'voice_music_db':20*np.log10(float(vrms)/float(np.sqrt(np.mean(m[mask]**2)))),'frames':NFR,'duration':D,'subtitles_max_cps':max(len(s['text'])/(s['end']-s['start'])for s in subs),'audio_sample_rate':SR}
(out/'QA_mix.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2));print({k:v for k,v in qa.items()if k not in ('cue_timing','subtitles')})
