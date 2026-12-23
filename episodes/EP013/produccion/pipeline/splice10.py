import json,wave,hashlib,shutil
from pathlib import Path
import numpy as np
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
r=Path('pipeline/retakes'); d=Path('pipeline/voice-cues');sr=24000
m=WhisperModel('build/voz/modelos/whisper-medium',device='cpu',compute_type='int8',cpu_threads=1,num_workers=1)
def read(seed):
 p=r/f'voz_10_{seed}.wav'
 with wave.open(str(p),'rb') as f:x=np.frombuffer(f.readframes(f.getnframes()),dtype='<i2').copy()
 s,_=m.transcribe(resample_poly(x.astype(np.float32)/32768,2,3).astype(np.float32),language='es',beam_size=5,word_timestamps=True,condition_on_previous_text=False)
 w=[(v.word.strip(),v.start,v.end) for seg in s for v in seg.words]
 print(seed,w,flush=True)
 i=next(i for i,v in enumerate(w) if v[0].lower().strip(' ,.;')=='ambas')
 a,b=w[i-1][2],w[i][1]
 low=max(0,int((a-.02)*sr));high=min(len(x),int((b+.02)*sr))
 if high<=low:cut=int((a+b)/2*sr)
 else:
  # cut closest to an actual silence minimum inside boundary
  z=x[low:high].astype(float);n=240
  energy=np.convolve(z*z,np.ones(n)/n,'same');cut=low+int(np.argmin(energy))
 return x,cut,w
a,i,wa=read(777);b,j,wb=read(917)
p=r/'voz_10_splice.wav';a=a[:i]; b=b[j:]
f=120
a[-f:]=(a[-f:]*np.linspace(1,0,f)).astype(np.int16)
b[:f]=(b[:f]*np.linspace(0,1,f)).astype(np.int16)
x=np.concatenate([a,np.zeros(1200,dtype=np.int16),b])
with wave.open(str(p),'wb') as w:w.setparams((1,2,sr,0,'NONE','not compressed'));w.writeframes(x.astype('<i2').tobytes())
c=json.loads((d/'voz_10.json').read_text());c.update(semilla='777+917',duracion_s=len(x)/sr,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),synthesis_text='Segmento 777 hasta primos + segmento 917 desde Ambas, unión en silencio.',splicing={'cut_samples':[i,j],'words_777':wa,'words_917':wb})
p.with_suffix('.json').write_text(json.dumps(c,ensure_ascii=False,indent=2))
print('saved',p,c['sha256'],len(x)/sr)
