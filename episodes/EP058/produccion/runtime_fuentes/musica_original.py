"""Vector Nocturno: composición original instrumental procedural sin muestras."""
import numpy as np
from scipy.signal import butter,sosfilt
SR=24000
def track(duration,seed=5817):
 rng=np.random.default_rng(seed);beat=60/118;size=round(duration*SR);mix=np.zeros(size)
 def time(d):return np.arange(round(SR*d))/SR
 def freq(n):return 440*2**((n-69)/12)
 def add(at,v,amp):
  k=round(SR*at);n=min(len(v),size-k)
  if n>0:mix[k:k+n]+=amp*v[:n]
 def e(t,a,d,r):return np.minimum(t/a,1)*np.exp(-t/d)*np.minimum((t[-1]-t)/r,1)
 def tone(t,n):
  p=2*np.pi*freq(n)*t
  return .68*np.sin(p)+.22*np.sin(2*p+.2)+.08*np.sin(4*p)+.02*np.sin(8*p)
 # Original C minor–Ab major–Bb sus4–G minor progression; long bass, syncopated arpeggio.
 chords=[(36,[55,60,63,67]),(44,[56,60,63,68]),(46,[58,63,65,70]),(43,[55,58,62,67]),
         (36,[55,58,63,72]),(44,[56,60,67,68]),(46,[58,63,65,75]),(43,[55,58,62,70])]
 for b in range(int(np.ceil(duration/(beat*4)))):
  a=4*b*beat;root,ns=chords[b%8];t=time(beat*4)
  pad=sum(np.sin(2*np.pi*freq(n)*t+.17*np.sin(2*np.pi*.21*t))+.2*np.sin(2*np.pi*freq(n)*1.003*t) for n in ns)/4
  add(a,pad*np.minimum(t/.4,1)*np.minimum((t[-1]-t)/.35,1),.17)
  for off,nt,dur in [(0,0,.82), (1.0,7,.38),(1.75,12,.38),(2.5,0,.7),(3.5,7,.38)]:
   t=time(beat*dur);add(a+off*beat,tone(t,root+nt)*e(t,.01,.26,.03),.23)
  for j in range(8):
   t=time(.16);note=ns[[0,2,1,3,1,0,3,2][j]]+12
   if b%2==0 or j in (1,3,6):add(a+(j+.25)*beat/2,tone(t,note)*e(t,.009,.075,.035),.045)
  for j in range(4):
   t=time(.20);kick=np.sin(2*np.pi*(46*t+3.1*(1-np.exp(-24*t))))*e(t,.004,.065,.02);add(a+j*beat,kick,.28 if j%2==0 else .14)
   if j%2:
    t=time(.19);z=sosfilt(butter(2,[1000,5200],fs=SR,btype='band',output='sos'),rng.normal(size=len(t)));add(a+j*beat,(.8*z+.2*np.sin(2*np.pi*170*t))*e(t,.004,.053,.035),.16)
  for j in range(8):
   t=time(.06);z=sosfilt(butter(2,6900,fs=SR,btype='high',output='sos'),rng.normal(size=len(t)));add(a+j*beat/2,z*e(t,.003,.015,.012),.045 if j%2 else .022)
 fade=min(SR,size//2);mix[:fade]*=np.linspace(0,1,fade);mix[-fade:]*=np.linspace(1,0,fade)
 return (mix/max(np.max(abs(mix)),1e-9)*.82).astype(np.float32)
