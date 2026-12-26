"""Original Intellecta synthwave: Circuito Reticular. No samples, no external music."""
import numpy as np
from scipy.signal import butter,sosfilt
SR=24000
def track(duration,seed=5101):
 rng=np.random.default_rng(seed); bpm=108; beat=60/bpm
 count=int(round(duration*SR)); mix=np.zeros(count,dtype=np.float64)
 def add(start,sig,amp=1):
  at=round(start*SR);n=min(len(sig),count-at)
  if n>0:mix[at:at+n]+=amp*sig[:n]
 def time(sec):return np.arange(int(sec*SR))/SR
 def env(t,a,d,rel=.08):
  return np.minimum(t/a,1)*np.exp(-t/d)*np.minimum((t[-1]-t)/rel,1)
 def osc(t,midi,detune=0):
  f=440*2**((midi-69+detune)/12); p=2*np.pi*f*t
  return .64*np.sin(p)+.20*np.sin(2*p)+.11*np.sin(3*p)+.05*np.sin(4*p)
 # 8-bar harmonic loop with alternating inversions, two section arrangements.
 chords=[(45,[57,60,64,67]),(41,[57,60,65,69]),(48,[55,60,64,67]),(43,[55,59,62,65]),
         (45,[57,60,64,69]),(38,[53,57,60,65]),(41,[53,57,60,64]),(43,[55,59,62,67])]
 nbar=int(np.ceil(duration/(4*beat)))
 for bar in range(nbar):
  on=4*beat*bar;root,notes=chords[bar%len(chords)]
  t=time(4*beat+.22)
  pad=np.mean([osc(t,n,-.035)+osc(t,n,.035) for n in notes],axis=0)
  add(on,pad*np.minimum(t/.28,1)*np.minimum((t[-1]-t)/.28,1),.12)
  for s in range(8):
   t=time(.46*beat); note=root+([0,0,12,0,7,0,12,7][s])
   add(on+s*beat/2,osc(t,note)*env(t,.008,.49,.035),.25 if s%2==0 else .18)
   if bar%4!=0 or s>=4:
    p=time(.35*beat); a=notes[[0,2,1,3,2,0,3,1][(s+bar)%8]]+12
    add(on+s*beat/2,osc(p,a)*env(p,.006,.12,.04),.042)
    add(on+s*beat/2+.375*beat,osc(p,a)*env(p,.006,.10,.04),.016)
  for k in range(4):
   t=time(.26); kick=np.sin(2*np.pi*(50*t+5*(1-np.exp(-t*28))))*env(t,.004,.075,.03)
   add(on+k*beat,kick,.32)
   if k in (1,3):
    t=time(.19); noise=sosfilt(butter(2,[900,6500],fs=SR,btype='band',output='sos'),rng.normal(size=len(t)))
    snare=(.64*noise+.36*np.sin(2*np.pi*175*t))*env(t,.003,.055,.025)
    add(on+k*beat,snare,.20)
  for k in range(8):
   t=time(.095);noise=sosfilt(butter(2,6500,fs=SR,btype='high',output='sos'),rng.normal(size=len(t)))
   add(on+k*beat/2,noise*env(t,.002,.031,.015),.04 if k%2==0 else .085)
 fade=min(SR,count//2);mix[:fade]*=np.linspace(0,1,fade);mix[-fade:]*=np.linspace(1,0,fade)
 assert np.isfinite(mix).all() and np.max(abs(mix))>0
 return (mix/np.max(abs(mix))*.82).astype(np.float32)
