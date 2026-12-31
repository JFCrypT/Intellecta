"""Independent verification of exact approved EP035-R05 trajectory and invariants."""
import json, hashlib
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from ep035_original.model3d import initial, rhs
p=Path(__file__).parent/'ep035_original'
z=np.load(p/'trajectories.npz')
t=z['t'];a=z['a'];b=z['b'];e=z['e'];te=z['te']
# Independent pairwise implementation using Newton III; no use of approved rhs for integration.
def f(t,y):
    r=y[:9].reshape(3,3);v=y[9:].reshape(3,3)
    q=np.zeros((3,3))
    for i,j in ((0,1),(0,2),(1,2)):
        d=r[j]-r[i];F=d/np.linalg.norm(d)**3
        q[i]+=F;q[j]-=F
    return np.r_[v.ravel(),q.ravel()]
def invariants(y):
    r=y[:,:9].reshape(-1,3,3);v=y[:,9:].reshape(-1,3,3)
    s=[np.linalg.norm(r[:,i]-r[:,j],axis=1)for i,j in ((0,1),(0,2),(1,2))]
    E=0.5*np.sum(v*v,axis=(1,2))-np.sum(1/np.array(s),axis=0)
    L=np.cross(r,v).sum(axis=1)
    return dict(min_distance=float(np.min(s)), energy_relative_drift=float(np.max(abs(E-E[0]))/abs(E[0])),
                momentum_max=float(np.max(np.linalg.norm(v.sum(1),axis=1))), 
                com_max=float(np.max(np.linalg.norm(r.mean(1),axis=1))),
                angular_momentum_drift=float(np.linalg.norm(L-L[0],axis=1).max()),
                z_ranges=np.ptp(r[:,:,2],axis=0).tolist(),
                xyz_singular_values=np.linalg.svd(r.reshape(-1,3),compute_uv=False).tolist())
q=dict(approved_trajectory_sha256=hashlib.sha256((p/'trajectories.npz').read_bytes()).hexdigest(), samples=1201,
       force_normalization="G=m1=m2=m3=1; adimensional; point masses",
       A_initial=a[0].tolist(), B_initial=b[0].tolist())
assert np.max(abs(a[0]-initial()))<1e-15 and np.max(abs(b[0]-initial(1e-4)))<1e-15
assert np.max(abs(b[0,9:]-a[0,9:]))<1e-15
assert np.allclose(b[0,:9]-a[0,:9],[1e-4,0,0,-1e-4,0,0,0,0,0],atol=1e-16,rtol=0)
for name,y in [('A',a),('B',b)]:
    q[name]=invariants(y)
    deferr=np.max([np.max(abs(rhs(tt,yy)-f(tt,yy))) for tt,yy in zip(t,y)])
    ref=solve_ivp(f,(0,24),y[0],t_eval=t,rtol=2e-13,atol=2e-14,method='RK45')
    assert ref.success
    q[name].update(rhs_pairwise_max_error=float(deferr), independent_RK45_max_error=float(np.max(abs(ref.y.T-y))))
    assert q[name]['independent_RK45_max_error']<1e-6 and q[name]['energy_relative_drift']<1e-8
    assert deferr<1e-12 and q[name]['min_distance']>.1 and min(q[name]['z_ranges'])>.6
D=np.linalg.norm(a[:,:9]-b[:,:9],axis=1)
q.update(D0=float(D[0]),D24=float(D[-1]),D24_D0=float(D[-1]/D[0]),
         eight_z_abs=float(abs(e[:,:9].reshape(-1,3,3)[:,:,2]).max()),
         eight_period=float(te[-1]),eight_closure=float(np.linalg.norm(e[-1]-e[0])),
         source_refs=["MIT 16.346 Astrodynamics lecture 01: https://ocw.mit.edu/courses/16-346-astrodynamics-fall-2008/resources/lec_01/",
                      "Chenciner & Montgomery Annals of Mathematics 152 (2000): https://annals.math.princeton.edu/articles/12364"])
assert abs(D[-1]/D[0]-2341.03093)<.001
assert q['eight_z_abs']==0 and q['eight_closure']<1e-5
q['verdict']='PASS; example demonstrates sensitivity, not general chaos proof'
Path('QA_EP035_PILOTO_V2.json').write_text(json.dumps(q,indent=2))
print(q['D24_D0'],q['A']['independent_RK45_max_error'],q['B']['independent_RK45_max_error'])
