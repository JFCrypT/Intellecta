import numpy as np
from math import exp
def f(t,y):return -y
def rk4(t,y,h):
    k1=f(t,y);k2=f(t+h/2,y+h*k1/2);k3=f(t+h/2,y+h*k2/2);k4=f(t+h,y+h*k3)
    return y+h*(k1+2*k2+2*k3+k4)/6
def solve(h,method,end=2):
    n=round(end/h);assert np.isclose(n*h,end)
    t=np.linspace(0,end,n+1);y=np.ones(n+1)
    for k in range(n):y[k+1]=y[k]+h*f(t[k],y[k]) if method=='euler' else rk4(t[k],y[k],h)
    return t,y
STEP=.5
t,yE=solve(STEP,'euler');_,yR=solve(STEP,'rk4')
exact=np.exp(-t)
errorE=abs(yE[-1]-exact[-1]);errorR=abs(yR[-1]-exact[-1])
steps=np.array([.5,.25,.125,.0625])
errors=np.array([[abs(solve(h,m)[1][-1]-exp(-2)) for h in steps] for m in ['euler','rk4']])
def verify():
    assert abs(yE[1]-.5)<1e-15 and abs(yR[1]-(1-.5+.5**2/2-.5**3/6+.5**4/24))<1e-15
    assert errorR<errorE/100
    slopes=np.log2(errors[:,:-1]/errors[:,1:])
    assert abs(slopes[0,-1]-1)<.1 and abs(slopes[1,-1]-4)<.2
    return errors,slopes
if __name__=='__main__':print(verify())
