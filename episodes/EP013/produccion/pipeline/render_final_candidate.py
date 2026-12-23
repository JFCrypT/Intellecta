"""Render candidato, no publicar. Usa fuentes/visuales aprobados y tomas verificadas."""
from pathlib import Path
import os,sys,json,hashlib,wave,math,re,textwrap,subprocess,bisect
from functools import lru_cache
import numpy as np
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parent
WS=ROOT.parent.parent
SOURCE=Path(os.environ.get('INTELLECTA_EP013_SOURCE',str(ROOT.parent.parent/'produccion')))
sys.path.insert(0,str(SOURCE))
import render
render.font=lru_cache(maxsize=64)(render.font)
# Cache only deterministic components of approved source, preserve pixels.
_original_base=render.base
@lru_cache(maxsize=9)
def _base_cached(i,title,kicker,subtitle):
 return _original_base(i,list(title),kicker,list(subtitle))[0]
def _base(i,title,kicker,subtitle):
 im=_base_cached(i,tuple(title),kicker,tuple(subtitle)).copy()
 return im,ImageDraw.Draw(im)
render.base=_base
@lru_cache(maxsize=32)
def _equation(formula,dpi):
 buf=render.BytesIO();render.math_to_image(formula,buf,dpi=dpi,format='png',color='black',prop=render.FontProperties(size=29))
 a=np.asarray(Image.open(buf).convert('RGB'));alpha=255-a[:,:,0]
 rgba=np.zeros((*alpha.shape,4),dtype=np.uint8);rgba[:,:,:3]=(245,242,233);rgba[:,:,3]=alpha
 b=Image.fromarray(rgba,'RGBA')
 if b.width>810:b=b.resize((810,round(b.height*810/b.width)),Image.Resampling.LANCZOS)
 return b
def _eq(im,y,formula,dpi=210):
 b=_equation(formula,dpi);im.paste(b,(510-b.width//2,y),b)
render.eq=_eq
# Per-scene assignments approved; rebuilt timestamps follow actual selected speech.
cue_data=json.loads((ROOT/'cues_selected.json').read_text())
scenes=[x['scene'] for x in cue_data]
SR=24000;FPS=30;out=ROOT/'final_candidate';out.mkdir(exist_ok=True)
voice=[]
for i in range(1,len(cue_data)+1):
 d=ROOT/'voice-cues';p=d/f'voz_{i:02}.wav';m=json.loads((d/f'voz_{i:02}.json').read_text())
 assert hashlib.sha256(p.read_bytes()).hexdigest()==m['sha256']
 with wave.open(str(p),'rb') as f:
  assert (f.getnchannels(),f.getsampwidth(),f.getframerate())==(1,2,SR);x=np.frombuffer(f.readframes(f.getnframes()),dtype='<i2').astype(np.float32)/32768
 voice.append((m['texto'],x,m['sha256']))
def writewav(p,x):
 with wave.open(str(p),'wb') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
def mark(ms):
 h,r=divmod(ms,3600000);m,r=divmod(r,60000);s,ms=divmod(r,1000);return f'{h:02}:{m:02}:{s:02},{ms:03}'
parts=[];segments=[];cursor=0
for k,(txt,x,sha) in enumerate(voice):
 rms=np.sqrt(np.mean(x*x));peak=np.max(abs(x));x=x*min(.115/rms,.82/peak)
 # Keep modest pauses within sentences; no cut in original word signals.
 before=round(.06*SR); after=round((.10 if k<len(scenes)-1 and scenes[k]==scenes[k+1] else .22)*SR)
 frames=max(math.ceil((before+len(x)+after)/(SR/FPS)),math.ceil(len(txt)*FPS/18.9))
 chunk=np.zeros(frames*(SR//FPS),np.float32);chunk[before:before+len(x)]=x
 parts.append(chunk);segments.append({'cue':k+1,'scene':scenes[k],'first_frame':cursor,'last_frame_exclusive':cursor+frames,'voice_start_s':cursor/FPS+before/SR,'voice_end_s':cursor/FPS+(before+len(x))/SR,'text':txt,'sha256':sha});cursor+=frames
narr=np.concatenate(parts);writewav(out/'narracion.wav',narr)
# Musical candidate already verified from authorized composer, no repeat.
track=Path(os.environ.get('INTELLECTA_MUSIC_TRACK',str(ROOT/'music/Brain_Dance.mp3')))
assert hashlib.sha256(track.read_bytes()).hexdigest()=='59daa6423c9d61238dd9c31f7139606267238b6e448dc42e12e0d6d77d663b8e'
data=subprocess.check_output(['ffmpeg','-v','error','-ss','16','-i',str(track),'-t',str(len(narr)/SR),'-vn','-ac','1','-ar',str(SR),'-f','f32le','-'])
music=np.frombuffer(data,dtype='<f4').copy();music=np.pad(music,(0,max(0,len(narr)-len(music))))[:len(narr)]
# Active window RMS difference 22 dB, separate stems, soft fade.
win=SR//10; mask=np.array([np.sqrt(np.mean(narr[j:j+win]**2))>.025 for j in range(0,len(narr)-win+1,win)])
indices=np.repeat(mask,win);indices=np.pad(indices,(0,len(narr)-len(indices)),constant_values=False)
ratio=np.sqrt(np.mean(narr[indices]**2))/np.sqrt(np.mean(music[indices]**2));music*=ratio/10**(22/20)
fade=min(SR//2,len(music)//2);music[:fade]*=np.linspace(0,1,fade);music[-fade:]*=np.linspace(1,0,fade)
mix=narr+music;gain=min(1,.80/np.max(abs(mix)));mix*=gain;music*=gain;narr*=gain
writewav(out/'narracion.wav',narr);writewav(out/'musica.wav',music);writewav(out/'mezcla.wav',mix)
report={'frame_count':cursor,'duration_s':cursor/FPS,'scene_groups':scenes,'music':'Brain Dance - Kevin MacLeod','music_offset_s':16,'active_ratio_dB':float(20*np.log10(np.sqrt(np.mean(narr[indices]**2))/np.sqrt(np.mean(music[indices]**2)))),'max_abs':float(np.max(abs(mix))),'segments':segments}
(out/'plan.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
# wrap subtitles with actual audible words, keeping approved brand safe area.
subs=[]
for p in segments:
 words=p['text'].split();f=render.font(42);cand=[[p['text']]]+[[' '.join(words[:j]),' '.join(words[j:])] for j in range(1,len(words))];valid=[ls for ls in cand if max(f.getlength(x) for x in ls)<=830 and max(map(len,ls))<=42];assert valid,(p['cue'],p['text']);lines=min(valid,key=lambda ls:(len(ls),max(f.getlength(x) for x in ls)-min(f.getlength(x) for x in ls)))
 p['lines']=lines;subs.append(f"{p['cue']}\n{mark(round(p['first_frame']/FPS*1000))} --> {mark(round(p['last_frame_exclusive']/FPS*1000))}\n"+'\n'.join(lines))
(out/'plan.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
(out/'subtitulos.srt').write_text('\n\n'.join(subs)+'\n')
# Keep approved scene layout and animation; only replace provisional subtitle box.
bounds={s:(min(p['first_frame'] for p in segments if p['scene']==s),max(p['last_frame_exclusive'] for p in segments if p['scene']==s)) for s in set(scenes)}
static={}
prev_scene=None; prev_step=None; prev_base=None
starts=[p['first_frame'] for p in segments]
c=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size','1080x1920','-framerate',str(FPS),'-i','-','-i',str(out/'mezcla.wav'),'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-threads','4','-c:a','aac','-b:a','128k','-ar','48000','-movflags','+faststart','-shortest',str(out/'EP013_CANDIDATO_FINAL.mp4')],stdin=subprocess.PIPE)
try:
 for j in range(cursor):
  k=bisect.bisect_right(starts,j)-1;m=segments[k];s=m['scene'];a,b=bounds[s];u=(j-a)/max(1,b-a-1)
  step=(j-a)//2
  if s!=prev_scene or step!=prev_step or j==b-1:
   prev_base=render.frame(s,u);prev_scene=s;prev_step=step
  frame=prev_base.copy()
  d=ImageDraw.Draw(frame);d.rounded_rectangle((70,1508,950,1705),27,fill='#061623',outline=render.GRID,width=2)
  lines=m['lines'];render.multiline(d,1545+24*(2-len(lines)),lines,42,render.WHITE,False,11)
  if s==9:
   d.rectangle((70,1710,950,1803),fill=render.BG)
   render.center(d,1717,'Brain Dance — Kevin MacLeod (incompetech.com)',25,render.MUTED)
   render.center(d,1751,'CC BY 4.0 · creativecommons.org/licenses/by/4.0/',23,render.MUTED)
   render.center(d,1782,'Fragmento adaptado a la narración',23,render.MUTED)
  if j in (a,(a+b)//2,b-1):frame.save(out/f'frame_{s:02}_{j:04}.png')
  c.stdin.write(frame.tobytes())
  if j%300==0:print('render',j,cursor,flush=True)
finally:c.stdin.close()
if c.wait()!=0:raise RuntimeError('ffmpeg failed')
print(json.dumps({k:v for k,v in report.items() if k!='segments'},ensure_ascii=False),flush=True)
