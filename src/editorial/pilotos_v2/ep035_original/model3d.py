"""Newtonian three equal unit point masses, three spatial coordinates, G=1."""
import numpy as np
from scipy.integrate import solve_ivp
from pathlib import Path
import json
def rhs(t,y):
    p=y[:9].reshape(3,3); v=y[9:].reshape(3,3)
    d=p[None,:,:]-p[:,None,:]
    r2=np.sum(d*d,axis=2); np.fill_diagonal(r2,np.inf)
    return np.r_[v.ravel(),np.sum(d/r2[:,:,None]**1.5,axis=1).ravel()]
def initial(delta=0):
    a=np.arange(3)*2*np.pi/3
    p=np.c_[np.cos(a),np.sin(a),np.zeros(3)]
    v=np.array([[-.06,.73,.41],[-.69,-.37,-.25],[.75,-.36,-.15]])
    v-=v.mean(0)
    p[0,0]+=delta;p[1,0]-=delta
    return np.r_[p.ravel(),v.ravel()]
def eight_initial():
    p=np.array([[.97000436,-.24308753,0],[-.97000436,.24308753,0],[0,0,0]])
    v=np.array([[.466203685,.43236573,0],[.466203685,.43236573,0],[-.93240737,-.86473146,0]])
    return np.r_[p.ravel(),v.ravel()]
def integrate(y,T,method='DOP853',tol=2e-12):
    t=np.linspace(0,T,1201)
    z=solve_ivp(rhs,(0,T),y,t_eval=t,method=method,rtol=tol,atol=tol*.1)
    assert z.success and z.y.shape==(18,1201),z.message
    return t,z.y.T
def inv(y):
    p=y[:,:9].reshape(-1,3,3);v=y[:,9:].reshape(-1,3,3)
    sep=np.array([np.linalg.norm(p[:,i]-p[:,j],axis=1) for i,j in ((0,1),(0,2),(1,2))])
    E=.5*np.sum(v*v,axis=(1,2))-np.sum(1/sep,axis=0)
    L=np.cross(p,v).sum(axis=1)
    sv=np.linalg.svd(p.reshape(-1,3),compute_uv=False)
    return dict(min_distance=float(sep.min()),energy_rel_error=float(np.max(abs(E-E[0]))/abs(E[0])),momentum_max=float(np.linalg.norm(v.sum(1),axis=1).max()),com_max=float(np.linalg.norm(p.mean(1),axis=1).max()),angular_momentum_error=float(np.linalg.norm(L-L[0],axis=1).max()),z_ranges=np.ptp(p[:,:,2],axis=0).tolist(),spatial_singular_values=sv.tolist())
def data():
    t,a=integrate(initial(),24);_,b=integrate(initial(1e-4),24);te,e=integrate(eight_initial(),6.32591398)
    return t,a,b,te,e
if __name__=='__main__':
    t,a,b,te,e=data();_,a2=integrate(initial(),24,'RK45',2e-13);_,b2=integrate(initial(1e-4),24,'RK45',2e-13)
    D=np.linalg.norm(a[:,:9]-b[:,:9],axis=1)
    q={'A':inv(a),'B':inv(b),'eight':inv(e),'initial_conditions_A':initial().tolist(),'initial_conditions_B':initial(1e-4).tolist(),'D_initial':float(D[0]),'D_final':float(D[-1]),'ratio':float(D[-1]/D[0]),'eight_closure':float(np.linalg.norm(e[-1]-e[0])),'RK45_max_A':float(np.max(abs(a-a2))),'RK45_max_B':float(np.max(abs(b-b2)))}
    for name in 'AB':
        z=q[name]
        assert z['min_distance']>.1 and z['energy_rel_error']<1e-8 and z['momentum_max']<1e-8 and z['com_max']<1e-8 and z['angular_momentum_error']<1e-8
        assert min(z['z_ranges'])>.6 and z['spatial_singular_values'][-1]/z['spatial_singular_values'][0]>.15
    assert q['RK45_max_A']<1e-6 and q['RK45_max_B']<1e-6 and q['eight_closure']<1e-5
    assert q['ratio']>1000
    Path(__file__).with_name('QA_NUMERIC_R05.json').write_text(json.dumps(q,indent=2))
    np.savez_compressed(Path(__file__).with_name('trajectories.npz'),t=t,a=a,b=b,te=te,e=e)
    print(json.dumps(q,indent=2))
