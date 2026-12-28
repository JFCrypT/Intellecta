""" Constelación de Ámbar: composición instrumental original de Intellecta, sin muestras. """
import numpy as np
from scipy.signal import butter,sosfilt
SR=24000
def track(duration,seed=91095):
 rng=np.random.default_rng(seed); beat=60/124; size=round(duration*SR); mix=np.zeros(size)
 def t(d):return np.arange(round(d*SR))/SR
 def hz(n):return 440*2**((n-69)/12)
 def env(x,a,r):return np.minimum(x/a,1)*np.minimum((x[-1]-x)/r,1)
 def add(pos,x,gain):
  a=round(pos*SR);n=min(size-a,len(x))
  if n>0:mix[a:a+n]+=gain*x[:n]
 chords=[(48, [60, 63, 67, 72]), (44, [56, 60, 63, 68]), (51, [63, 67, 70, 75]), (46, [58, 62, 65, 70])]
 for m in range(int(np.ceil(duration/(4*beat)))):
  root,ch=chords[m%4];pos=m*4*beat
  x=t(4*beat);pad=sum(np.sin(2*np.pi*hz(n)*x)+.24*np.sin(2*np.pi*hz(n)*1.006*x) for n in ch)/len(ch)
  add(pos,pad*env(x,.33,.28),.15)
  for k,n in enumerate([7, 0, 12, 5, 0, 7, 12, 3] if m%2==0 else [12, 5, 0, 7, 12, 3, 7, 0]):
   x=t(.23);z=2*np.pi*hz(root+n)*x
   add(pos+k*beat/2,(np.sin(z)+.17*np.sin(3*z)) * env(x,.012,.055)*np.exp(-x/.2),.19)
  for k,j in [(0,1),(1,3),(4,0),(6,2)]:
   x=t(.26);z=2*np.pi*hz(ch[(j+m)%4]+12)*x
   add(pos+k*beat/2,np.sin(z+.24*np.sin(2*z))*env(x,.012,.12),.045)
  for k in range(4):
   x=t(.20);add(pos+k*beat,np.sin(2*np.pi*(47*x+2.8*(1-np.exp(-25*x))))*env(x,.006,.03)*np.exp(-x/.073),.24 if k in (0,2) else .14)
   if k%2:
    x=t(.16);v=sosfilt(butter(2,[1000,5200],fs=SR,btype='band',output='sos'),rng.normal(size=len(x)))
    add(pos+k*beat,v*env(x,.005,.025)*np.exp(-x/.05),.18)
  for k in range(8):
   x=t(.07);v=sosfilt(butter(2,6800,fs=SR,btype='high',output='sos'),rng.normal(size=len(x)))
   add(pos+k*beat/2,v*env(x,.003,.015)*np.exp(-x/.02),.036 if k%2 else .024)
 fade=min(SR,size//2);mix[:fade]*=np.linspace(0,1,fade);mix[-fade:]*=np.linspace(1,0,fade)
 return (mix/max(np.max(np.abs(mix)),1e-9)*.82).astype(np.float32)
