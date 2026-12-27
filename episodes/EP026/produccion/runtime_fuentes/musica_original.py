"""Puertas de Neón. Synthwave instrumental original, sin muestras."""
import numpy as np
from scipy.signal import butter,sosfilt
SR=24000
def track(duration,seed=2627):
 rng=np.random.default_rng(seed);beat=60/106;size=round(duration*SR);mix=np.zeros(size)
 def t(d):return np.arange(round(d*SR))/SR
 def f(m):return 440*2**((m-69)/12)
 def add(pos,x,v):
  k=round(pos*SR);n=min(len(x),size-k)
  if n>0:mix[k:k+n]+=v*x[:n]
 def env(x,a,d,r):return np.minimum(x/a,1)*np.exp(-x/d)*np.minimum((x[-1]-x)/r,1)
 def pulse(x,n):
  z=2*np.pi*f(n)*x
  return .7*np.sin(z)+.19*np.sin(2*z+.32)+.08*np.sin(4*z)+.03*np.sin(5*z)
 # Original D minor progression: i(add9), iii, VImaj7, iv6.
 chords=[(38,[50,53,57,64]),(41,[53,57,60,65]),(46,[53,57,58,62]),(43,[55,58,62,64]),
         (38,[53,57,62,64]),(41,[53,60,65,69]),(46,[57,58,62,65]),(43,[55,58,62,67])]
 for j in range(int(np.ceil(duration/(4*beat)))):
  root,ns=chords[j%8];a=j*4*beat;x=t(4*beat)
  p=sum(.7*np.sin(2*np.pi*f(n)*x+.22*np.sin(2*np.pi*.23*x))+.3*np.sin(2*np.pi*f(n)*.997*x) for n in ns)/4
  add(a,p*np.minimum(x/.42,1)*np.minimum((x[-1]-x)/.35,1),.23)
  for off,n in zip([0,.5,1.25,2,3.25],[0,7,0,12,7]):
   x=t(.34);add(a+off*beat,pulse(x,root+n)*env(x,.009,.13,.045),.24)
  if j%4 in (1,3):
   for off,n in zip([.25,1,2.5,3],[ns[1]+12,ns[3]+12,ns[2]+12,ns[0]+12]):
    x=t(.22);add(a+off*beat,pulse(x,n)*env(x,.024,.12,.045),.046)
  for k in range(4):
   x=t(.2);add(a+k*beat,np.sin(2*np.pi*(48*x+2.7*(1-np.exp(-28*x))))*env(x,.004,.067,.018),.25 if k in (0,2) else .13)
   if k%2:
    x=t(.18);z=sosfilt(butter(2,[900,4300],fs=SR,btype='band',output='sos'),rng.normal(size=len(x)))
    add(a+k*beat,z*env(x,.004,.061,.03),.19)
  for k in range(8):
   x=t(.055);z=sosfilt(butter(2,6600,fs=SR,btype='high',output='sos'),rng.normal(size=len(x)))
   add(a+k*beat/2,z*env(x,.003,.016,.009),.044 if k%2 else .026)
 fade=min(SR,size//2);mix[:fade]*=np.linspace(0,1,fade);mix[-fade:]*=np.linspace(1,0,fade)
 return (mix/max(np.max(abs(mix)),1e-9)*.82).astype(np.float32)
