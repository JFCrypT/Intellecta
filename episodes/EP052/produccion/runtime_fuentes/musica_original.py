"""Órbita de Acero, composición instrumental original. Sin muestras externas."""
import numpy as np
from scipy.signal import butter,sosfilt
SR=24000
def track(duration,seed=5207):
 rng=np.random.default_rng(seed); beat=60/116;count=round(duration*SR);mix=np.zeros(count)
 def t(d):return np.arange(round(SR*d))/SR
 def add(at,x,vol):
  i=round(at*SR);n=min(len(x),count-i)
  if n>0:mix[i:i+n]+=vol*x[:n]
 def f(n):return 440*2**((n-69)/12)
 def saw(x,n):
  p=2*np.pi*f(n)*x
  return sum(np.sin(k*p)/k for k in range(1,8))/2
 def envelope(x,a,d,r):return np.minimum(x/a,1)*np.exp(-x/d)*np.minimum((x[-1]-x)/r,1)
 # Eight measures, B minor / G major / E minor / F# minor with suspended voice leading.
 chords=[(47,[59,62,66,69]),(47,[59,61,66,69]),(43,[55,59,62,66]),(43,[55,57,62,66]),(40,[55,59,64,67]),(40,[55,57,62,64]),(42,[54,57,61,64]),(42,[54,59,61,64])]
 for bar in range(int(np.ceil(duration/(4*beat)))):
  a=bar*4*beat;root,ns=chords[bar%8]
  x=t(4*beat)
  pad=sum(np.sin(2*np.pi*f(n)*x)+.31*np.sin(2*np.pi*f(n)*1.003*x) for n in ns)/5
  add(a,pad*np.minimum(x/.35,1)*np.minimum((x[-1]-x)/.28,1),.21)
  for j,off in enumerate([0,.75,1.5,2,2.75,3.5]):
   x=t(.48*beat);n=root+[0,12,7,0,12,7][j]
   add(a+off*beat,(.68*np.sin(2*np.pi*f(n)*x)+.32*saw(x,n))*envelope(x,.012,.19,.028),.28)
  pattern=[2,0,3,1,0,2]
  for j,off in enumerate([.5,1,1.75,2.5,3,3.75]):
   x=t(.22);n=ns[pattern[(j+bar)%6]]+12
   lead=np.sin(2*np.pi*f(n)*x+1.2*np.sin(2*np.pi*f(n)*2*x)*np.exp(-x*10))
   add(a+off*beat,lead*envelope(x,.012,.074,.032),.055 if bar%8<4 else .04)
  for k in range(4):
   x=t(.22);kick=np.sin(2*np.pi*(46*x+3*(1-np.exp(-x*42))))*envelope(x,.003,.058,.018)
   if k in (0,2,3):add(a+k*beat,kick,.38 if k!=3 else .16)
   if k in (1,3):
    x=t(.19);noise=sosfilt(butter(2,[1800,6700],fs=SR,btype='band',output='sos'),rng.normal(size=len(x)))
    add(a+k*beat,(.75*noise+.25*np.sin(2*np.pi*195*x))*envelope(x,.003,.045,.025),.24)
  for j in range(8):
   x=t(.065 if j%2==0 else .11);noise=sosfilt(butter(2,7000,fs=SR,btype='high',output='sos'),rng.normal(size=len(x)))
   add(a+j*beat/2,noise*envelope(x,.001,.027,.012),.055 if j%2==0 else .09)
 fade=min(SR,count//2);mix[:fade]*=np.linspace(0,1,fade);mix[-fade:]*=np.linspace(1,0,fade)
 assert np.isfinite(mix).all() and np.max(abs(mix))>0
 return (mix/np.max(abs(mix))*.82).astype(np.float32)
