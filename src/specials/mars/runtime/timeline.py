"""Build deterministic frame-aligned voice and readable ASS/SRT from accepted takes."""
import json,math,subprocess,wave,textwrap,sys
from pathlib import Path
import numpy as np
root=Path(__file__).parent.parent; out=root/'final'; rows=json.loads((root/'guion.json').read_text()); fps=30; fs=48000; spf=fs//fps
def wav(path):
 return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-ac','1','-ar',str(fs),'-f','f32le','-']),dtype='<f4').copy()
def ts(sec,ass=False):
 if ass:
  n=round(sec*100);return f'{n//360000}:{n//6000%60:02}:{n//100%60:02}.{n%100:02}'
 n=round(sec*1000);return f'{n//3600000:02}:{n//60000%60:02}:{n//1000%60:02},{n%1000:03}'
def chunks(text,maxlen=76):
 words=text.split(); parts=[]; curr=[]
 for w in words:
  if curr and len(' '.join(curr+[w]))>maxlen:parts.append(' '.join(curr));curr=[]
  curr.append(w)
 if curr:parts.append(' '.join(curr))
 return parts
timeline=[];voice=[];cursor=0;subs=[]
for i,r in enumerate(rows,1):
 p=out/'voice'/f'voz_{i:02d}.wav'; x=wav(p);assert np.isfinite(x).all()
 active=x[np.abs(x)>max(.006,np.max(abs(x))*.03)]
 rms=np.sqrt(np.mean(active**2)); scale=min(10**(-19/20)/rms,.85/max(abs(x)));x=x*scale
 sec=len(x)/fs
 # at least 0.17 seconds of breathing room; a maximum 18.5 characters/s, with 2-line subtitle chunks.
 nframes=math.ceil(max(sec+.22,len(r['visible'])/18.3+.10)*fps)
 start=cursor/fps;end=(cursor+nframes)/fps
 pcm=np.zeros(nframes*spf,np.float32); assert len(x)<len(pcm);pcm[:len(x)]=x;voice.append(pcm)
 timeline.append({'cue':i,'scene':r['scene'],'start':start,'end':end,'audio_duration_s':sec,'frames':nframes,'voice_gain_db':20*math.log10(scale),'spoken':r['spoken'],'visible':r['visible']})
 parts=chunks(r['visible']); n=sum(map(len,parts));pos=start
 for j,t in enumerate(parts):
  finish=end if j==len(parts)-1 else pos+(end-start)*len(t)/n
  wrapped='\\N'.join(textwrap.wrap(t,width=40,break_long_words=False,break_on_hyphens=False));subs.append((pos,finish,wrapped));pos=finish
 cursor+=nframes
pcm=np.concatenate(voice);assert len(pcm)==cursor*spf
with wave.open(str(out/'narracion.wav'),'wb')as f:
 f.setnchannels(1);f.setsampwidth(2);f.setframerate(fs);f.writeframes((pcm*32767).astype('<i2').tobytes())
# 24 animation slots from approved preview, aligned by cue groups.
nf=[x['frames'] for x in timeline]
def split(total,weights):
 total=int(total);w=sum(weights);raw=[total*a/w for a in weights];base=[math.floor(x)for x in raw]; left=total-sum(base)
 for i in sorted(range(len(base)),key=lambda i:raw[i]-base[i],reverse=True)[:left]:base[i]+=1
 assert sum(base)==total and min(base)>0;return base
# Scene 1: flight across first cue; question during second.
dur=split(nf[0],[.08,.84,.08])+[nf[1]]
# Scene 2: orbital geometry and formula hold.
dur += [nf[2]+round(nf[3]*.35),nf[3]-round(nf[3]*.35)]
# Scene 3: three actual paths; final ACK arrives before closing caption.
dur += [nf[4],nf[5]]+split(nf[6],[.72,.28])
# Conjunction scene: first two cues show propagation, last cue waits.
dur += split(nf[7]+nf[8],[.8,.2])+[nf[9]]
# BDP scene: two motion beats then calculation.
dur += [nf[10],nf[11],nf[12]]
# DTN: 3 transfer animations during cue 14; orbit storage during cue 15;
# transmission over cue 16 and 17, closure during cue 18 + remaining cue17.
dur += split(nf[13]+round(nf[14]*.25),[.12,.76,.12])+[nf[14]-round(nf[14]*.25)+round(nf[15]*.35)]
dur += split(nf[15]-round(nf[15]*.35)+round(nf[16]*.5),[.12,.76,.12])+[nf[16]-round(nf[16]*.5)+nf[17]]
assert len(dur)==24 and sum(dur)==cursor,(len(dur),sum(dur),cursor)
# ASS intended for 1080×1920. Position above footer and below major diagram.
header='''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Intellecta,Inter,46,&H00F5F2E9,&H00FFFFFF,&H001A1006,&H821F1206,1,0,0,0,100,100,0,0,3,8,0,2,70,70,190,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
ass=header;srt=[]
for i,(a,b,t)in enumerate(subs,1):
 ass+=f'Dialogue: 0,{ts(a,True)},{ts(b,True)},Intellecta,,0,0,0,,{t}\n'
 srt.extend([str(i),f'{ts(a)} --> {ts(b)}',t.replace('\\N','\n'),''])
(out/'subtitulos.ass').write_text(ass);(out/'subtitulos.srt').write_text('\n'.join(srt))
(out/'TIMELINE.json').write_text(json.dumps({'fps':fps,'frames':cursor,'duration_s':cursor/fps,'animation_frames':dur,'cues':timeline,'subtitles': [{'start':a,'end':b,'text':t,'cps':len(t.replace('\\N',' '))/(b-a)}for a,b,t in subs]},ensure_ascii=False,indent=2))
print('timeline',cursor,cursor/fps,'max cps',max(len(t.replace('\\N',' '))/(b-a)for a,b,t in subs))
