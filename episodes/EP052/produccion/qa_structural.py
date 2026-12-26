import numpy as np
E=200e9; A=np.array([100e-6,50e-6]); L=np.array([.5,.5]); P=1000.
K=np.zeros((3,3))
for i in range(2):
 K[i:i+2,i:i+2]+=E*A[i]/L[i]*np.array([[1,-1],[-1,1]])
U=np.r_[0,np.linalg.solve(K[1:,1:],np.array([0.,P]))]
sigma=E*np.diff(U)/L
assert np.allclose(K,1e6*np.array([[40,-40,0],[-40,60,-20],[0,-20,20]]))
assert np.allclose(U,[0,25e-6,75e-6])
assert np.allclose(sigma,[10e6,20e6])
assert np.allclose(sigma*A,P)
assert np.allclose(K@U,[-P,0,P])
assert np.allclose(.5*U@K@U,.5*P*U[-1])
assert np.allclose(np.diff(U),P*L/(E*A))
print('K=',K,'U=',U,'sigma=',sigma,'R=',K@U,'energy=',.5*U@K@U)
