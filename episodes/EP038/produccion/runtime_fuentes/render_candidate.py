"""Render candidato, no publicar. Usa fuentes/visuales aprobados y tomas verificadas."""
from pathlib import Path
import os,sys,json,hashlib,wave,math,re,textwrap,subprocess,bisect
from functools import lru_cache
import numpy as np
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parent
WS=ROOT.parent.parent
SOURCE=Path(os.environ.get('INTELLECTA_EP038_SOURCE',str(ROOT.parent/'aes-final-approval/episodes/EP038/produccion')))
sys.path.insert(0,str(SOURCE))
import render
# Per-scene assignments approved; rebuilt timestamps follow actual selected speech.
cue_data=json.loads((ROOT/'selected_cues_final.json').read_text())
scenes=[x['scene'] for x in cue_data]
SR=24000;FPS=30;out=ROOT/'final_candidate';out.mkdir(exist_ok=True)
voice=[]
for i in range(1,len(cue_data)+1):
 d=ROOT/'selected-voice';p=d/f'voz_{i:02}.wav';m=json.loads((d/f'voz_{i:02}.json').read_text())
 assert hashlib.sha256(p.read_bytes()).hexdigest()==m['sha256']
 with wave.open(str(p),'rb') as f:
  assert (f.getnchannels(),f.getsampwidth(),f.getframerate())==(1,2,SR);x=np.frombuffer(f.readframes(f.getnframes()),dtype='<i2').astype(np.float32)/32768
 voice.append((cue_data[i-1]['text'],x,m['sha256']))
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
# Authorized recording already stored in the project Library; rotate after nine other tracks.
track=Path(os.environ.get('INTELLECTA_MUSIC_TRACK',str(ROOT/'Neon_Scott_Buckley.mp3')))
assert hashlib.sha256(track.read_bytes()).hexdigest()=='3d0cb0662c74a33df9683a5650a862b4d84599affc71ccd060028f816586ff59'
assert len(narr)/SR <= 120, 'duration exceeds available source excerpt'
data=subprocess.check_output(['ffmpeg','-v','error','-ss','135','-i',str(track),'-t',str(len(narr)/SR),'-ac','1','-ar',str(SR),'-f','f32le','-'])
music=np.frombuffer(data,dtype='<f4').copy();music=np.pad(music,(0,max(0,len(narr)-len(music))))[:len(narr)]
# Active window RMS difference 22 dB, separate stems, soft fade.
win=SR//10; mask=np.array([np.sqrt(np.mean(narr[j:j+win]**2))>.025 for j in range(0,len(narr)-win+1,win)])
indices=np.repeat(mask,win);indices=np.pad(indices,(0,len(narr)-len(indices)),constant_values=False)
ratio=np.sqrt(np.mean(narr[indices]**2))/np.sqrt(np.mean(music[indices]**2));music*=ratio/10**(22/20)
fade=min(SR//2,len(music)//2);music[:fade]*=np.linspace(0,1,fade);music[-fade:]*=np.linspace(1,0,fade)
mix=narr+music;gain=min(1,.80/np.max(abs(mix)));mix*=gain;music*=gain;narr*=gain
writewav(out/'narracion.wav',narr);writewav(out/'musica.wav',music);writewav(out/'mezcla.wav',mix)
report={'frame_count':cursor,'duration_s':cursor/FPS,'scene_groups':scenes,'music':'Neon - Scott Buckley','music_source_sections_s':[[135,135+len(narr)/SR]],'music_crossfade_s':0.,'active_ratio_dB':float(20*np.log10(np.sqrt(np.mean(narr[indices]**2))/np.sqrt(np.mean(music[indices]**2)))),'max_abs':float(np.max(abs(mix))),'segments':segments}
(out/'plan.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
# wrap subtitles with actual audible words, keeping approved brand safe area.
subs=[]; captions=[]
for p in segments:
 words=p['text'].split();f=render.f(40)
 def valid(line): return len(line)<=42 and f.getlength(line)<=830
 def wrap(words):
  full=' '.join(words)
  if valid(full):return [full]
  opts=[[' '.join(words[:j]),' '.join(words[j:])] for j in range(1,len(words))]
  opts=[ls for ls in opts if all(valid(l) for l in ls)]
  return min(opts,key=lambda ls:abs(len(ls[0])-len(ls[1]))) if opts else None
 one=wrap(words)
 if one:groups=[one]
 else:
  opts=[]
  for j in range(1,len(words)):
   a,b=wrap(words[:j]),wrap(words[j:])
   if not a or not b:continue
   balance=abs(len(' '.join(a))-len(' '.join(b)))
   last=words[j-1].lower().strip(',.¿?¡!:')
   penalty=40 if last in ('y','o','de','en','para','por','la','el','un','una','con','a') else 0
   bonus=14 if words[j-1].endswith(('.',':','?','!')) else 0
   opts.append((balance+penalty-bonus,[a,b]))
  assert opts,(p['cue'],p['text'])
  groups=min(opts,key=lambda x:x[0])[1]
 total=sum(len(' '.join(ls)) for ls in groups)
 timing=json.loads((ROOT/'qa_selected.json').read_text()).get(str(p['cue']),{}).get('words',[])
 expected_tokens=p['text'].split();spoken_words=[w for w in timing if w.get('word','').strip()]
 token_cursor=0
 offset=p['first_frame'];elapsed=0
 for i,ls in enumerate(groups):
  elapsed+=len(' '.join(ls))
  token_cursor+=len(' '.join(ls).split())
  end=p['last_frame_exclusive'] if i==len(groups)-1 else p['first_frame']+round((p['last_frame_exclusive']-p['first_frame'])*elapsed/total)
  if i!=len(groups)-1 and len(spoken_words)==len(expected_tokens) and token_cursor<len(spoken_words):
   end=round((p['voice_start_s']+spoken_words[token_cursor]['start'])*FPS)
   end=max(offset+1,min(p['last_frame_exclusive']-1,end))
  assert end>offset
  captions.append({'first_frame':offset,'last_frame_exclusive':end,'lines':ls,'cue':p['cue']})
  subs.append(f"{len(captions)}\n{mark(round(offset/FPS*1000))} --> {mark(round(end/FPS*1000))}\n"+'\n'.join(ls))
  offset=end
report['captions']=captions
(out/'plan.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
(out/'subtitulos.srt').write_text('\n\n'.join(subs)+'\n')
# Keep approved scene layout and animation; only replace provisional subtitle box.
bounds={s:(min(p['first_frame'] for p in segments if p['scene']==s),max(p['last_frame_exclusive'] for p in segments if p['scene']==s)) for s in set(scenes)}
static={}
prev_scene=None; prev_step=None; prev_base=None; prev_comp_key=None; prev_comp=None
starts=[p['first_frame'] for p in segments]
caption_starts=[p['first_frame'] for p in captions]
c=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size','1080x1920','-framerate',str(FPS),'-i','-','-i',str(out/'mezcla.wav'),'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-threads','4','-c:a','aac','-b:a','128k','-ar','48000','-movflags','+faststart','-shortest',str(out/'EP038_CANDIDATO_FINAL.mp4')],stdin=subprocess.PIPE)
try:
 for j in range(cursor):
  k=bisect.bisect_right(starts,j)-1;m=segments[k];s=m['scene'];a,b=bounds[s];u=(j-a)/max(1,b-a-1)
  steps=90 if s==2 else (4 if s in (5,6) else 16)
  step=steps if j==b-1 else min(steps-1,int(u*steps))
  if s!=prev_scene or step!=prev_step or j==b-1:
   prev_base=render.frame(s,step/steps);prev_scene=s;prev_step=step
  cap_idx=bisect.bisect_right(caption_starts,j)-1
  key=(s,step,cap_idx)
  if key!=prev_comp_key:
   frame=prev_base.copy()
   d=ImageDraw.Draw(frame);d.rounded_rectangle((70,1508,950,1705),27,fill='#061623',outline=render.GRID,width=2)
   lines=captions[cap_idx]['lines']
   for ii,line in enumerate(lines):render.center(d,1545+24*(2-len(lines))+ii*53,line,40,render.WHITE)
   if s==10:
    d.rectangle((70,1710,950,1803),fill=render.BG)
    render.center(d,1717,'Neon — Scott Buckley (scottbuckley.com.au/library/neon/)',22,render.MUTED)
    render.center(d,1751,'CC BY 4.0 · creativecommons.org/licenses/by/4.0/',23,render.MUTED)
    render.center(d,1782,'Recorte y mezcla de pista autorizada',23,render.MUTED)
   prev_comp=frame;prev_comp_key=key
   pix=frame.tobytes()
  if j in (a,(a+b)//2,b-1):prev_comp.save(out/f'frame_{s:02}_{j:04}.png')
  c.stdin.write(pix)
  if j%300==0:print('render',j,cursor,flush=True)
finally:c.stdin.close()
if c.wait()!=0:raise RuntimeError('ffmpeg failed')
print(json.dumps({k:v for k,v in report.items() if k!='segments'},ensure_ascii=False),flush=True)
