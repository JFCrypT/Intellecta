import numpy as np
import json
from math import pi
# Independent numerical reference; source geometry uses A_s=(1−s)I+sA.
A=np.array([[3.,1.],[1.,3.]])
V=np.array([[1.,-1.],[1.,1.]])
l=np.array([4.,2.])
w=np.array([1.,0.])
M=np.diag([-2.,0.])
R=np.array([[0.,-1.],[1.,0.]])
assert np.array_equal(A@V,V*l)
assert np.array_equal(A@w,[3.,1.])
assert abs(np.linalg.det(np.column_stack([w,A@w]))-1)<1e-14
assert V[:,0]@V[:,1]==0
assert np.allclose(np.linalg.eigvalsh(A),[2,4])
assert np.allclose(np.linalg.svd(A)[1],[4,2])
theta=np.linspace(0,2*pi,10001)
unit=np.array([np.cos(theta),np.sin(theta)])
image=np.column_stack((3*unit[0]+unit[1],unit[0]+3*unit[1]))
# A^-1=(1/8)[[3,-1],[-1,3]]; transformed ellipse implicit equation (3x−y)^2+(−x+3y)^2=64.
xx,yy=image.T
ellipse=np.max(np.abs((3*xx-yy)**2+(-xx+3*yy)**2-64))
assert ellipse<1e-12
s=np.linspace(0,1,10001)
As=(1-s[:,None,None])*np.eye(2)+s[:,None,None]*A
expected1=(1+3*s[:,None])*V[:,0]
expected2=(1+s[:,None])*V[:,1]
actual1=As@V[:,0]; actual2=As@V[:,1]; actualw=As@w
err=max(np.max(np.abs(actual1-expected1)),np.max(np.abs(actual2-expected2)),np.max(np.abs(actualw-np.column_stack((1+2*s,s)))))
assert err<1e-14
angle=np.degrees(np.arctan2(*(A@w)[::-1]))
assert abs(angle-18.43494882292201)<1e-12
assert np.array_equal(M@np.array([1.,0.]),[-2,0]) and np.array_equal(M@np.array([0.,1.]),[0,0])
assert np.array_equal(R.T@R,np.eye(2))
assert np.max(np.abs(np.sum(unit*(R@unit),axis=0)))<1e-14
assert np.allclose(np.linalg.eigvals(R),[1j,-1j])
print(json.dumps({"matrix_A":A.tolist(),"Av1":(A@V[:,0]).tolist(),"Av2":(A@V[:,1]).tolist(),"Aw":(A@w).tolist(),"eigenvalues":[4,2],"generic_angle_deg":float(angle),"semiaxes":[4,2],"ellipse_samples":len(theta),"ellipse_implicit_max_abs_error":float(ellipse),"interpolation_samples":len(s),"interpolation_max_abs_error":float(err),"M_eigenvalues":[-2,0],"R_real_perpendicular_dot_max_abs_error":float(np.max(np.abs(np.sum(unit*(R@unit),axis=0)))),"R_eigenvalues_complex":["i","−i"],"status":"PASS"},indent=2))
