import numpy as np, math, json, hashlib
from pathlib import Path
from scipy.special import ndtr,erfc
from PIL import Image
W=Path(__file__).resolve().parents[2]
out={}
p=Path(__file__).parent
m=json.loads((p/'QA_RENDER_v1_1.json').read_text())
for row in m['frames']:
 f=p.parents[2]/'build'/m['episode']/'frames'/row['file']
 assert hashlib.sha256(f.read_bytes()).hexdigest()==row['sha256']
 with Image.open(f) as im:
  assert im.size==(1080,1920);im.verify()
out['integridad']=len(m['frames'])
# Complex/phasor: compare real(rotating phasor sum) with two cosines at random instants.
rng=np.random.default_rng(834199)
t=rng.uniform(-1,1,20001)
x=3*np.cos(2*np.pi*50*t)+4*np.cos(2*np.pi*50*t+np.pi/2)
x2=(5*np.exp(1j*(2*np.pi*50*t+np.arctan2(4,3)))).real
out['fasor_error_max']=float(np.max(np.abs(x-x2)))
assert out['fasor_error_max']<1e-12
# Lissajous: ellipse equation and intercepts; exact common time 20ms using both axes.
a,b=2,2;p=np.pi/6;th=rng.uniform(-np.pi,np.pi,20001)
X=np.cos(th);Y=np.cos(th+p)
assert np.max(abs(X*X+Y*Y-2*X*Y*np.cos(p)-np.sin(p)**2))<1e-14
assert np.allclose(b*np.cos(np.array([np.pi/2,3*np.pi/2])+p),[-1,1])
for f in [100,150]:
 assert np.max(abs(np.cos(2*np.pi*f*t)-np.cos(2*np.pi*f*(t+.02))))<1e-12
out['lissajous']={'cortes_V':[-1,1],'ratio':.5,'phi_principal_deg':30,'T_common_s':.02}
# Beats and phase accumulation independent check via identity.
x=np.cos(2*np.pi*440*t)+np.cos(2*np.pi*444*t)
err=float(np.max(abs(x-2*np.cos(np.pi*4*t)*np.cos(2*np.pi*442*t))))
assert err<2e-12
fs=8000;f=400+200*np.arange(fs)/fs
phi=np.r_[0,np.cumsum(2*np.pi*f/fs)]
assert np.max(abs(np.diff(phi)*fs/(2*np.pi)-f))<1e-9
out['beats']={'max_error':err,'pulse_frequency':4,'envelope_max_times_s':[0,.25,.5,.75,1.]}
out['sonificacion']={'f_min_hz':float(f.min()),'f_max_hz':float(f.max()),'theta_initial_convention':'sum from n=0, theta[-1]=0','max_amplitude':.2,'samples':len(f)}
# Gray exact BER using independent Gaussian transition matrix (PAM axes).
# New seeds + fresh symbol per Eb/N0, separable slicer (not brute force).
def exact(k,g):
 L=2**(k//2); raw=np.arange(-L+1,L,2); levels=raw/np.sqrt(2*np.mean(raw**2))
 lab=np.arange(L)^ (np.arange(L)>>1)
 sig=np.sqrt(1/(2*k*g)); edges=np.r_[-np.inf,(levels[:-1]+levels[1:])/2,np.inf]
 P=np.diff(ndtr((edges[None,:]-levels[:,None])/sig),axis=1)
 H=np.array([[(int(i)^int(j)).bit_count() for j in lab] for i in lab])
 return np.sum(P*H)/(L*(k//2))
Q=lambda x:erfc(x/np.sqrt(2))/2
for g in np.logspace(-3,2,501):
 u=np.sqrt(.8*g)
 assert abs(exact(2,g)-Q(np.sqrt(2*g)))<1e-14
 assert abs(exact(4,g)-(3*Q(u)+2*Q(3*u)-Q(5*u))/4)<1e-14
mc=[]
for k in [2,4]:
 L=2**(k//2); raw=np.arange(-L+1,L,2); levels=raw/np.sqrt(2*np.mean(raw**2))
 gray=np.arange(L)^(np.arange(L)>>1)
 bits=np.array([[int(x) for x in f'{i:0{k//2}b}'] for i in gray])
 assert np.all(np.sum(bits[1:]!=bits[:-1],axis=1)==1)
 assert abs(np.mean(abs((levels[:,None]+1j*levels[None,:]).ravel())**2)-1)<1e-15
 N=200000
 for db in [0,2,4,6,8]:
  g=10**(db/10)
  tx=rng.integers(L,size=(N,2));sd=np.sqrt(1/(2*k*g))
  rx=levels[tx]+rng.normal(0,sd,size=tx.shape)
  est=np.searchsorted((levels[:-1]+levels[1:])/2,rx)
  bad=np.sum(bits[tx]!=bits[est],axis=(1,2));val=bad/k
  ber=float(np.mean(val));ref=float(exact(k,g));se=float(np.std(val,ddof=1)/np.sqrt(N))
  ci=[max(0,ber-1.96*se),min(1,ber+1.96*se)]
  z=(ber-ref)/se
  # Approximation CLT within-symbol dependence handled by per-symbol bit-error fraction.
  assert abs(z)<4.5
  mc.append(dict(k=k,db=db,errors=int(sum(bad)),bits=N*k,ber=ber,exact=ref,ci95=ci,z=z))
out['MC_seed']=834199;out['mc']=mc;out['exact_ber_501_checks_each']='PASS'
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2,ensure_ascii=False))
print(json.dumps(out,indent=2,ensure_ascii=False))
