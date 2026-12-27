"""Frecuencia de Cristal. Composición synthwave instrumental original sin muestras."""
import numpy as np
from scipy.signal import butter,sosfilt
SR=24000
def track(duration,seed=2713):
 rng=np.random.default_rng(seed);beat=60/115;size=round(duration*SR);mix=np.zeros(size)
 def t(d):return np.arange(round(d*SR))/SR
 def f(m):return 440*2**((m-69)/12)
 def add(pos,x,v):
  k=round(pos*SR);n=min(len(x),size-k)
  if n>0:mix[k:k+n]+=v*x[:n]
 def e(x,a,d,r):return np.minimum(x/a,1)*np.exp(-x/d)*np.minimum((x[-1]-x)/r,1)
 def bell(x,n):
  z=2*np.pi*f(n)*x
  return .65*np.sin(z+.35*np.sin(2*z))+.2*np.sin(2*z)*np.exp(-x/.1)+.15*np.sin(3*z)
 # Original A minor, alternating minor seventh, Dm9, F maj7, Em7.
 cs=[(45,[57,60,64,67]),(38,[53,57,60,64]),(41,[53,57,60,64]),(40,[55,59,62,64]),
     (45,[60,64,67,71]),(38,[53,57,64,69]),(41,[57,60,64,65]),(40,[55,59,62,67])]
 for j in range(int(np.ceil(duration/(4*beat)))):
  root,ns=cs[j%8];a=4*j*beat;x=t(4*beat)
  pad=sum(np.sin(2*np.pi*f(n)*x+.19*np.sin(2*np.pi*.4*x))+.22*np.sin(2*np.pi*f(n)*1.004*x) for n in ns)/4
  add(a,pad*np.minimum(x/.4,1)*np.minimum((x[-1]-x)/.3,1),.19)
  for off,n in zip([0,.75,1.5,2.25,3],[0,12,0,7,12]):
   x=t(.33);z=2*np.pi*f(root+n)*x
   add(a+off*beat,(np.sin(z)+.25*np.sin(3*z)+.1*np.sin(5*z))*e(x,.01,.14,.04),.21)
  for off,n in zip([.5,1.25,2.75,3.5],[ns[0]+12,ns[2]+12,ns[1]+12,ns[3]+12]):
   if j%2==0 or off in (1.25,3.5):
    x=t(.26);add(a+off*beat,bell(x,n)*e(x,.015,.13,.032),.047)
  for k in range(4):
   x=t(.24);add(a+k*beat,np.sin(2*np.pi*(46*x+3.2*(1-np.exp(-26*x))))*e(x,.006,.071,.022),.27 if k in (0,2) else .15)
   if k%2:
    x=t(.16);z=sosfilt(butter(2,[1100,4800],fs=SR,btype='band',output='sos'),rng.normal(size=len(x)))
    add(a+k*beat,z*e(x,.004,.055,.024),.20)
  for k in range(8):
   x=t(.065);z=sosfilt(butter(2,7200,fs=SR,btype='high',output='sos'),rng.normal(size=len(x)))
   add(a+k*beat/2,z*e(x,.003,.018,.01),.045 if k%2 else .03)
 fade=min(SR,size//2);mix[:fade]*=np.linspace(0,1,fade);mix[-fade:]*=np.linspace(1,0,fade)
 return (mix/max(np.max(abs(mix)),1e-9)*.82).astype(np.float32)
