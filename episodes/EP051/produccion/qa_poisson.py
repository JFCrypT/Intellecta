"""Independent P1 Poisson test, f=8, homogeneous Dirichlet, unit interval."""
import json
from pathlib import Path
import numpy as np
def check():
 r=[]
 for n in [2,4,8,16,32]:
  h=1/n; K=np.zeros((n+1,n+1)); F=np.zeros(n+1)
  for e in range(n):
   K[e:e+2,e:e+2]+=np.array([[1,-1],[-1,1]])/h
   F[e:e+2]+=4*h
  u=np.r_[0,np.linalg.solve(K[1:-1,1:-1],F[1:-1]),0]
  x=np.linspace(0,1,n+1); exact=4*x*(1-x)
  err=np.max(abs(u-exact)); mid=(x[:-1]+x[1:])/2
  errmid=np.max(abs(4*mid*(1-mid)-(u[:-1]+u[1:])/2))
  assert err<1e-10 and abs(errmid-h*h)<1e-10
  assert np.all(np.linalg.eigvalsh(K[1:-1,1:-1])>0)
  r.append(dict(n=n,max_nodal_error=float(err),max_midpoint_error=float(errmid),expected=h*h))
 return r
if __name__=='__main__':print(json.dumps(check(),indent=2))
