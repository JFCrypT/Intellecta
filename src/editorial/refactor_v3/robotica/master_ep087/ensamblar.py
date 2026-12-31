import json, subprocess as sp, pathlib,hashlib,math,wave
import numpy as np
from PIL import ImageFont
O=pathlib.Path(__file__).resolve().parent; rate=48000
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',42)
def pcm(path,tempo=1):
 cmd=['ffmpeg','-v','error','-i',str(path)]
 if abs(tempo-1)>1e-10:cmd+=['-af',f'atempo={tempo:.9f}']
 return np.frombuffer(sp.check_output(cmd+['-ar',str(rate),'-ac','1','-f','f32le','-']),np.float32).copy()
def write_wav(path,x):
 with wave.open(str(path),'wb') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(rate);f.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
def timestamp(x,ass=False):
 if ass:
  n=round(x*100);h,n=divmod(n,360000);m,n=divmod(n,6000);s,cs=divmod(n,100);return f'{h}:{m:02}:{s:02}.{cs:02}'
 n=round(x*1000);h,n=divmod(n,3600000);m,n=divmod(n,60000);s,ms=divmod(n,1000);return f'{h:02}:{m:02}:{s:02},{ms:03}'
def chunks(words):
 result=[]; current=[]
 for w in words:
  t=' '.join(k['word'].strip() for k in current+[w])
  if current and (len(t)>43 or font.getlength(t)>960 or w['end']-current[0]['start']>3.2):
   result.append(current);current=[]
  current.append(w)
  if len(t)>22 and w['word'].strip().endswith(('.', '?','!',';')):result.append(current);current=[]
 if current:result.append(current)
 if len(result)>=2 and len(result[-1])==1 and len(result[-2])>=4:
  result[-1]=result[-2][-2:]+result[-1];result[-2]=result[-2][:-2]
 return result
q=json.loads((O/'QA_VISUAL_NATIVE.json').read_text());assert q['status']=='PASS'
mq=json.loads((O/'QA_MUSIC_SOURCE.json').read_text());assert mq['status'].startswith('PASS')
marks=q['native_marks'];n=round(marks[-1]*rate);ap=json.loads((O/'voice_approval.json').read_text());assert len(ap)==6
narration=np.zeros(n,np.float32);cues=[];details=[]
for i,a in enumerate(ap):
 p=O/'voice'/a.get('take',f'voz_{i+1:02}.wav');j=json.loads(p.with_suffix('.json').read_text());assert a['sha256']==j['sha256']==sha(p) and a['pass'] and j['fin_token']
 words=a.get('words',j['words']);assert words
 t0,t1=marks[i:i+2];start=t0+.20;available=t1-start-.16;raw=pcm(p);tempo=max(1,len(raw)/rate/available)
 assert tempo<=1.15,(i+1,tempo)
 x=pcm(p,tempo);assert len(x)/rate<=available+.04
 x=x[:int(available*rate)];x=x*.125/max(np.sqrt(np.mean(x*x)),.0001)
 if abs(x).max()>.8:x*=.8/abs(x).max()
 ii=int(start*rate);narration[ii:ii+len(x)]=x
 ends=[[5,9,12],[3,6,10,15],[5,9,15],[5,8,12,17],[3,7,12],[2,7,9,13]][i]
 groups=[words[a:b] for a,b in zip([0]+ends[:-1],ends)]
 for k,g in enumerate(groups):
  s=max(start,start+g[0]['start']/tempo-.03)
  e=min(t1-.08,start+g[-1]['end']/tempo+.30)
  if k+1<len(groups):e=min(e,start+groups[k+1][0]['start']/tempo-.045)
  txt=' '.join(w['word'].strip() for w in g)
  if k==0 and txt:txt=txt[0].upper()+txt[1:]
  assert e>s and font.getlength(txt)<1000,(i,txt,s,e)
  cues.append({'start':s,'end':e,'text':txt,'y':q['caption_bands'][i]['y_center'],'chars_per_s':len(txt)/(e-s)})
 details.append({'scene':i+1,'tempo':tempo,'start':start,'end':start+len(x)/rate,'sha256':sha(p),'transcript':a.get('transcription',j['transcription'])})
assert all(a['end']<=b['start']+.005 for a,b in zip(cues,cues[1:]))
music=pcm(O/'music_unmixed.wav')[:n];assert len(music)==n
active=np.abs(narration)>.006;v=float(np.sqrt(np.mean(narration[active]**2)));m=float(np.sqrt(np.mean(music**2)));music*=v/m*10**(-24/20)
# Local instrumental remains throughout; lower it by 10 dB only during last scientific statement.
# Fade smoothly, no voice waveform change.
env=np.ones(n,np.float32); i0=int(37.30*rate); i1=int(37.50*rate); j0=int(43.55*rate); j1=min(n,int(43.82*rate))
gain=10**(-10/20);env[i0:i1]=np.linspace(1,gain,i1-i0);env[i1:j0]=gain;env[j0:j1]=np.linspace(gain,1,j1-j0);music*=env
mix=narration+music
if abs(mix).max()>.85:mix*=.85/abs(mix).max()
write_wav(O/'narracion_final.wav',narration);write_wav(O/'mezcla.wav',mix)
srt=[];ass=[]
for i,c in enumerate(cues,1):
 srt.append(f"{i}\n{timestamp(c['start'])} --> {timestamp(c['end'])}\n{c['text']}\n")
 ass.append(f"Dialogue: 0,{timestamp(c['start'],True)},{timestamp(c['end'],True)},Sub,,0,0,0,,{{\\an5\\pos(540,{c['y']})}}{c['text']}")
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
master=O/'EP087_V3_MASTER.mp4'; visual=O/'EP087_V3_VISUAL.mp4'
sp.run(['ffmpeg','-y','-v','error','-threads','2','-i',str(visual),'-i',str(O/'mezcla.wav'),'-vf',f"ass={O/'subtitulos.ass'}",'-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-threads','3','-c:a','aac','-b:a','160k','-ar','48000','-movflags','+faststart',str(master)],check=True)
sp.run(['ffmpeg','-v','error','-i',str(master),'-f','null','-'],check=True)
cover=O/'EP087_PORTADA_FRAME0.png';sp.run(['ffmpeg','-y','-v','error','-i',str(master),'-frames:v','1',str(cover)],check=True)
probe=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,codec_type,width,height,r_frame_rate,nb_frames,duration,sample_rate','-show_entries','format=duration,size','-of','json',str(master)]));video,audio=probe['streams'];assert video['codec_name']=='h264' and audio['codec_name']=='aac' and int(video['nb_frames'])==1319
raw=pcm(master)[:n];corr=float(np.corrcoef(raw,mix[:len(raw)])[0,1]);assert corr>.99
out={'status':'PENDING_DECODED_AAC_ASR_AND_VISUAL_QA','master_sha256':sha(master),'cover_sha256':sha(cover),'cover_from_frame_zero':True,'probe':probe,'decoded_all_frames':True,'aac_mix_correlation':corr,'aac_peak':float(abs(raw).max()),'speech_rms_dbfs':20*math.log10(v),'music_rms_dbfs':20*math.log10(np.sqrt(np.mean(music*music))),'voice_cues':details,'subtitles':cues}
(O/'QA_FINAL_PRELIM.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(json.dumps(out,ensure_ascii=False,indent=2))
