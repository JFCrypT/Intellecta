"""Newtonian point masses in a plane, dimensionless G=m_i=1."""
import numpy as np
from scipy.integrate import solve_ivp

def rhs(t,y):
    p=y[:6].reshape(3,2); v=y[6:].reshape(3,2)
    d=p[None,:,:]-p[:,None,:]
    r2=np.sum(d*d,axis=2); np.fill_diagonal(r2,np.inf)
    a=np.sum(d/r2[:,:,None]**1.5,axis=1)
    return np.r_[v.ravel(),a.ravel()]

def initial_triangle(delta=0.):
    angles=np.arange(3)*2*np.pi/3
    p=np.c_[np.cos(angles),np.sin(angles)]
    w=3**(-.25)
    v=w*np.c_[-p[:,1],p[:,0]]
    y=np.r_[p.ravel(),v.ravel()]
    y[0]+=delta; y[2]-=delta
    return y

def initial_eight():
    # Chenciner and Montgomery, Annals 152 (2000), Fig. 1 (rounded).
    p=np.array([[.97000436,-.24308753],[-.97000436,.24308753],[0.,0.]])
    v=np.array([[.466203685,.43236573],[.466203685,.43236573],[-.93240737,-.86473146]])
    return np.r_[p.ravel(),v.ravel()]

def integrate(y,T,method='DOP853',tol=2e-12):
    s=solve_ivp(rhs,(0,T),y,method=method,t_eval=np.linspace(0,T,1201),rtol=tol,atol=tol*.1)
    if not s.success or s.y.shape!=(12,1201): raise RuntimeError(s.message)
    return s.t,s.y.T

def invariants(y):
    p=y[:,:6].reshape(-1,3,2); v=y[:,6:].reshape(-1,3,2)
    d=np.array([np.linalg.norm(p[:,i]-p[:,j],axis=1) for i,j in ((0,1),(0,2),(1,2))])
    e=(v*v).sum((1,2))/2-(1/d).sum(0)
    L=np.sum(p[:,:,0]*v[:,:,1]-p[:,:,1]*v[:,:,0],axis=1)
    return dict(min_distance=float(d.min()),energy_relative_error=float(np.max(abs(e-e[0]))/abs(e[0])),
                momentum_max=float(np.max(np.linalg.norm(v.sum(1),axis=1))),
                com_max=float(np.max(np.linalg.norm(p.mean(1),axis=1))),
                angular_momentum_error=float(np.max(abs(L-L[0]))))

def data():
    t,a=integrate(initial_triangle(),24.)
    _,b=integrate(initial_triangle(1e-4),24.)
    te,e=integrate(initial_eight(),6.32591398)
    return t,a,b,te,e

if __name__=='__main__':
    import json
    t,a,b,te,e=data()
    _,b2=integrate(initial_triangle(1e-4),24.,method='RK45',tol=2e-13)
    p0=initial_triangle()[:6].reshape(3,2)
    ang=t*3**(-.25)
    exact=np.stack([p0[:,0]*np.cos(x)-p0[:,1]*np.sin(x) for x in ang])
    exacty=np.stack([p0[:,0]*np.sin(x)+p0[:,1]*np.cos(x) for x in ang])
    exact=np.stack([exact,exacty],axis=2).reshape(-1,6)
    diff=np.linalg.norm(a[:,:6]-b[:,:6],axis=1)
    report={'triangle':invariants(a),'perturbation':invariants(b),'eight':invariants(e),
      'triangle_analytic_error':float(np.max(abs(a[:,:6]-exact))),
      'independent_rk45_max_error':float(np.max(abs(b-b2))),
      'initial_position_norm_difference':float(diff[0]),'final_position_norm_difference':float(diff[-1]),
      'ratio':float(diff[-1]/diff[0]),'eight_state_closure':float(np.linalg.norm(e[-1]-e[0]))}
    assert report['triangle_analytic_error']<1e-6
    assert report['independent_rk45_max_error']<1e-6
    assert report['eight_state_closure']<1e-5
    for k in ['triangle','perturbation','eight']:
        assert report[k]['energy_relative_error']<1e-7 and report[k]['momentum_max']<1e-8 and report[k]['com_max']<1e-8
        assert report[k]['min_distance']>.1
    assert report['ratio']>10000
    print(json.dumps(report,indent=2))
