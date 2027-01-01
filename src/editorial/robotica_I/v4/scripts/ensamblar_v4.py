"""Assemble exact reviewed voice and Manim source at 30 fps.
No tempo changes to the narrator. Re-time each visual scene to fit natural narration.
Existing authorized CC0 stem only, crossfade a short reprise if longer, not a new composition.
Requires VOICE_APPROVED.json with explicit per-take ASR/semantic verification.
"""
import json, pathlib, wave, subprocess as sp, hashlib, math, sys
import numpy as np
from PIL import ImageFont
P=pathlib.Path(__file__).resolve().parent.parent
RATE=48000;FPS=30
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',42)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def pcm(p):return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(p),'-ar',str(RATE),'-ac','1','-f','f32le','-']),np.float32).copy()
def wav(p,x):
 with wave.open(str(p),'wb') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(RATE);f.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
def ass_ts(x):
 n=round(x*100);h,n=divmod(n,360000);m,n=divmod(n,6000);s,n=divmod(n,100);return f'{h}:{m:02}:{s:02}.{n:02}'
def srt_ts(x):
 n=round(x*1000);h,n=divmod(n,3600000);m,n=divmod(n,60000);s,n=divmod(n,1000);return f'{h:02}:{m:02}:{s:02},{n:03}'
def groups(ws):
 res=[];g=[]
 for w in ws:
  line=' '.join(x['word'].strip() for x in g+[w])
  if g and (len(line)>43 or font.getlength(line)>950 or w['end']-g[0]['start']>3.2):res.append(g);g=[]
  g.append(w)
  if len(line)>22 and w['word'].strip().endswith(('.', '?','!',';')):res.append(g);g=[]
 if g:res.append(g)
 return res
def run(cmd):sp.run(cmd,check=True)
visuals={
'EP085':P/'outputs/085/videos/EP085_v3/1920p30/EP085V4.mp4',
'EP086':P/'outputs/final/086/videos/ep086/1920p30/EP086V4.mp4',
'EP087':P/'outputs/final/087/videos/jacobiano/1920p30/JacobianoV4.mp4'}
for ep,v in visuals.items():
 if len(sys.argv)>1 and ep not in sys.argv[1:]:continue
 out=P/'masters'/ep;out.mkdir(parents=True,exist_ok=True)
 approval=json.loads((P/'voz'/ep/'VOICE_APPROVED.json').read_text())
 assert len(approval)==6
 qc=json.loads((P.parent/ep/'QA_VISUAL_NATIVE.json').read_text());marks=qc['native_marks']
 probe=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(v)]));assert int(probe['streams'][0]['nb_frames'])==round(marks[-1]*FPS)
 cuts=[];cues=[];t0=0.;parts=[]
 for i,a in enumerate(approval):
  q=P/'voz'/ep/a['take'];info=json.loads(q.with_suffix('.json').read_text())
  assert info['sha256']==sha(q)==a['sha256'] and info['fin_token'] and a['pass'] and info['words']
  raw=pcm(q);dur=len(raw)/RATE
  old=round((marks[i+1]-marks[i])*FPS)
  new=max(old,math.ceil((dur+.38)*FPS));dt=new/FPS
  # At most natural timing stretch: animation is not cut if the phrasing takes longer.
  factor=new/old
  part=out/f'scene_{i+1}.mp4'
  run(['ffmpeg','-v','error','-y','-ss',str(marks[i]),'-i',str(v),'-an','-vf',f'trim=end_frame={old},setpts={factor:.8f}*PTS,fps={FPS},tpad=stop_mode=clone:stop_duration=0.2', '-frames:v',str(new),'-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p','-threads','3',str(part)])
  check=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(part)]))
  assert int(check['streams'][0]['nb_frames'])==new, (ep,i,check['streams'][0]['nb_frames'],new)
  parts.append(part);sil=np.zeros(round(dt*RATE),np.float32)
  x=raw*.125/max(np.sqrt(np.mean(raw*raw)),.0001)
  if abs(x).max()>.8:x*=.8/abs(x).max()
  off=round(.14*RATE); assert off+len(x)<=len(sil);sil[off:off+len(x)]=x
  cuts.append(sil);gg=groups(info['words'])
  for k,g in enumerate(gg):
   s=t0+.14+max(0,g[0]['start']-.025)
   e=t0+.14+min(dur+.12,g[-1]['end']+.23)
   if k+1<len(gg):e=min(e,t0+.14+gg[k+1][0]['start']-.035)
   if e<=s:continue
   txt=' '.join(w['word'].strip() for w in g)
   cues.append(dict(start=s,end=e,text=txt,y=(1660 if ep=='EP085' and i==4 else qc['caption_bands'][i]['y_center'])))
  print(ep,i+1,'voice',dur,'visual',dt,'stretch',factor,flush=True)
  t0+=dt
 narration=np.concatenate(cuts)
 source=P/'source_assets'/ep/'music_unmixed.wav';music=pcm(source);old_music_len=len(music)
 if len(music)<len(narration):
  fade=min(int(.5*RATE),len(music)//4)
  while len(music)<len(narration):
   rep=pcm(source)
   cross=music[-fade:]*np.linspace(1,0,fade)+rep[:fade]*np.linspace(0,1,fade)
   music=np.concatenate((music[:-fade],cross,rep[fade:]))
 music=music[:len(narration)].copy();fo=min(len(music),int(.6*RATE));music[-fo:]*=np.linspace(1,0,fo)
 original_v=np.sqrt(np.mean(narration[narration!=0]**2)); music*=original_v/max(np.sqrt(np.mean(music*music)),1e-8)*10**(-22/20)
 mix=narration+music
 if abs(mix).max()>.9:mix*=.9/abs(mix).max()
 wav(out/'narracion.wav',narration);wav(out/'mezcla.wav',mix)
 # Cues based on recognized words, approved takes only.
 ass="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,DejaVu Sans,42,&H00FAF8F5,&H00FAF8F5,&H00071A28,&H00071A28,-1,0,0,0,100,100,0,0,3,5,0,5,44,44,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
 for c in cues:ass+=f"Dialogue: 0,{ass_ts(c['start'])},{ass_ts(c['end'])},Sub,,0,0,0,,{{\\an5\\pos(540,{c['y']})}}{c['text']}\n"
 (out/'subtitulos.ass').write_text(ass)
 (out/'subtitulos.srt').write_text('\n'.join(f"{i}\n{srt_ts(c['start'])} --> {srt_ts(c['end'])}\n{c['text']}\n" for i,c in enumerate(cues,1)))
 (out/'concat.txt').write_text('\n'.join("file '"+str(p)+"'" for p in parts))
 run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(out/'concat.txt'),'-c:v','copy',str(out/'visual.mp4')])
 master=out/f'{ep}_V4_MASTER.mp4'
 run(['ffmpeg','-v','error','-y','-i',str(out/'visual.mp4'),'-i',str(out/'mezcla.wav'),'-vf','ass='+str(out/'subtitulos.ass'),'-c:v','libx264','-preset','medium','-crf','18','-c:a','aac','-b:a','192k','-pix_fmt','yuv420p','-movflags','+faststart','-threads','3','-shortest',str(master)])
 cover=out/f'{ep}_V4_PORTADA.png'
 run(['ffmpeg','-v','error','-y','-i',str(master),'-frames:v','1',str(cover)])
 run(['ffmpeg','-v','error','-i',str(master),'-f','null','-'])
 mprobe=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(master)]))
 record=dict(status="PENDING_FINAL_AAC_ASR_AND_VISUAL_QA",master_sha256=sha(master),cover_sha256=sha(cover),cover_frame0=True,probe=mprobe,narrator_speed=1,music_existing_stem_sha256=sha(source),music_reprise_s=max(0,(len(narration)-old_music_len)/RATE),voice=approval,cues=cues)
 (out/'QA_PRELIM.json').write_text(json.dumps(record,ensure_ascii=False,indent=2))
 print('MASTER_CANDIDATE',ep,t0,record['master_sha256'],flush=True)
