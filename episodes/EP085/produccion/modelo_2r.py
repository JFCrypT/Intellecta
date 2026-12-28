"""Simulación geométrica de brazo plano 2R educativo. No usa ni controla hardware."""
import numpy as np
L1,L2=.20,.15
def fk(q):
    a,b=q
    return np.array([L1*np.cos(a)+L2*np.cos(a+b), L1*np.sin(a)+L2*np.sin(a+b)])
def ik(p,sign=1):
    if sign not in (1,-1):
        raise ValueError("sign")
    x,y=p
    c=(x*x+y*y-L1**2-L2**2)
    c=c/(2*L1*L2)
    if abs(c)>1+1e-12:
        raise ValueError("alcance")
    b=sign*np.arccos(np.clip(c,-1,1))
    a=np.arctan2(y,x)-np.arctan2(L2*np.sin(b),L1+L2*np.cos(b))
    return np.array([a,b])
def jac(q):
    a,b=q
    return np.array([[-L1*np.sin(a)-L2*np.sin(a+b),-L2*np.sin(a+b)],
                     [ L1*np.cos(a)+L2*np.cos(a+b), L2*np.cos(a+b)]])
def trajectory():
    A=np.array([.16,.10])
    B=np.array([.22,.08])
    P=np.linspace(A,B,100)
    Q=np.array([ik(p) for p in P])
    R=np.array([fk(q) for q in Q])
    err=np.linalg.norm(R-P,axis=1)
    return P,Q,R,err
if __name__=='__main__':
    print(trajectory()[-1].max())
