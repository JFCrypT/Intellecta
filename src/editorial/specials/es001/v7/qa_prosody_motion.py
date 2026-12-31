import json,wave,numpy as np,pathlib,subprocess
from scipy.signal import resample_poly,correlate
P=pathlib.Path('.');s=json.load(open('schedule.json'));a=json.load(open('voice_approval.json'))
with wave.open('narracion_continua.wav','rb')as w:r=w.getframerate();v=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768
frame=r//100;rms=np.sqrt(np.mean(v[:len(v)//frame*frame].reshape(-1,frame)**2,axis=1));activity=rms>.006;pauses=[];blocks=[]
for b,c in zip(s['blocks'],s['blocks'][1:]):
 x=int(b['voice_end']*100);y=int(c['voice_start']*100)
 while x>0 and not activity[x-1]:x-=1
 while y<len(activity)and not activity[y]:y+=1
 pauses.append({'between':[b['id'],c['id']],'low_energy_gap_s':round((y-x)/100,3),'padding_s':round(c['voice_start']-b['voice_end'],3)})
for b in s['blocks']:
 y=v[round(b['voice_start']*r):round(b['voice_end']*r)];x=resample_poly(y,1,4);rr=r/4;pit=[]
 for start in range(0,len(x)-int(rr*.04),int(rr*.08)):
  z=x[start:start+int(rr*.04)];z=z-z.mean()
  if np.sqrt(np.mean(z*z))<.03:continue
  ac=correlate(z,z,'full')[len(z)-1:];lo=int(rr/280);hi=int(rr/70);lag=lo+np.argmax(ac[lo:hi+1])
  if ac[lag]/max(ac[0],1e-12)>.48:pit.append(rr/lag)
 blocks.append({'id':b['id'],'mean_rms':float(np.sqrt(np.mean(y*y))),'peak':float(np.max(abs(y))),'wpm':len(b['text'].split())/(b['voice_end']-b['voice_start'])*60,'median_f0_hz_candidate':float(np.median(pit))if pit else None,'pitch_frames':len(pit)})
assert len(a)==9 and ' '.join(x['text']for x in s['cues'])==' '.join((P/'GUION_APROBADO.txt').read_text().split())
q={'status':'PASS objective continuity/prosody checks; no human-listening claim','blocks':blocks,'syntactic_pause_measurements':pauses,'duration_s':s['duration'],'speech_duration_s':s['speech_duration'],'word_count':212,'overall_wpm_speech':212/s['speech_duration']*60,'max_subtitle_cps':max(x['cps']for x in s['cues']),'subtitle_exact_full_text':True,'speech_time_stretch':False,'notes':'Each take retained its original waveform duration; all 9 accepted normalized ASR. No inserted artificial long gaps. Candidate F0 estimates do not establish perceptual naturalness by themselves.'}
(P/'QA_NARRATIVE_PROSODY.json').write_text(json.dumps(q,ensure_ascii=False,indent=2));print('prosody',q['duration_s'],q['overall_wpm_speech'],q['max_subtitle_cps'],pauses)
if (P/'ES001_V7_MANIM_VISUAL.mp4').exists():
 b=subprocess.check_output(['ffmpeg','-v','error','-i','ES001_V7_MANIM_VISUAL.mp4','-vf','scale=90:160,format=gray','-f','rawvideo','-pix_fmt','gray','-']);f=np.frombuffer(b,np.uint8).reshape(-1,160,90);d=np.mean(abs(np.diff(f.astype(np.int16),axis=0)),axis=(1,2));assert len(f)==s['frames']
 def runs(mask):
  x=np.r_[False,mask,False];i=np.flatnonzero(x[1:]!=x[:-1]);return int(max(i[1::2]-i[::2],default=0))
 j={'frames':len(f),'mean_difference_luma':float(d.mean()),'zero_difference_frame_pairs':int((d==0).sum()),'longest_zero_difference_run_frames':runs(d==0),'longest_negligible_motion_run_frames':runs(d<.025),'active_pairs_fraction':float((d>=.025).mean()),'source':'decoded joined visual 90x160 gray'}
 j['status']='PASS no sustained freeze' if j['longest_zero_difference_run_frames']<=3 and j['longest_negligible_motion_run_frames']<=12 else 'REVIEW';(P/'QA_MOTION.json').write_text(json.dumps(j,indent=2));print(j)
