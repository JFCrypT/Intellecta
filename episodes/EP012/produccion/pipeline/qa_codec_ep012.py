from pathlib import Path
import json,subprocess,wave,numpy as np
from scipy.signal import correlate
root=Path(__file__).parent;out=root/'final_candidate';p=json.loads((out/'plan.json').read_text())
def audio(f):return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-vn','-ar','24000','-ac','1','-f','f32le','-']),dtype='<f4').copy()
x=audio(out/'mezcla.wav');y=audio(out/'EP012_CANDIDATO_FINAL.mp4');n=min(len(x),len(y));xc=x[:n];yc=y[:n];cor=float(np.corrcoef(xc,yc)[0,1]);snr=float(10*np.log10(np.mean(xc**2)/np.mean((xc-yc)**2)));rows=[]
for r in p['segments']:
 a=round(r['voice_start_s']*24000);b=round(r['voice_end_s']*24000);u=x[a:b];v=y[a:b];rows.append({'cue':r['cue'],'corr':float(np.corrcoef(u,v)[0,1]),'codec_snr_db':float(10*np.log10(np.mean(u**2)/np.mean((u-v)**2)))})
j={'correlation':cor,'snr_db':snr,'min_cue_corr':min(r['corr'] for r in rows),'min_cue_snr_db':min(r['codec_snr_db'] for r in rows),'cues':rows};assert j['min_cue_corr']>.99;(out/'QA_CORRESPONDENCIA_AUDIO.json').write_text(json.dumps(j,indent=2));print(j)
