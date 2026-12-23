"""Verificación independiente de resultados numéricos, no de ejecución Octave."""
import json, math
from pathlib import Path
import numpy as np
from scipy.signal import TransferFunction, step
from scipy.integrate import solve_ivp
from PIL import Image
import hashlib

HERE=Path(__file__).parent
tau=.1
t=np.linspace(0,.5,501)
_,yr=step(TransferFunction([1],[tau,1]),T=t)
ya=1-np.exp(-t/tau)
assert np.max(abs(yr-ya))<1e-12
assert np.allclose(np.roots([tau,1]),[-10])
assert abs(20*np.log10(abs(1/(1+1j)))+10*np.log10(2))<1e-12
assert np.isclose(np.angle(1/(1+1j),deg=True),-45)
fc=1/(2*np.pi*tau)
# Independent KVL model RLC: L di/dt=1-Ri-vc; C dvc/dt=i.
R,L,C=20.,.1,100e-6
t=np.linspace(0,.08,801)
p=np.roots([L*C,R*C,1])
assert np.allclose(np.sort_complex(p),np.sort_complex([-100-300j,-100+300j]))
_,y2=step(TransferFunction([1],[L*C,R*C,1]),T=t)
sol=solve_ivp(lambda t,x: [(1-R*x[0]-x[1])/L,x[0]/C],(0,t[-1]),[0,0],t_eval=t,rtol=1e-10,atol=1e-12)
assert np.max(abs(y2-sol.y[1]))<1e-8
wn=1/math.sqrt(L*C); xi=R/(2*L*wn)
# Feedback 1/(s(s+2)), with proportional controller k.
t=np.linspace(0,8,801); gaincheck={}
for k in [.5,2,8]:
 p=np.roots([1,2,k]); assert np.all(np.real(p)<0)
 _,y=step(TransferFunction([k],[1,2,k]),T=t)
 sol=solve_ivp(lambda t,x:[x[1], k*(1-x[0])-2*x[1]],(0,t[-1]),[0,0],t_eval=t,rtol=1e-10,atol=1e-12)
 assert np.max(abs(y-sol.y[0]))<1e-8
 gaincheck[str(k)]={"polos":[[float(z.real),float(z.imag)] for z in p],"sobreimpulso_muestreado_pct":float(max(0,(y.max()-1)*100))}
# Compare cada par nativo de rlocus con las raíces de la ecuación característica.
d=np.loadtxt(HERE/'rlocus_octave.tsv',delimiter='\t')
q1=d[:,1]+1j*d[:,2]; q2=d[:,3]+1j*d[:,4]
assert len(d)>=100 and np.all(np.diff(d[:,0])>=-1e-12)
assert np.isclose(d[0,0],0) and len(np.where(abs(d[:,0]-1)<1e-12)[0])>=1
roots_errors=[]
for k,a,b in zip(d[:,0],q1,q2):
 p=np.roots([1,2,k])
 roots_errors.append(min(max(abs(a-p[0]),abs(b-p[1])),max(abs(a-p[1]),abs(b-p[0]))))
assert max(roots_errors)<1e-6
assert np.max(abs(q1*q1+2*q1+d[:,0]))<1e-12
assert np.max(abs(q2*q2+2*q2+d[:,0]))<1e-12
# Comprobar las condiciones de fase y módulo para todos los puntos no iniciales.
valid=d[:,0]>1e-12
GH1=1/(q1[valid]*(q1[valid]+2))
GH2=1/(q2[valid]*(q2[valid]+2))
phase_error=max(np.max(abs(GH1/abs(GH1)+1)),np.max(abs(GH2/abs(GH2)+1)))
mod_error=max(np.max(abs(1/abs(GH1)-d[valid,0])),np.max(abs(1/abs(GH2)-d[valid,0])))
assert phase_error<1e-12 and mod_error<1e-12
z=-1+1j
assert abs(np.angle(z,deg=True)-135)<1e-12 and abs(np.angle(z+2,deg=True)-45)<1e-12
assert abs(abs(z)*abs(z+2)-2)<1e-12
assert np.isclose(abs((-1)*(-1+2)),1)
assert np.isclose(abs((-1+1j*np.sqrt(7))*(1+1j*np.sqrt(7))),8)
for k in [.5,1,2,8]:
 pol=np.roots([1,2,k])
 assert np.all(np.real(pol)<0)
 if k==1: assert np.allclose(pol,[-1,-1])
 if k>1: assert np.allclose(np.real(pol),[-1,-1])
m=json.loads((HERE/'MANIFEST_REVISION.json').read_text())
for f in m['archivos']:
 p=HERE/f['nombre']
 with Image.open(p) as im:
  assert im.size==(1080,1350) and im.mode=='RGB'
  im.verify()
 assert hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256']
 assert p.stat().st_size==f['bytes']
report={'status':'PASS','runtime_octave':'GNU Octave 9.4.0 + Control 4.1.1: script headless verificar_octave.m, todas las aserciones PASS; exit code 0; ejecución de ventanas gráficas no comprobada. Ver QA_OCTAVE_NATIVE.txt.','RC':{'tau_s':tau,'fc_Hz':fc,'max_error_escalon':float(np.max(abs(yr-ya)))},'RLC':{'wn_rad_s':wn,'xi':xi,'sobreimpulso_pct':float((y2.max()-1)*100)},'feedback':gaincheck,'rlocus':{'pares_nativos':len(d),'ganancia_min':float(d[0,0]),'ganancia_max_muestreada':float(d[-1,0]),'max_error_raices':float(max(roots_errors)),'ruptura_K':1.0,'max_error_fase_unitaria':float(phase_error),'max_error_modulo':float(mod_error)},'pngs':len(m['archivos'])}
(HERE/'QA.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(report,indent=2,ensure_ascii=False))
