import numpy as np
H = np.array([[1,1],[1,-1]])
H = H / np.sqrt(2)
CX = np.eye(4)[[0,1,3,2]]
z = np.array([1,0,0,0])
psi = CX @ np.kron(H,np.eye(2)) @ z
print(np.abs(psi)**2)
assert np.allclose(np.abs(psi)**2,[.5,0,0,.5])
