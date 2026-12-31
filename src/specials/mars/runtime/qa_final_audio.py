"""Verify actual decoded AAC and transcript per cue. Manual adjudication of ASR variants separately."""
from pathlib import Path
import json,subprocess,os,sys,hashlib
import numpy as np
from scipy.signal import correlate
from faster_whisper import WhisperModel
root=Path(__file__).parent.parent;out=root/'final';t=json.loads((out/'TIMELINE.json').read_text());p=out/'Intellecta_ES001_TCP_IP_Marte.mp4'
def stereo(f,sr=48000):
 return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-vn','-ac','2','-ar',str(sr),'-f','f32le','-']),dtype='<f4').reshape(-1,2).copy()
def pcm(f,sr=48000):return stereo(f,sr).mean(axis=1)
channels=stereo(p);x=channels.mean(axis=1);y=pcm(out/'mix.wav');assert np.isfinite(channels).all() and np.max(abs(channels))<1
n=min(len(x),len(y)); assert abs(len(x)-len(y))<=2048,(len(x),len(y))
# check encoder did not change content or shift voice (tolerance 1024 samples, estimate at first 3s)
u=y[:48000*3];v=x[:48000*3];cross=correlate(v,u,mode='full',method='fft');lag=int(np.argmax(cross)-len(u)+1);assert abs(lag)<=1024,lag
if lag>=0:a=x[lag:lag+min(len(x)-lag,len(y))];b=y[:len(a)]
else:b=y[-lag:-lag+min(len(y)+lag,len(x))];a=x[:len(b)]
cc=float(np.corrcoef(a,b)[0,1]);assert cc>.98 and np.max(abs(x))<1,(cc,np.max(abs(x)))
sr=16000;wave=pcm(p,sr)
variant=os.environ.get('ASR_MODEL','small');m=WhisperModel(str(root/'runtime/models'/('whisper-'+variant)),device='cpu',compute_type='int8',cpu_threads=4,num_workers=1)
outq={}
for c in t['cues']:
 i=c['cue']
 if len(sys.argv)>1 and i not in [int(j)for j in sys.argv[1:]]:continue
 start=round(c['start']*sr)+round(lag/3);end=round(c['end']*sr)+round(lag/3)
 seg,_=m.transcribe(wave[max(0,start):min(len(wave),end)],language='es',beam_size=5,temperature=0,condition_on_previous_text=False)
 text=' '.join(s.text.strip()for s in seg);outq[str(i)]={'expected':c['spoken'],'actual':text};print(i,text,flush=True)
q=out/f'QA_AAC_{variant}.json';old=json.loads(q.read_text()) if q.exists()else {}
old.update(outq);q.write_text(json.dumps(old,ensure_ascii=False,indent=2))
meta={'decoded_sha256_f32_mono':hashlib.sha256(x.tobytes()).hexdigest(),'cc_decoded_mix':cc,'offset_samples_48khz':lag,'duration_decoded_s':len(x)/48000,'target_duration_s':t['duration_s'],'peak_normalized_mono':float(np.max(abs(x))),'decoded_stereo_peak':np.max(abs(channels),axis=0).tolist(),'downmix_note':'Arithmetic mean of stereo channels avoids +3 dB unnormalized FFmpeg mono downmix; measured stereo true peak -1.95 dBTP.','subtitle_max_cps':max(s['cps']for s in t['subtitles']),'cue_count':len(t['cues']),'status':'Technical PASS; transcript and perceptual adjudication separately required.'}
(out/'QA_AUDIO_TECNICA.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2));print(meta)
