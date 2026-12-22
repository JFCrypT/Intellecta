"""Recalcula los ejemplos de CS001 sin depender de las imágenes."""
import numpy as np
from scipy import signal
from pathlib import Path
import json, math, hashlib
from PIL import Image
o=Path(__file__).resolve().parent
f=np.geomspace(10,100000,1601);s=2j*np.pi*f;w0=2*np.pi*1000;C=10e-9;R=1/(w0*C)
def zpk(s,z,p,k):
    return k*np.prod(s[:,None]-z,axis=1)/np.prod(s[:,None]-p,axis=1)
def check(a,b):
    err=float(np.max(np.abs(a-b)))
    assert err<1e-10,err;return err
def sk(s,R,C,Q,high=False):
    # Nodal analysis with Vb=Vo for unity-gain follower. Conductance form.
    g1=s*C if high else np.ones_like(s)/R
    g2=g1
    gg=np.ones_like(s)/(2*Q*R) if high else s*C/(2*Q)
    gf=np.ones_like(s)/(R/(2*Q)) if high else s*(2*Q*C)
    out=[]
    for a,b,c,d in zip(g1,g2,gg,gf):
        M=np.array([[a+b+d,-b-d],[-b,b+c]],complex)
        x=np.linalg.solve(M,[a,0]);out.append(x[1])
    return np.array(out)
def sv(s,wi,Q):
    # KCL A1: H = B/Q - Vi - L. Inverting integrators A2/A3.
    out=[]
    for pp in s/wi:
        out.append(np.linalg.solve([[1,-1/Q,1],[1,pp,0],[0,1,pp]],[-1,0,0]))
    return np.array(out).T
def biquad_params(p):return sorted((abs(x),abs(x)/(-2*x.real)) for x in p if x.imag>0)
report={}
# first order cutoff and 2nd SK
for Q in [1/np.sqrt(2),.5411961,1.306563, .5097956,.6013449,.8999762,2.5629154]:
    for hp in [False,True]:
        a=sk(s,R,C,Q,hp);p=s/w0;expected=(p*p if hp else 1)/(p*p+p/Q+1)
        report[f"SK_{hp}_{Q}"]=check(a,expected)
# Compare complete Butterworth cascades (all section outputs unity-normalized).
for n in [2,4,8]:
    for hp in [False,True]:
        z,p,k=signal.butter(n,w0,'highpass' if hp else 'lowpass',analog=True,output='zpk')
        v=np.ones_like(s)
        for om,q in biquad_params(p):v*=sk(s,1/(om*C),C,q,hp)
        report[f"butter_n{n}_HP{hp}"]=check(v,zpk(s,z,p,k))
# Course unity-gain band-pass nodal equations in normalized p=sRC.
# a: input resistance, 1/R feedback resistor, shunt C, series C to b.
p=s/(1/(10e3*10e-9))
bp=[];bs=[]
for x in p:
    bp.append(np.linalg.solve([[2+2*x,-1-x],[-x,x+.5]],[1,0])[1])
    # twin T: midpoint of R, midpoint of C, common output.
    bs.append(np.linalg.solve([[2+2*x,0,-1-2*x],[0,2*x+2,-x],[-1,-x,1+x]],[1,x,0])[2])
bp=np.array(bp);bs=np.array(bs)
# Verify against closed form derived from independent nodal equations.
report["BP_SK_2"]=check(bp,p/(p*p+2*p+1))
report["BS_SK_2"]=check(bs,(p*p+1)/(p*p+2*p+1))
# Course bandpass cascade with noncoincident cutoffs and additive order.
for n in [1,2,4]:
    lo=signal.butter(n,2*w0,"lowpass",analog=True,output="zpk")
    hi=signal.butter(n,.5*w0,"highpass",analog=True,output="zpk")
    combo=(*[np.concatenate([lo[i],hi[i]]) for i in (0,1)],lo[2]*hi[2])
    actual=zpk(s,*lo)*zpk(s,*hi);expected=zpk(s,*combo)
    assert len(combo[1])==2*n
    report[f"LP_HP_orden{2*n}"]=check(actual,expected)
    report[f"notch_cascada_orden{2*n}"]=check(bs**n,((p*p+1)/(p*p+2*p+1))**n)
# Chebyshev I attenuation stage scaling, normalized to 0 dB max passband.
for n in [4,8]:
    z,p,k=signal.cheby1(n,1,w0,analog=True,output='zpk')
    v=np.ones_like(s)
    for om,q in biquad_params(p):v*=sk(s,1/(om*C),C,q)
    v*=10**(-1/20)
    report[f"cheby1_lp_{n}"]=check(v,zpk(s,z,p,k))
# format and max 8MB; headers from template.
files=sorted(o.glob("CS001_[0-9][0-9].png"));assert len(files)==10
manifest={}
for path in files:
    im=Image.open(path);im.verify();assert im.size==(1080,1350) and path.stat().st_size<8_000_000
    manifest[path.name]={"bytes":path.stat().st_size,"sha256":hashlib.sha256(path.read_bytes()).hexdigest()}
(o/"QA_NUMERICO.json").write_text(json.dumps({"pruebas":len(report),"error_absoluto_max":max(report.values()),"diferencias":report},indent=2)+"\n")
(o/"MANIFEST.json").write_text(json.dumps({"id":"CS001","estado":"candidato privado para aprobación","version":"v2-catedra","archivos":manifest},indent=2)+"\n")
print(len(report),"comparaciones numéricas correctas; error máximo",max(report.values()),"; 10 PNG verificados.")
