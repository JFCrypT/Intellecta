"""Calor de Neón. Composición original instrumental sin voces ni muestras."""
import numpy as np
from scipy.signal import butter,sosfilt
SR=24000
def track(duration,seed=5319):
 rng=np.random.default_rng(seed); beat=60/99;size=round(duration*SR);mix=np.zeros(size)
 def time(d):return np.arange(round(SR*d))/SR
 def add(at,v,vol):
  i=round(at*SR);n=min(len(v),size-i)
  if n>0:mix[i:i+n]+=v[:n]*vol
 def freq(n):return 440*2**((n-69)/12)
 def env(t,a,d,r):return np.minimum(t/a,1)*np.exp(-t/d)*np.minimum((t[-1]-t)/r,1)
 def pulse(t,n):
  p=2*np.pi*freq(n)*t
  return .64*np.sin(p)+.23*np.sin(2*p+.4)+.10*np.sin(5*p)+.03*np.sin(7*p)
 # Dorian colour: Dm7 – G6 – Cmaj7 – Em7, changing bass and sustained harmony.
 harmony=[(38,[53,57,60,62]),(43,[55,59,62,64]),(36,[52,55,59,60]),(40,[55,59,62,64]),
          (38,[53,57,64,65]),(43,[55,59,62,69]),(36,[52,55,60,62]),(40,[52,55,59,66])]
 for b in range(int(np.ceil(duration/(4*beat)))):
  a=4*b*beat;root,notes=harmony[b%8]
  t=time(4*beat)
  pad=sum(np.sin(2*np.pi*freq(n)*t+.13*np.sin(2*np.pi*.22*t)) for n in notes)/4
  add(a,pad*np.minimum(t/.4,1)*np.minimum((t[-1]-t)/.35,1),.18)
  for j,off in enumerate([0,.5,1.5,2.25,2.75,3.25]):
   t=time(.40*beat)
   note=root+[12,0,7,12,0,10][j]
   add(a+off*beat,pulse(t,note)*env(t,.015,.24,.025),.26 if j in (0,3) else .21)
  if b%2==0:
   for j,off in enumerate([.25,1.25,2.75,3.5]):
    t=time(.32);n=notes[[1,3,2,0][j]]+12
    lead=np.sin(2*np.pi*freq(n)*t+.22*np.sin(2*np.pi*freq(n)*3*t))
    add(a+off*beat,lead*env(t,.025,.13,.04),.048)
  for k in range(4):
   t=time(.23);kick=np.sin(2*np.pi*(48*t+3.6*(1-np.exp(-28*t))))*env(t,.005,.077,.023)
   add(a+k*beat,kick,.30 if k in (0,2) else .17)
   if k in (1,3):
    t=time(.20);z=sosfilt(butter(2,[1100,5800],fs=SR,btype='band',output='sos'),rng.normal(size=len(t)))
    add(a+k*beat,(.82*z+.18*np.sin(2*np.pi*190*t))*env(t,.006,.061,.035),.19)
  for j in range(12):
   t=time(.074);z=sosfilt(butter(2,6800,fs=SR,btype='high',output='sos'),rng.normal(size=len(t)))
   add(a+j*beat/3,z*env(t,.003,.020,.012),.061 if j%3==1 else .027)
 fade=min(SR,size//2);mix[:fade]*=np.linspace(0,1,fade);mix[-fade:]*=np.linspace(1,0,fade)
 return (mix/max(np.max(abs(mix)),1e-9)*.82).astype(np.float32)
