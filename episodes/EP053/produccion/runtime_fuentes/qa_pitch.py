from pathlib import Path
import numpy as np, subprocess,json,librosa
root=Path(__file__).resolve().parents[4];o=root/'build/EP053/final';plan=json.loads((o/'plan.json').read_text())
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(o/'narracion.wav'),'-ar','24000','-ac','1','-f','f32le','-']),dtype='<f4').copy()
data=[]
for s in plan['segments']:
 a=int(s['voice_start_s']*24000);b=int(s['voice_end_s']*24000);v=x[a:b]
 f=librosa.yin(v,fmin=60,fmax=350,sr=24000,frame_length=1024,hop_length=240)
 rms=librosa.feature.rms(y=v,frame_length=1024,hop_length=240)[0];mask=rms>0.035
 f=f[:len(mask)][mask[:len(f)]]
 data.append({'cue':s['cue'],'median_hz':float(np.median(f)) if len(f) else None,'frames':len(f)})
(o/'QA_F0.json').write_text(json.dumps(data,indent=2))
print('median range',min(x['median_hz'] for x in data if x['median_hz']),max(x['median_hz'] for x in data if x['median_hz']))
