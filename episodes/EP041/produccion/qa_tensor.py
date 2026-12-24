import numpy as np
from model import S,Q,Srot
rng=np.random.default_rng(410)
maxerr=0.
for _ in range(100):
    a,b,c=rng.integers(-20,20,(3,2))
    t=np.einsum('ij,k->ijk',np.outer(a,b),c)
    ref=np.array([[[a[i]*b[j]*c[k] for k in range(2)] for j in range(2)] for i in range(2)])
    assert np.array_equal(ref,t)
    r=np.einsum('ijk,k->ij',t,c)
    assert np.array_equal(r,np.array([[sum(ref[i,j,k]*c[k] for k in range(2)) for j in range(2)] for i in range(2)]))
    n=rng.normal(size=2); n/=np.linalg.norm(n)
    e=np.max(np.abs(Srot@(Q@n)-Q@(S@n)));maxerr=max(e,maxerr)
    assert e<1e-12
print('100 products and contractions exact; 100 traction invariances; max error',maxerr)
print('trace',np.trace(S),np.trace(Srot),'det',np.linalg.det(S),np.linalg.det(Srot))
