"""Chequeos de parámetros y KCL para BJT lineal."""
import numpy as np
from math import isclose
def par(*r):return 1/sum(1/x for x in r)
def run():
 n=0
 def check(a,b):
  nonlocal n
  assert isclose(a,b,rel_tol=1e-11,abs_tol=1e-12),(a,b)
  n+=1
 for beta in (50,100,250):
  for ic in (.0005,.001,.004):
   gm=ic/.026;rp=beta/gm;re=.026/(ic*(1+1/beta));alpha=beta/(beta+1)
   for rc,rl,rs in ((2000,3000,500),(1200,1800,1000)):
    R=par(rc,rl)
    check(rp,(beta+1)*re);check(gm,alpha/re)
    # CE: with emitter ground; compare collector KCL, input relation.
    vc=np.linalg.solve([[1/R]],[-gm])[0]
    check(vc,-gm*R);check(1/rp,gm/beta)
    # unbypassed: solve unknown ve and vc with vb=1.
    ve,vc=np.linalg.solve([[1/rs+1/rp+gm,0],[-gm,1/R]],[1/rp+gm,-gm])
    check(vc,-beta*R/(rp+(beta+1)*rs));check(rp/(1-ve),rp+(beta+1)*rs)
    # CB: ve=1, vb=0, output via KCL
    vc=np.linalg.solve([[1/R]],[gm])[0];check(vc,gm*R);check(1/(gm+1/rp),re)
    # CC: vc=0, vb=1; solve emitter KCL
    ve=np.linalg.solve([[1/rs+1/rp+gm]],[1/rp+gm])[0];check(ve,rs/(rs+re))
    rg=2200
    # output test at ve=1, unknown base from source resistance + rp
    vb=np.linalg.solve([[1/rp+1/rg]],[1/rp])[0]
    zo=1/(1/rs+(1-vb)*(1/rp+gm))
    check(zo,par(rs,re+rg/(beta+1)))
    # Finite ro and RL: collector at AC ground, base driven by unit source.
    ro=30000; R_E=par(rs,rl,ro)
    ve=np.linalg.solve([[1/rs+1/rl+1/ro+1/rp+gm]],[1/rp+gm])[0]
    check(ve,R_E/(R_E+re))
    check(rp/(1-ve),(beta+1)*(R_E+re))
    # Output with load removed and finite ro at test voltage 1.
    io=1/rs+1/ro+(1-vb)*(1/rp+gm)
    check(1/io,par(rs,ro,re+rg/(beta+1)))
    # DC fixed base and divisor using independent KCL.
    VCC=12;VBE=.7;RB=470000;R1=100000;R2=22000
    ib=np.linalg.solve([[RB]],[VCC-VBE])[0]
    check(ib,(VCC-VBE)/RB)
    vbq,ibq=np.linalg.solve([[1/R1+1/R2,1],[1,-(beta+1)*rs]],[VCC/R1,VBE])
    check(ibq,(VCC*R2/(R1+R2)-VBE)/(par(R1,R2)+(beta+1)*rs))
 print(f"{n} verificaciones numéricas BJT correctas")
if __name__=="__main__":run()
