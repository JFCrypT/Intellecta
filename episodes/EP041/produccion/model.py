"""Ejemplo reproducible: orden, producto tensorial, contracción y tensión."""
import numpy as np
a=np.array([1,2])
b=np.array([3,4])
c=np.array([1,2])
M=np.outer(a,b)
T=np.einsum('ij,k->ijk',M,c)
R=np.einsum('ijk,k->ij',T,c)
S=np.diag([6.,2.])
theta=np.pi/4
Q=np.array([[np.cos(theta),np.sin(theta)],[-np.sin(theta),np.cos(theta)]])
Srot=Q@S@Q.T
n=np.array([1.,0.])
assert np.array_equal(M,[[3,4],[6,8]])
assert T.shape==(2,2,2)
assert np.array_equal(T[:,:,0],M) and np.array_equal(T[:,:,1],2*M)
assert np.array_equal(R,[[15,20],[30,40]])
assert np.allclose(Srot,[[4,-2],[-2,4]])
assert np.allclose(Srot@(Q@n),Q@(S@n))
assert np.allclose(np.linalg.eigvalsh(Srot),[2,6])
if __name__=='__main__':
    print('M=',M.tolist(),'T=',T.tolist(),'R=',R.tolist())
    print('Srot=',Srot.round(12).tolist(),'traccion=',(S@n).tolist())
    print('PASS')
