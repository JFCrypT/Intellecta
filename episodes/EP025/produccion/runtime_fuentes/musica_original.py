"""Señal de Horizonte. Original synthwave instrumental, no samples."""
import numpy as np
from scipy.signal import butter, sosfilt
SR=24000
def track(duration,seed=2526):
 rng=np.random.default_rng(seed); beat=60/111; size=round(duration*SR);mix=np.zeros(size)
 def t(d):return np.arange(round(d*SR))/SR
 def add(pos,w,v):
  k=round(pos*SR);n=min(len(w),size-k)
  if n>0:mix[k:k+n]+=v*w[:n]
 def f(m):return 440*2**((m-69)/12)
 def env(x,a,d,r):return np.minimum(x/a,1)*np.exp(-x/d)*np.minimum((x[-1]-x)/r,1)
 def osc(x,n):
  p=2*np.pi*f(n)*x
  return .62*np.sin(p)+.21*np.sin(2*p)+.12*np.sin(3*p+.6)+.05*np.sin(6*p+.2)
 # Original F# minor progression i–VI–iv–V, inverse voicing and syncopation.
 chords=[(42,[54,57,61,66]),(38,[54,57,62,64]),(47,[54,59,62,66]),(49,[53,56,61,68]),
         (42,[57,61,64,66]),(38,[54,57,62,69]),(47,[54,59,62,64]),(49,[53,56,61,71])]
 for b in range(int(np.ceil(duration/(4*beat)))):
  a=4*b*beat;root,notes=chords[b%len(chords)]
  x=t(4*beat)
  pad=sum(np.sin(2*np.pi*f(n)*x+.16*np.sin(2*np.pi*.31*x))+0.30*np.sin(2*np.pi*f(n)*1.002*x) for n in notes)/len(notes)
  add(a,pad*np.minimum(x/.35,1)*np.minimum((x[-1]-x)/.25,1),.17)
  for off,n in zip([0,.75,1.5,2.5,3],[0,12,7,0,12]):
   x=t(.52*beat);add(a+off*beat,osc(x,root+n)*env(x,.012,.22,.04),.26)
  if b%4 in (0,2):
   for off,n in zip([.5,1.25,2,3.25],[notes[2]+12,notes[0]+12,notes[1]+12,notes[3]+12]):
    x=t(.30);add(a+off*beat,osc(x,n)*env(x,.025,.17,.04),.055)
  for j in range(4):
   x=t(.24);kick=np.sin(2*np.pi*(50*x+3*(1-np.exp(-24*x))))*env(x,.006,.072,.022)
   add(a+j*beat,kick,.29 if j%2==0 else .17)
   if j%2:
    x=t(.17);z=sosfilt(butter(2,[950,5000],fs=SR,btype='band',output='sos'),rng.normal(size=len(x)))
    add(a+j*beat,(.85*z+.15*np.sin(2*np.pi*174*x))*env(x,.004,.059,.03),.18)
  for j in range(8):
   x=t(.066);z=sosfilt(butter(2,7300,fs=SR,btype='high',output='sos'),rng.normal(size=len(x)))
   add(a+j*beat/2,z*env(x,.003,.018,.01),.035 if j%2 else .06)
 fade=min(SR,size//2);mix[:fade]*=np.linspace(0,1,fade);mix[-fade:]*=np.linspace(1,0,fade)
 return (mix/max(np.max(abs(mix)),1e-9)*.82).astype(np.float32)
