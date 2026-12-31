import numpy as np
from math import gcd, pi
import json
u=np.linspace(0,1,10001)
def xy(n,m,phase,t):
    return np.sin(2*pi*n*t),np.sin(2*pi*m*t+phase)
cases=[(3,2,0),(1,1,0),(1,1,pi/2),(2,1,0)]
results={}
for n,m,p in cases:
    x,y=xy(n,m,p,u)
    # u = f0*t; because harmonics coprime, period in normalized time is one.
    assert gcd(n,m)==1
    xx,yy=xy(n,m,p,u+1)
    periodic_error=max(np.max(np.abs(xx-x)),np.max(np.abs(yy-y)))
    assert periodic_error<4e-14
    assert abs(x[0]-x[-1])<1e-13 and abs(y[0]-y[-1])<1e-13
    assert np.min(x)>=-1.0000000001 and np.max(x)<=1.0000000001
    assert np.min(y)>=-1.0000000001 and np.max(y)<=1.0000000001
    result={"max_periodicity_error":float(periodic_error),"samples":len(u)}
    if n==m==1 and p==0:
        result["max_line_error"]=float(np.max(np.abs(x-y)))
        assert result["max_line_error"]<1e-14
    if n==m==1 and p==pi/2:
        result["max_circle_error"]=float(np.max(np.abs(x*x+y*y-1)))
        assert result["max_circle_error"]<1e-13
    if n==2 and m==1 and p==0:
        # x=sin(4πu)=2*sin(2πu)*cos(2πu), hence x²=4y²(1-y²), vertical lobes.
        result["max_figure_eight_error"]=float(np.max(np.abs(x*x-4*y*y*(1-y*y))))
        assert result["max_figure_eight_error"]<1e-13
        assert abs(x[2500])<1e-13 and abs(y[2500]-1)<1e-13
    results[f"{n}:{m}; phase_y={p}"]=result
print(json.dumps(results,indent=2))
