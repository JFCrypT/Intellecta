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
# Complex sum vs rational parallel identity, and product vs concatenated poles.
for n in (1,2,4,8):
    lo=signal.butter(n,w0,"lowpass",analog=True,output="zpk")
    hi=signal.butter(n,4*w0,"highpass",analog=True,output="zpk")
    # Evaluate in normalized variable to avoid ill-conditioning in coefficients.
    lz,lp,lk=signal.butter(n,1,"lowpass",analog=True,output="zpk")
    hz,hp,hk=signal.butter(n,4,"highpass",analog=True,output="zpk")
    ln,ld=signal.zpk2tf(lz,lp,lk);hn,hd=signal.zpk2tf(hz,hp,hk)
    rational=np.polyval(np.polyadd(np.polymul(ln,hd),np.polymul(hn,ld)),s/w0)/np.polyval(np.polymul(ld,hd),s/w0)
    summed=zpk(s,*lo)+zpk(s,*hi)
    report[f"paralelo_{n}+{n}"]=check(summed,rational)
    assert abs(zpk(np.array([1e-9j]),*lo)[0]+zpk(np.array([1e-9j]),*hi)[0]-1)<1e-8
    assert abs(zpk(np.array([2j*w0]),*lo)[0]+zpk(np.array([2j*w0]),*hi)[0]) < (1 if n==1 else .6)
    lp2=signal.butter(n,4*w0,"lowpass",analog=True,output="zpk")
    hp1=signal.butter(n,w0,"highpass",analog=True,output="zpk")
    combo=(np.concatenate([lp2[0],hp1[0]]),np.concatenate([lp2[1],hp1[1]]),lp2[2]*hp1[2])
    report[f"cascada_{n}+{n}"]=check(zpk(s,*lp2)*zpk(s,*hp1),zpk(s,*combo))
# Independent nodal KCL of each unity-gain Sallen-Key cell with arbitrary R/C.
def nodal(s,R1,R2,C1,C2,high):
    out=[]
    for x in s:
        a,b,g,k=(x*C1,x*C2,1/R1,1/R2) if high else (1/R1,1/R2,x*C1,x*C2)
        out.append(np.linalg.solve([[a+b+k,-b-k],[-b,b+g]],[a,0])[1])
    return np.array(out)
_,poles,_=signal.cheby1(4,3,1,analog=True,output="zpk")
sections=[(-2*p.real/abs(p)**2,1/abs(p)**2) for p in sorted([p for p in poles if p.imag>0],key=abs)]
fac=np.cosh(np.arccosh(np.sqrt((2*10**(.3)-1)/(10**(.3)-1)))/4)
sections=[(a*fac,b*fac**2) for a,b in sections]
assert np.allclose(sections,[(2.1853,5.5339),(.1964,1.2009)],atol=5e-5)
low=np.ones_like(s);high=np.ones_like(s)
for i,(a,b) in enumerate(sections,1):
    C1=1e-9;C2=8*b*C1/a**2;wl=4*w0
    delta=(a*C2)**2-4*b*C1*C2
    r1=(a*C2+np.sqrt(delta))/(2*wl*C1*C2)
    r2=(a*C2-np.sqrt(delta))/(2*wl*C1*C2)
    v=nodal(s,r1,r2,C1,C2,False)
    p=s/wl;report[f"cheby_PB_celda_{i}"]=check(v,1/(1+a*p+b*p*p));low*=v
    C=10e-9;r1=2/(w0*a*C);r2=a/(2*w0*b*C)
    v=nodal(s,r1,r2,C,C,True)
    p=s/w0;report[f"cheby_PA_celda_{i}"]=check(v,p*p/(p*p+a*p+b));high*=v
for n,x,bt,w in [(4,low,"lowpass",4*w0),(4,high,"highpass",w0)]:
    z,p,k=signal.cheby1(n,3,w*fac if bt=="highpass" else w/fac,bt,analog=True,output="zpk")
    report["cheby_unity_"+bt]=check(x,zpk(s,z,p,k*10**(3/20)))
z1,p1,k1=signal.cheby1(4,3,4*w0/fac,"lowpass",analog=True,output="zpk")
z2,p2,k2=signal.cheby1(4,3,w0*fac,"highpass",analog=True,output="zpk")
report["cheby_cascada_8"]=check(low*high,zpk(s,np.concatenate([z1,z2]),np.concatenate([p1,p2]),k1*k2*10**(6/20)))
# format and max 8MB; headers from template.
files=sorted(o.glob("CS001_[0-9][0-9].png"));assert len(files)==10
manifest={}
for path in files:
    im=Image.open(path);im.verify();assert im.size==(1080,1350) and path.stat().st_size<8_000_000
    manifest[path.name]={"bytes":path.stat().st_size,"sha256":hashlib.sha256(path.read_bytes()).hexdigest()}
(o/"QA_NUMERICO.json").write_text(json.dumps({"pruebas":len(report),"error_absoluto_max":max(report.values()),"diferencias":report},indent=2)+"\n")
(o/"MANIFEST_REVISION.json").write_text(json.dumps({"id":"CS001","version":"v3.0","estado":"candidata para aprobación visual; no publicar","archivos":[{"nombre":k,**v} for k,v in manifest.items()],"formato":"1080x1350 RGB PNG","auditoria":"Ver QA.md y QA_NUMERICO.json"},ensure_ascii=False,indent=2)+"\n")
print(len(report),"comparaciones numéricas correctas; error máximo",max(report.values()),"; 10 PNG verificados.")
