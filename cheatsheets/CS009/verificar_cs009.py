"""Independent numerical verification: ODE integration and analytical responses."""
from pathlib import Path
import numpy as np,json,hashlib
from scipy.integrate import solve_ivp
from scipy.signal import TransferFunction, step
from PIL import Image
P=Path(__file__).resolve().parent
t=np.linspace(0,5,501)
# dimensionless τ=1, unit step. Solve charge/discharge as first-order ODEs.
errors=[]
for vf,v0 in ((1,0),(0,1),(1,.3),(.4,1.2)):
    expected=vf+(v0-vf)*np.exp(-t)
    sim=solve_ivp(lambda t,y:[vf-y[0]],(0,5),[v0],t_eval=t,rtol=1e-11,atol=1e-12).y[0]
    errors.append(float(np.max(np.abs(expected-sim))))
assert max(errors)<1e-9
assert abs(1-np.exp(-1)-.6321205588)<1e-9
# RC and RL examples, unit consistency.
assert 1e4*100e-6==1
assert abs(.1/10-.01)<1e-12
# compare exact plotted expressions with numerical state-space step integration using equivalent normalized system
tt=np.linspace(0,40,1001)
def analytical(z,t):
    if z==0:return 1-np.cos(t)
    if z==1:return 1-(1+t)*np.exp(-t)
    if z<1:
        w=np.sqrt(1-z*z)
        return 1-np.exp(-z*t)*(np.cos(w*t)+z/w*np.sin(w*t))
    p=-z+np.sqrt(z*z-1);q=-z-np.sqrt(z*z-1)
    return 1+(q*np.exp(p*t)-p*np.exp(q*t))/(p-q)
e2=[]
for z in (0,.25,1,4):
    _,sim=step(TransferFunction([1],[1,2*z,1]),T=tt)
    an=analytical(z,tt)
    e2.append(float(np.max(np.abs(an-sim))))
    poles=np.roots([1,2*z,1])
    if z==0:assert np.allclose(poles.real,0)
    elif z<1:assert np.all(poles.real<0) and np.all(np.abs(poles.imag)>0)
    elif z==1:assert np.allclose(poles,-1)
    else:assert np.all(poles.real<0) and np.allclose(poles.imag,0)
assert max(e2)<1e-10
L=.1;C=100e-6;wn=1/np.sqrt(L*C);rcrit=2*np.sqrt(L/C);R=[z*rcrit for z in (.25,1,4)]
assert [round(v,2) for v in [wn,rcrit,*R]]==[316.23,63.25,15.81,63.25,252.98]
# RLC paralelo natural: KCL e inductor dan matriz de estado [v, iL].
parallel=[]
for r in (5, .5*np.sqrt(L/C),100):
    mat=np.array([[-1/(r*C),-1/C],[1/L,0]])
    poles=np.linalg.eigvals(mat)
    alpha=1/(2*r*C)
    expect=np.roots([1,2*alpha,1/(L*C)])
    assert np.allclose(np.sort_complex(poles),np.sort_complex(expect),atol=1e-4)
    parallel.append(r)
files=[]
for f in sorted(P.glob("CS009_*.png")):
 im=Image.open(f);assert im.size==(1080,1350) and im.mode=="RGB";im.verify()
 files.append({"file":f.name,"sha256":hashlib.sha256(f.read_bytes()).hexdigest(),"bytes":f.stat().st_size})
assert len(files)==6
r={"id":"CS009","status":"candidato técnico para aprobación visual; no publicar","qa":{"casos_edo_primer_orden":len(errors),"error_max_edo":max(errors),"casos_rlc":len(e2),"casos_polos_paralelo":len(parallel),"error_max_rlc":max(e2),"wn_rad_s":wn,"Rcrit_ohm":rcrit,"R_ohm":R,"hipotesis":"circuitos RLC ideales serie/paralelo; transferencia CI=0; sin validación física"},"files":files}
(P/"MANIFEST.json").write_text(json.dumps(r,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(r,ensure_ascii=False,indent=2))
