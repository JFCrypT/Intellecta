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
# State variable, verify example f0=1591.55 Hz and normalized Q
wi=1/(10e3*10e-9);H,B,L=sv(s,wi,1)
p=s/wi;D=p*p+p+1
report['BP_orden2']=check(B,p/D);report['BS_orden2']=check(-H-L,(p*p+1)/D)
# BP and BS stages from lowpass prototype n=2,4. Use weighted notch and G specified.
for n in [2,4]:
    for bt in ['bandpass','bandstop']:
        z,p,k=signal.butter(n,[.5*w0,2*w0],bt,analog=True,output='zpk')
        v=np.ones_like(s)
        for om,q in biquad_params(p):
            assert q>1/3
            Rtop=(3*q-1)*1e4; c=1/(om*1e4)
            assert np.isclose(1/(1e4*c),om) and np.isclose((1+Rtop/1e4)/3,q)
            H,B,L=sv(s,om,q);v*=B if bt=='bandpass' else -H-(w0/om)**2*L
        if bt=='bandpass':v*=1.5**n
        report[f"{bt}_orden{2*n}"]=check(v,zpk(s,z,p,k))
        _,h=signal.freqs_zpk(z,p,k,worN=np.array([.5*w0,2*w0]))
        assert np.allclose(20*np.log10(abs(h)),-3.0102999566,atol=1e-8)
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
(o/"MANIFEST.json").write_text(json.dumps({"id":"CS001","estado":"candidato privado para aprobación","version":"v1","archivos":manifest},indent=2)+"\n")
print(len(report),"comparaciones numéricas correctas; error máximo",max(report.values()),"; 10 PNG verificados.")
