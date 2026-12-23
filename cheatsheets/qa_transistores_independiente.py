import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(2026)
def par(*r):return 1/sum(1/x for x in r)
def close(a,b):assert np.allclose(a,b,atol=1e-10,rtol=1e-8),(a,b)
counts=[0,0,0]
for _ in range(100):
 R,L,C=rng.uniform(10,500),rng.uniform(.01,.2),rng.uniform(1e-6,2e-4)
 # Natural poles from state matrix, both physical circuits.
 for A,alpha in [(np.array([[-R/L,-1/L],[1/C,0]]),R/(2*L)),(np.array([[0,1/L],[-1/C,-1/(R*C)]]),1/(2*R*C))]:
  close(np.trace(A),-2*alpha);close(np.linalg.det(A),1/(L*C));counts[0]+=2
 # DC/AC BJT with finite ro, all grounded collectors only.
 gm,beta,ro=rng.uniform(.005,.1),rng.uniform(50,250),rng.uniform(1e4,1e5)
 rp=beta/gm;re=rp/(beta+1);RC,RE,RL,RB,Rg=rng.uniform(100,5000,5)
 Rce=par(RC,RL,ro);vc=np.linalg.solve([[1/RC+1/RL+1/ro]],[-gm])[0]
 close(vc,-gm*Rce)
 ve=np.linalg.solve([[1/RE+1/RL+1/ro+1/rp+gm]],[gm+1/rp])[0]
 Ree=par(RE,RL,ro);close(ve,Ree/(Ree+re));close(par(RB,rp/(1-ve)),par(RB,(beta+1)*(Ree+re)))
 vb=np.linalg.solve([[1/RB+1/Rg+1/rp]],[1/rp])[0]
 i=1/RE+1/ro+(1-vb)*(gm+1/rp);close(1/i,par(RE,ro,re+par(RB,Rg)/(beta+1)))
 # unbypassed CE ro->infinity
 ve=1*(gm+1/rp)/(1/RE+gm+1/rp);vc=-gm*(1-ve)*par(RC,RL)
 close(vc,-beta*par(RC,RL)/(rp+(beta+1)*RE))
 counts[1]+=5
 # FET & 2-stage actual KCL for ideal gate excitation.
 gm=rng.uniform(.001,.02);rd=rng.uniform(2e4,1e5);hie=rng.uniform(500,5000);hfe=rng.uniform(50,250)
 RS=rng.uniform(500,5000);mu=gm*rd
 v=np.linalg.solve([[gm+1/rd+1/RS]],[gm])[0]
 close(v,(mu/(mu+1))*RS/(rd/(mu+1)+RS))
 close(v,gm*par(RS,rd)/(1+gm*par(RS,rd)))
 vb,ve=np.linalg.solve([[1/rd+gm+1/hie,-1/hie],[-(hfe+1)/hie,1/RE+(hfe+1)/hie]],[gm,0])
 close(ve,mu*(hfe+1)*RE/(rd+(mu+1)*(hie+(hfe+1)*RE)))
 vb=np.linalg.solve([[1/rd+gm+1/hie]],[1/hie])[0]
 close(hie/((hfe+1)*(1-vb)),(rd+(mu+1)*hie)/((mu+1)*(hfe+1)))
 counts[2]+=4
print('Chequeos independientes por estado/KCL:',counts,'total',sum(counts))
