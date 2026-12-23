"""Chequeos independientes KCL y equivalencia Thévenin seguidor FET."""
import numpy as np
from math import isclose
def par(*r):return 1/sum(1/x for x in r)
def run():
 n=0
 def check(a,b):
  nonlocal n
  assert isclose(a,b,rel_tol=1e-11,abs_tol=1e-12),(a,b);n+=1
 for gm in (.001,.004,.012):
  for rd in (10000,50000,200000):
   for R in (1000,3300,10000):
    # CS source at ground, vg=1
    vc=np.linalg.solve([[1/R+1/rd]],[-gm])[0];check(vc,-gm*par(R,rd))
    # CG with rd neglected: vg=0, vs=1, drain at R to ground
    vc=np.linalg.solve([[1/R]],[gm])[0];check(vc,gm*R)
    # CD with vd=0, solve KCL at source
    vs=np.linalg.solve([[1/R+1/rd+gm]],[gm])[0]
    check(vs,gm*par(R,rd)/(1+gm*par(R,rd)))
    mu=gm*rd;check(vs,(mu/(mu+1))*R/(R+rd/(mu+1)))
    check(1/(1/R+1/rd+gm),par(R,rd,1/gm))
    # CS source degeneration, rd neglected: solve two KCL equations
    vs,vc=np.linalg.solve([[1/R+gm,0],[-gm,1/R]],[gm,-gm])
    check(vc,-gm*R/(1+gm*R))
    # JFET follower driving BJT h model. Without shunt networks.
    hie=2600; hfe=100
    vb,ve=np.linalg.solve([[1/rd+gm+1/hie,-1/hie],[-(hfe+1)/hie,1/R+(hfe+1)/hie]],[gm,0])
    av=mu*(hfe+1)*R/(rd+(mu+1)*(hie+(hfe+1)*R))
    check(ve,av)
    # Output test: vi=0, RE removed, ve=1.
    vb=np.linalg.solve([[1/rd+gm+1/hie]],[1/hie])[0]
    io=(hfe+1)*(1-vb)/hie
    check(1/io,(rd+(mu+1)*hie)/((mu+1)*(hfe+1)))
 print(f"{n} verificaciones numéricas FET correctas")
if __name__=="__main__":run()
