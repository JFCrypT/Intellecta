"""Curva de Luz: synthwave original, síntesis procedural sin muestras."""
import numpy as np
from scipy.signal import butter,sosfilt
SR=24000
def track(duration,seed=5709):
 rng=np.random.default_rng(seed);beat=60/104;size=round(duration*SR);mix=np.zeros(size)
 def t(d):return np.arange(round(d*SR))/SR
 def f(m):return 440*2**((m-69)/12)
 def add(pos,w,v):
  k=round(pos*SR);n=min(len(w),size-k)
  if n>0:mix[k:k+n]+=v*w[:n]
 def env(x,a,d,r):return np.minimum(x/a,1)*np.exp(-x/d)*np.minimum((x[-1]-x)/r,1)
 def osc(x,n):
  p=2*np.pi*f(n)*x
  return .72*np.sin(p)+.17*np.sin(3*p)+.07*np.sin(5*p)+.04*np.sin(7*p)
 chords=[(45,[57,60,64,71]),(41,[57,60,64,65]),(38,[57,60,62,65]),(40,[55,59,62,64]),(45,[57,60,64,69]),(41,[53,57,60,64]),(38,[53,57,60,62]),(40,[55,59,64,69])]
 for b in range(int(np.ceil(duration/(4*beat)))):
  start=4*b*beat;root,notes=chords[b%len(chords)]
  x=t(4*beat)
  pad=sum(np.sin(2*np.pi*f(n)*x+.08*np.sin(2*np.pi*.25*x))+0.25*np.sin(2*np.pi*f(n)*.998*x) for n in notes)/len(notes)
  add(start,pad*np.minimum(x/.28,1)*np.minimum((x[-1]-x)/.28,1),.18)
  for off,n in zip([0,.5,1.75,2.25,3],[0,7,12,7,0]):
   x=t(.42*beat);add(start+off*beat,osc(x,root+n)*env(x,.012,.21,.035),.25)
  if b%4 in (1,3):
   for off,n in zip([.25,1,2,2.75,3.5],[notes[0]+12,notes[2]+12,notes[3]+12,notes[1]+12,notes[2]+12]):
    x=t(.23);add(start+off*beat,osc(x,n)*env(x,.015,.10,.03),.05)
  for j in range(4):
   x=t(.19);kick=np.sin(2*np.pi*(48*x+2.4*(1-np.exp(-28*x))))*env(x,.004,.066,.026);add(start+j*beat,kick,.27 if j%2==0 else .13)
   if j%2:
    x=t(.20);z=sosfilt(butter(2,[1200,5700],fs=SR,btype='band',output='sos'),rng.normal(size=len(x)));add(start+j*beat,(.9*z+.1*np.sin(2*np.pi*185*x))*env(x,.003,.052,.025),.16)
  for j in range(8):
   x=t(.065);z=sosfilt(butter(2,7100,fs=SR,btype='high',output='sos'),rng.normal(size=len(x)));add(start+j*beat/2,z*env(x,.002,.017,.01),.022 if j%2==0 else .047)
 fade=min(SR,size//2);mix[:fade]*=np.linspace(0,1,fade);mix[-fade:]*=np.linspace(1,0,fade)
 return (mix/max(np.max(abs(mix)),1e-9)*.82).astype(np.float32)
