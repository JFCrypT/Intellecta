"""Independent stationary P1 1D conduction convergence."""
import numpy as np
for n in (2,4,8,16,32):
 h=1./n;x=np.linspace(0,1,n+1)
 D=np.zeros((n,n+1))
 for i in range(n):D[i,i]=-1/h;D[i,i+1]=1/h
 K=10*h*D.T@D;F=np.full(n+1,800*h);F[[0,-1]]=400*h
 free=np.arange(1,n);known=np.array([0,n]);T=np.full(n+1,20.)
 T[free]=np.linalg.solve(K[np.ix_(free,free)],F[free]-K[np.ix_(free,known)]@T[known])
 exact=20+40*x*(1-x)
 assert np.max(abs(T-exact))<1e-10
 mids=.5*(x[1:]+x[:-1]);err=np.max(abs(20+40*mids*(1-mids)-.5*(T[:-1]+T[1:])))
 assert np.isclose(err,10*h*h,rtol=1e-9)
 assert np.all(np.linalg.eigvalsh(K[np.ix_(free,free)])>0)
 print(n,T,err)
