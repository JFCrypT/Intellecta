"""Mix two existing authorized CC0 recordings, never synthesize background music."""
import math,json,hashlib,subprocess,wave
from pathlib import Path
import numpy as np
root=Path(__file__).parent.parent;out=root/'final'; fs=48000;t=json.loads((out/'TIMELINE.json').read_text())
n=t['frames']*1600;duration=n/fs
def read(p,ch=2):return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-ac',str(ch),'-ar',str(fs),'-f','f32le','-']),dtype='<f4').copy().reshape(-1,ch)
def sha(p):return hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
ey=out/'music/eyeless-retrowave.wav';fu=out/'music/futility-belt.mp3'
assert sha(ey)=='6288dc70d26af0a07900a1fbc721cd1f2146773869990cff19d2351952656cca'
assert sha(fu)=='aa083d32aff1fdcfd5867cdbb5e040bd90420a92a339d59b912cc7169c375393'
# Musical turn at the first rehook, around scene 4. Both sources have all-positive CLAP windows in the chosen potential range.
pivot=float(next(c['start'] for c in t['cues']if c['scene']==4)); pivot=min(49.,max(35.0,pivot))
fade=.5; a_len=round((pivot+fade/2)*fs); b_start=round((pivot-fade/2)*fs); overlap=a_len-b_start
b_len=n-b_start;ae=95+a_len/fs;be=355+b_len/fs
assert ae<=145 and be<=425,(duration,ae,be)
a=read(ey)[95*fs:95*fs+a_len];b=read(fu)[355*fs:355*fs+b_len]
assert len(a)==a_len and len(b)==b_len
# normalize the two cut RMS levels, then equal-power crossfade.
rms=lambda x:float(np.sqrt(np.mean(np.square(x,dtype=np.float64))))
a*=.15/max(rms(a),1e-8);b*=.15/max(rms(b),1e-8)
mus=np.zeros((n,2),np.float32);mus[:a_len]=a;mus[b_start:]=b
w=np.linspace(0,np.pi/2,overlap,dtype=np.float32)[:,None]
mus[b_start:a_len]=a[-overlap:]*np.cos(w)+b[:overlap]*np.sin(w)
mus[:int(.30*fs)]*=np.linspace(0,1,int(.30*fs),dtype=np.float32)[:,None]
mus[-fs:]*=np.linspace(1,0,fs,dtype=np.float32)[:,None]
voice=read(out/'narracion.wav',1); assert len(voice)==n
v=np.repeat(voice,2,axis=1)
# Per-cue RMS measured over the same real window, with smoothed inter-cue gain.
positions=[]; gains=[]; stats=[]
for c in t['cues']:
 i=round(c['start']*fs);j=round(c['end']*fs);k=min(j,i+round(c['audio_duration_s']*fs))
 vr=rms(v[i:k]);mr=rms(mus[i:k]);gain=vr/(max(mr,1e-8)*10**(24/20))
 positions.append((i+k)//2);gains.append(gain)
gain=np.interp(np.arange(n),positions,gains).astype(np.float32)
mus*=gain[:,None]
for c in t['cues']:
 i=round(c['start']*fs);k=min(n,i+round(c['audio_duration_s']*fs));stats.append({'cue':c['cue'],'actual_voice_music_rms_db':20*math.log10(max(rms(v[i:k]),1.e-9)/max(rms(mus[i:k]),1.e-9))})
mix=v+mus;pk=float(np.max(abs(mix)))
if pk>.84:mix*=.84/pk;v*=.84/pk;mus*=.84/pk
def write(p,x):
 with wave.open(str(p),'wb') as f:
  f.setnchannels(2);f.setsampwidth(2);f.setframerate(fs);f.writeframes(np.clip(x*32767,-32767,32767).astype('<i2').tobytes())
write(out/'musica.wav',mus);write(out/'voz_mezcla.wav',v);write(out/'mix.wav',mix)
meta={'tracks':[{'title':'Eyeless (Retrowave)','author':'Never Sleep','license':'CC0 1.0','source':'https://opengameart.org/content/eyeless-retrowave','source_sha256':sha(ey),'interval_s':[95,ae]},{'title':'Futility Belt','author':'iamoneabe','license':'CC0 1.0','source':'https://opengameart.org/content/futility-belt','source_sha256':sha(fu),'interval_s':[355,be]}],'mix_db_target':24,'crossfade_s':fade,'transition_center_s':pivot,'duration_s':duration,'voice_music_per_cue':stats,'peak':float(np.max(abs(mix))),'limitations':'Existing authorized local CC0 recordings, no generation or composition; automated audio evaluation.'}
(out/'QA_MUSICA_MEZCLA.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2));print(meta)
caption=(root/'CAPTION_BASE.txt' if (root/'CAPTION_BASE.txt').exists() else out/'CAPTION_BASE.txt').read_text().replace('{MUSIC_CREDIT}','Eyeless (Retrowave) — Never Sleep y Futility Belt — iamoneabe (CC0 1.0)')
(out/'CAPTION.txt').write_text(caption)
