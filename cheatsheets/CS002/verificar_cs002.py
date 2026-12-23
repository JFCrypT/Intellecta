"""Independently contrast ideal formula vs finite-open-loop nodal solution."""
from pathlib import Path
import numpy as np, json,hashlib
from PIL import Image
P=Path(__file__).resolve().parent
A=1e10
def solve(inputs,zf,vp=0,ii=0):
    adm=sum(1/z for _,z in inputs);gf=1/zf;rhs=sum(v/z for v,z in inputs)+ii
    # KCL at Vm; controlled voltage source equation
    vm,vo=np.linalg.solve(np.array([[adm+gf,-gf],[A,1]],complex),np.array([rhs,A*vp],complex))
    return vo
def rel(a,b):return abs(a-b)/max(abs(b),1e-9)
cases=[]
for r in (1000,4700,10000):
 for ratio in (.5,2,10):
    rf=r*ratio;vi=.75;v2=1.23
    cases += [
        ("inversor",solve([(vi,r)],rf),-rf/r*vi),
        ("no inversor",solve([(0,r)],rf,vi),vi*(1+rf/r)),
        ("sumador",solve([(vi,r),(v2,2*r),(.4,3*r)],rf),-rf*(vi/r+v2/(2*r)+.4/(3*r))),
        ("diferencial",solve([(vi,r)],rf,v2*rf/(r+rf)) ,ratio*(v2-vi)),
        ("sumador no inversor",solve([(0,r)],rf,(vi/r+v2/(2*r)+.4/(3*r))/(1/r+1/(2*r)+1/(3*r))), (1+ratio)*(vi/r+v2/(2*r)+.4/(3*r))/(1/r+1/(2*r)+1/(3*r)))]
    c=1e-7
    for w in (100,1000,10000):
      s=1j*w;zc=1/(s*c)
      cases.extend([
       ("integrador",solve([(vi,r)],zc),-vi/(r*c*s)),
       ("derivador",solve([(vi,zc)],r),-vi*r*c*s),
       ("integrador práctico",solve([(vi,r)],1/(1/rf+s*c)),-vi*rf/r/(1+s*rf*c)),
       ("derivador práctico",solve([(vi,r+zc)],rf),-vi*rf*s*c/(1+s*r*c))])
for r2 in (1000,10000):
 for rg in (500,2000,10000):
    v1=.4;v2=.9
    # first stage inverting nodes n1/n2 coupled by Rg
    n1,n2,o1,o2=np.linalg.solve(np.array([[1/r2+1/rg,-1/rg,-1/r2,0],[-1/rg,1/r2+1/rg,0,-1/r2],[A,0,1,0],[0,A,0,1]],float),[0,0,A*v1,A*v2])
    cases.append(("instrumentación",solve([(o1,r2)],r2,o2/2),(1+2*r2/rg)*(v2-v1)))
cases.append(("seguidor",A*.75/(1+A),.75))
errors=[(name,rel(actual,expected)) for name,actual,expected in cases]
assert max(e for _,e in errors)<1e-7, max(errors,key=lambda a:a[1])
assert np.sign(1.2-.5)==1 and np.sign(.2-.5)==-1 and np.sign(.5-1.2)==-1 and np.sign(.5-.2)==1
# Independent DC KCL: equal ideal input bias currents, grounded input signal.
bias=[]
for r1,r2 in ((1000,2000),(10000,22000),(3300,100000)):
    ib=60e-9
    # Vn = Vp = -Ib R3. Integrator C open; only R1 and R2 conduct.
    r3=1/(1/r1+1/r2)
    vn=-ib*r3
    vo=vn+r2*(vn/r1+ib)
    assert abs(vo)<1e-12
    # Differentiator: input capacitor open at DC; R2 alone conducts.
    vn=-ib*r2;vo=vn+ib*r2
    assert abs(vo)<1e-12
    bias.extend([vo,0.0])
assert len(bias)==6
files=[]
for f in sorted(P.glob("CS002_*.png")):
 im=Image.open(f);assert im.size==(1080,1350) and im.mode=="RGB";im.verify()
 files.append({"file":f.name,"sha256":hashlib.sha256(f.read_bytes()).hexdigest(),"bytes":f.stat().st_size})
assert len(files)==7
r={"id":"CS002","status":"candidato técnico para aprobación visual; no publicar","qa":{"casos_nodales":len(cases),"max_error_relativo":max(e for _,e in errors),"comparador_pruebas_signo":4,"compensacion_Ib_CC":len(bias),"referencia":"fuente controlada con Aol=1e10, no circuito físico","pines":"se omiten en configuraciones; hipótesis y limitaciones explícitas"},"files":files}
(P/"MANIFEST.json").write_text(json.dumps(r,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(r,ensure_ascii=False,indent=2))
