from pathlib import Path
import json,wave,hashlib,subprocess,math
import numpy as np
base=Path(__file__).resolve().parent;old=base.parent/'es002';src=old/'output';out=base/'output';SR=48000;FR=24;S=2000
T=json.loads((src/'timeline.json').read_text());q=json.loads((src/'QA_mix.json').read_text());N=T['frame_count'];assert N==2173
cuts=[(366,367),(579,581),(764,765),(1015,1017),(1293,1294),(1453,1454),(1571,1575),(1693,1695),(1772,1773),(2169,2173)]
assert sum(b-a for a,b in cuts)==19 and min(a for a,b in cuts)>217
def rd(p):
 with wave.open(str(p))as w:return np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').reshape(-1,w.getnchannels()).astype(np.float32)/32768
def wr(p,y):
 with wave.open(str(p),'wb')as w:w.setnchannels(y.shape[1]);w.setsampwidth(2);w.setframerate(SR);w.writeframes(np.round(np.clip(y,-.999,.999)*32767).astype('<i2').tobytes())
v=rd(src/'narration.wav');m=rd(src/'music_mix.wav');assert len(v)==len(m)==N*S
framekeep=np.ones(N,bool);reports=[]
for a,b in cuts:
 x=v[a*S:b*S];r=float(np.sqrt(np.mean(x*x)));pk=float(np.max(np.abs(x)))
 assert r<.003 and pk<.012,(a,b,r,pk)
 for p in T['segments']:
  for w in p['words']:
   assert b/FR<=w['start']-.025 or a/FR>=w['end']+.025,(a,b,w)
 framekeep[a:b]=False;reports.append({'old_frames':[a,b],'old_sec':[a/FR,b/FR],'removed_frames':b-a,'voice_rms':r,'voice_peak':pk,'outside_ASR_word_ranges':True})
keep=np.repeat(framekeep,S);v2=v[keep].copy();m2=m[keep].copy();mask=np.load(src/'voice_mask.npy')[keep].astype(bool)
# Music-only 8ms cosine fades around joins, retaining exact voice samples except removed silence.
removed=0
for a,b in cuts:
 join=(a-removed)*S;removed+=b-a
 if join>=len(m2):continue
 n=min(round(.008*SR),join,len(m2)-join)
 if n>0:
  m2[join-n:join]*=(.5+.5*np.cos(np.linspace(0,np.pi,n)))[:,None];m2[join:join+n]*=(.5-.5*np.cos(np.linspace(0,np.pi,n)))[:,None]
mix=v2+m2;assert np.max(np.abs(mix))<.98
wr(out/'narration.wav',v2);wr(out/'music_mix.wav',m2);wr(out/'mix.wav',mix);np.save(out/'voice_mask.npy',mask)
def f(t):
 return t-sum(max(0.,min(t,b/FR)-a/FR)for a,b in cuts)
newN=int(framekeep.sum());D=newN/FR;assert newN==2154 and D==89.75
for p in T['segments']:
 p['start']=f(p['start']);p['end']=f(p['end'])
 for w in p['words']:w['start']=f(w['start']);w['end']=f(w['end'])
 for z in p.get('subtake_ranges',[]):z['start']=f(z['start']);z['end']=f(z['end'])
T['boundaries_frames']=[round(f(x/FR)*FR)for x in T['boundaries_frames']];T.update(frame_count=newN,duration_s=D,wpm=60*T['words']/D,narration_sha256=hashlib.sha256((out/'narration.wav').read_bytes()).hexdigest(),silence_only_shortening=True)
(out/'timeline.json').write_text(json.dumps(T,ensure_ascii=False,indent=2))
for c in q['cue_timing']:c['start_s']=f(c['start_s']);c['end_s']=f(c['end_s'])
for s in q['subtitles']:s['start']=f(s['start']);s['end']=f(s['end'])
q['subtitles']=[s for s in q['subtitles']if s['end']>s['start']]
q.update(frames=newN,duration=D,peak=float(np.max(np.abs(mix))),voice_rms=float(np.sqrt(np.mean(v2[mask]**2))),music_rms_active=float(np.sqrt(np.mean(m2[mask]**2))),voice_music_db=float(20*np.log10(np.sqrt(np.mean(v2[mask]**2))/np.sqrt(np.mean(m2[mask]**2)))),subtitles_max_cps=max(len(s['text'])/(s['end']-s['start'])for s in q['subtitles']))
(out/'QA_mix.json').write_text(json.dumps(q,ensure_ascii=False,indent=2))
def st(t):
 ms=max(0,round(t*1000));h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);s,ms=divmod(ms,1000);return f'{h:02}:{m:02}:{s:02},{ms:03}'
def at(t):
 cs=max(0,round(t*100));h,cs=divmod(cs,360000);m,cs=divmod(cs,6000);s,cs=divmod(cs,100);return f'{h}:{m:02}:{s:02}.{cs:02}'
(out/'ES002_FINAL.srt').write_text('\n\n'.join(f"{i}\n{st(s['start'])} --> {st(s['end'])}\n{s['text']}"for i,s in enumerate(q['subtitles'],1))+'\n')
oldass=(src/'ES002_FINAL.ass').read_text();ass=oldass.split('Dialogue:',1)[0]
for s in q['subtitles']:ass+=f"Dialogue: 0,{at(s['start'])},{at(s['end'])},Default,,0,0,0,,{{\\an8\\pos(540,{s['y']})}}{s['text']}\n"
(out/'ES002_FINAL.ass').write_text(ass)
music=json.loads((src/'QA_music.json').read_text());music['shortened_same_recording']={'removed_local_video_sec':[[a/FR,b/FR]for a,b in cuts],'source_cuts_sec':[[10+a/FR,10+b/FR]for a,b in cuts],'click_protection_music_only_fade_ms':8,'no_speech_acceleration':True};(out/'QA_music.json').write_text(json.dumps(music,ensure_ascii=False,indent=2))
report={'status':'PASS','historical_master_sha256':hashlib.sha256((src/'ES002_MASTER.mp4').read_bytes()).hexdigest(),'old_frames':N,'new_frames':newN,'new_duration_s':D,'removed_frames':19,'removed_sec':19/FR,'cuts':reports,'all_words_preserved':True,'voice_unchanged_samples_except_removed_silence':True,'voice_rms_max_removed':max(x['voice_rms']for x in reports),'no_voice_speed_change':True,'music_only_splice_fades_ms':8,'first_217_frames_untouched_by_cut_plan':True,'max_subtitle_cps':q['subtitles_max_cps']}
(out/'QA_8975_silence_cuts.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(report)
expr="not("+"+".join(f"between(n\\,{a}\\,{b-1})"for a,b in cuts)+")"
(out/'select_filter.txt').write_text(expr)
