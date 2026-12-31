import pathlib,subprocess as sp,hashlib,json,math,wave,numpy as np
from PIL import Image,ImageDraw,ImageFont
P=pathlib.Path(__file__).resolve().parent;S=json.loads((P/'schedule.json').read_text());rate=48000;n=S['frames']*2000;dur=n/rate
sha=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
visual=P/'ES001_V7_MANIM_VISUAL.mp4'
def pcm(path,ch=1):return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(path),'-ar',str(rate),'-ac',str(ch),'-f','f32le','-']),'<f4').copy().reshape(-1,ch)
def wav(p,x):
 with wave.open(str(p),'wb')as w:w.setnchannels(x.shape[1]);w.setsampwidth(2);w.setframerate(rate);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
def stamp(x,ass=False):
 if ass:
  n=round(x*100);h,n=divmod(n,360000);m,n=divmod(n,6000);s,cs=divmod(n,100);return f'{h}:{m:02}:{s:02}.{cs:02}'
 n=round(x*1000);h,n=divmod(n,3600000);m,n=divmod(n,60000);s,ms=divmod(n,1000);return f'{h:02}:{m:02}:{s:02},{ms:03}'
probe=json.loads(sp.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',str(visual)]))['streams'];v=next(x for x in probe if x['codec_type']=='video');vf=int(v['nb_read_frames']);assert v['avg_frame_rate']=='24/1';factor=S['frames']/vf
assert .97<factor<1.03,(vf,S['frames'])
voice=pcm(P/'narracion_continua.wav')[:,0];music=pcm(P/'music_v7.wav',2);assert len(voice)==len(music)==n
active=abs(voice)>.008;vrms=np.sqrt(np.mean(voice[active]**2));mrms=np.sqrt(np.mean(music**2));music*=vrms/mrms*10**(-24/20)
# Gentle additional duck around the re-recorded block 8 only, no voice alteration.
gain=np.ones(len(voice),np.float32);b=S["blocks"][7];a=max(0,round((b["voice_start"]-.12)*rate));z=min(len(gain),round((b["voice_end"]+.12)*rate));k=round(.15*rate);g=10**(-8/20);gain[a:z]=g
if a>k:gain[a-k:a]=np.linspace(1,g,k)
if z+k<len(gain):gain[z:z+k]=np.linspace(g,1,k)
mix=np.stack([voice,voice],axis=1)+music*gain[:,None]
if abs(mix).max()>.87:mix*=.87/abs(mix).max()
wav(P/'mezcla_v7.wav',mix)
bands={1:1695,2:1695,3:625,4:625,5:1710,6:500,7:500,8:500,9:525}
srt=[];ass=[]
for i,c in enumerate(S['cues'],1):
 t=c['text'];y=bands[c['block']];srt.append(f"{i}\n{stamp(c['start'])} --> {stamp(c['end'])}\n{t}\n")
 ass.append(f"Dialogue: 0,{stamp(c['start'],True)},{stamp(c['end'],True)},Sub,,0,0,0,,{{\\an5\\pos(540,{y})}}{t}")
(P/'subtitulos.srt').write_text('\n'.join(srt));(P/'subtitulos.ass').write_text("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,DejaVu Sans,43,&H00FAF8F5,&H00FAF8F5,&H00071A28,&H00071A28,-1,0,0,0,100,100,0,0,3,5,0,5,44,44,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""+'\n'.join(ass)+'\n')
master=P/'ES001_V7_MASTER_NARRATIVO.mp4';fl=f"setpts={factor:.12f}*PTS,fps=24,scale=1080:1920:flags=lanczos,ass={P/'subtitulos.ass'},tpad=stop_mode=clone:stop_duration=0.1,trim=duration={dur:.12f}"
sp.run(['ffmpeg','-y','-v','error','-threads','2','-i',str(visual),'-i',str(P/'preflight_r2.m4a'),'-vf',fl,'-frames:v',str(S['frames']),'-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p','-threads','3','-c:a','copy','-movflags','+faststart',str(master)],check=True)
sp.run(['ffmpeg','-v','error','-y','-i',str(master),'-frames:v','1',str(P/'ES001_PORTADA_FRAME0.png')],check=True)
m=json.loads(sp.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',str(master)]))['streams'];vv=next(x for x in m if x['codec_type']=='video');au=next(x for x in m if x['codec_type']=='audio')
assert (vv['width'],vv['height'],vv['avg_frame_rate'],int(vv['nb_read_frames']))==(1080,1920,'24/1',S['frames']) and au['codec_name']=='aac'
sp.run(['ffmpeg','-v','error','-i',str(master),'-f','null','-'],check=True)
decoded=pcm(master,2);w=min(len(decoded),len(mix));corr=float(np.corrcoef(decoded[:w].ravel(),mix[:w].ravel())[0,1]);peak=float(abs(decoded).max());assert corr>.99 and peak<.98
cover=sp.check_output(['ffmpeg','-v','error','-i',str(master),'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-']);assert cover==Image.open(P/'ES001_PORTADA_FRAME0.png').convert('RGB').tobytes()
times=[0]+[(c['start']+c['end'])/2 for c in S['cues']]+[min(dur-.1,b['end']-.08)for b in S['blocks']];times=sorted(set(times))
sheet=Image.new('RGB',(216*5,404*math.ceil(len(times)/5)),'#071324');draw=ImageDraw.Draw(sheet)
for i,t in enumerate(times):
 b=sp.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(master),'-frames:v','1','-vf','scale=216:384','-f','rawvideo','-pix_fmt','rgb24','-'])
 if len(b)!=216*384*3:continue
 x=i%5*216;y=i//5*404;sheet.paste(Image.frombytes('RGB',(216,384),b),(x,y));draw.text((x+5,y+385),f'{t:.2f}s',fill='white')
sheet.save(P/'contact_sheet_v7.jpg',quality=94)
out={'status':'PENDING visual inspection and final decoded ASR','sha256':sha(master),'duration':dur,'frames':S['frames'],'fps':24,'resolution':'1080×1920 from 540×960 native','narration_words':S['word_count'],'speech_duration':S['speech_duration'],'visual_frames_before_frame_alignment':vf,'visual_global_alignment_factor':factor,'decoded_audio_correlation':corr,'decoded_peak':peak,'caption_cues':S['cues'],'max_chars_per_s':max(c['cps']for c in S['cues']),'cover_sha256':sha(P/'ES001_PORTADA_FRAME0.png'),'sample_times':times,'music':json.loads((P/'QA_MUSIC_V7.json').read_text())}
(P/'QA_MASTER_V7.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print({k:out[k] for k in ['sha256','duration','frames','visual_global_alignment_factor','decoded_audio_correlation','decoded_peak','max_chars_per_s']})
