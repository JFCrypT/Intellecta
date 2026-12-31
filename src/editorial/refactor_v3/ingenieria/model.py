from scipy.integrate import solve_ivp
from scipy import signal
import numpy as np
TL=np.linspace(0,40,4001)
def lorenz(t,s):
 x,y,z=s;return [10*(y-x),x*(28-z)-y,x*y-8*z/3]
def solve(d):return solve_ivp(lorenz,[0,40],[1+d,1,1],t_eval=TL,rtol=1e-10,atol=1e-12,method='DOP853').y
YA=solve(0);YB=solve(1e-6);DIST=np.linalg.norm(YA-YB,axis=0)
L=.1;CAP=1e-4;WN=1/np.sqrt(L*CAP);RCRIT=2*np.sqrt(L/CAP);TRLC=np.linspace(0,.04,401)
RLCS={z:signal.step(signal.TransferFunction([WN*WN],[1,2*z*WN,WN*WN]),T=TRLC)[1] for z in [.25,1,4]}
