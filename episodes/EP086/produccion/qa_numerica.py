import numpy as np
from modelo_2r import fk,ik,jac,trajectory,L1,L2
rng=np.random.default_rng(73)
Q=rng.uniform(-np.pi,np.pi,(250,2))
eps=1e-6
maxerr=0.; maxdet=0.; maxjac=0.
for q in Q:
 p=fk(q)
 for rama in (1,-1):
  maxerr=max(maxerr,np.linalg.norm(fk(ik(p,rama))-p))
 j=jac(q)
 jfd=np.column_stack([(fk(q+eps*np.eye(2)[i])-fk(q-eps*np.eye(2)[i]))/(2*eps) for i in range(2)])
 maxjac=max(maxjac,np.abs(j-jfd).max())
 maxdet=max(maxdet,abs(np.linalg.det(j)-L1*L2*np.sin(q[1])))
assert maxerr<1e-12 and maxjac<1e-8 and maxdet<1e-12
np.testing.assert_allclose(fk([0,np.pi/2]),[.20,.15],atol=1e-15)
np.testing.assert_allclose(np.rad2deg(ik([.20,.15],1)),[0,90],atol=1e-12)
np.testing.assert_allclose(np.rad2deg(ik([.20,.15],-1)),[73.73979529168804,-90],atol=1e-12)
np.testing.assert_allclose(jac([0,np.pi/2])@[.1,.2],[-.045,.020],atol=1e-15)
for q2 in (0,np.pi,-np.pi):
 assert abs(np.linalg.det(jac([.4,q2])))<1e-12
for p in ([0,0],[.4,0]):
 try:ik(p)
 except ValueError:pass
 else:raise AssertionError('alcance')
for sign in (0,2,-2,0.5):
 try:ik([.2,.15],sign)
 except ValueError:pass
 else:raise AssertionError("sign")
P,Q,R,err=trajectory()
determinantes=np.array([np.linalg.det(jac(q)) for q in Q])
assert err.max()<1e-12 and determinantes.min()>0
print(f'250 configuraciones, 500 ramas: error FK/IK máximo={maxerr:.3e} m; Jacobiano diferencias centrales={maxjac:.3e}; determinante={maxdet:.3e}.')
print(f'100 muestras trayectoria, error máximo={err.max():.3e} m; det J mínimo={determinantes.min():.6g} m²/rad².')
print('Ejemplo posición, ambas ramas, velocidad, fronteras singulares y fuera de alcance: PASS.')
