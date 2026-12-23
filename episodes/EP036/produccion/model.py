"""Convolution: unit rectangles, discrete example and causal RC response."""
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.signal import convolve

def pulse(q): return float(0 <= q < 1)
def triangle(t): return np.maximum(0., 1.-np.abs(np.asarray(t)-1.))
def overlap(t):
    lo=max(0.,t-1.)
    hi=min(1.,t)
    return lo,max(lo,hi)

def rc_impulse(t,T=1.):
    t=np.asarray(t)
    return np.where(t>=0,np.exp(-np.maximum(t,0)/T)/T,0.)

def rc_step(t,T=1.):
    t=np.asarray(t);return np.where(t>=0,1.-np.exp(-np.maximum(t,0)/T),0.)

if __name__=='__main__':
    import json
    t=np.linspace(-1,3,401)
    # independent quadrature directly on full real support, breakpoints known.
    numerical=np.array([quad(lambda q:pulse(q)*pulse(tt-q),-2,4,points=sorted({0.,1.,tt-1.,tt}),epsabs=1e-11)[0] for tt in t])
    e=float(np.max(abs(numerical-triangle(t))))
    step=np.linspace(0,5,501);T=1.
    q=np.array([quad(lambda tau:np.exp(-(tt-tau)/T)/T,0,tt,epsabs=1e-12)[0] for tt in step])
    s=solve_ivp(lambda t,y:(1-y)/T,(0,5),[0.],t_eval=step,rtol=1e-11,atol=1e-12)
    ed=float(np.max(abs(s.y[0]-rc_step(step,T))))
    eq=float(np.max(abs(q-rc_step(step,T))))
    a=np.array([1,2,1]);b=np.array([1,1]);c=convolve(a,b)
    direct=np.array([sum(a[k]*b[n-k] for k in range(len(a)) if 0<=n-k<len(b)) for n in range(4)])
    assert np.array_equal(c,direct) and c.tolist()==[1,3,3,1]
    assert e<1e-10 and eq<1e-10 and ed<1e-8
    print(json.dumps({'rectangle_quadrature_max_error':e,'rc_quadrature_max_error':eq,'rc_ode_max_error':ed,'discrete_result':c.tolist(),'n_rect':len(t),'n_rc':len(step)},indent=2))
