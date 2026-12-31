from model import *
from scipy.integrate import solve_ivp
from pathlib import Path
import json
R=1000.;Cf=100e-6;Lr=1.;Rr=10.
assert abs(R*Cf-.1)<1e-12 and Lr/Rr==.1
t=np.linspace(0,.5,501);v=1-np.exp(-t/.1);i=v/10
rc=solve_ivp(lambda t,q:[(1-q[0])/(R*Cf)],[0,.5],[0.],t_eval=t,rtol=1e-10,atol=1e-12).y[0]
rl=solve_ivp(lambda t,q:[(1-Rr*q[0])/Lr],[0,.5],[0.],t_eval=t,rtol=1e-10,atol=1e-12).y[0]
assert np.max(abs(rc-v))<1e-9 and np.max(abs(rl-i))<1e-9
assert abs(WN-316.2277660168379)<1e-10 and abs(RCRIT-63.245553203367585)<1e-10
errs={}
for z in [.25,1,4]:
 if z==1:y=1-np.exp(-WN*TRLC)*(1+WN*TRLC)
 else:
  r1=WN*(-z+np.sqrt(complex(z*z-1)));r2=WN*(-z-np.sqrt(complex(z*z-1)));y=np.real(1+(r2*np.exp(r1*TRLC)-r1*np.exp(r2*TRLC))/(r1-r2))
 err=np.max(abs(y-RLCS[z]));assert err<1e-10;errs[str(z)]=float(err)
assert YA.shape==YB.shape==(3,4001)
assert np.allclose(YA[:,0],[1,1,1],atol=1e-15) and np.allclose(YB[:,0],[1+1e-6,1,1],atol=1e-15)
assert abs(DIST[0]-1e-6)<1e-12
tight=solve_ivp(lorenz,[0,5],[1,1,1],t_eval=TL[:501],method='RK45',rtol=1e-12,atol=1e-14).y;short=float(np.max(abs(YA[:,:501]-tight)));assert short<1e-6
assert abs(float(DIST.max())-48.50855636028205)<5e-5
assert np.any(np.diff(DIST)<0) and np.any(np.diff(DIST)>0)
out={'status':'PASS','EP002':{'tau_RC_RL_s':.1,'Vc_tau_V':float(v[100]),'I_tau_A':float(i[100]),'at_5tau':float(v[-1]),'independent_ODE_max_error_RC':float(np.max(abs(rc-v))),'independent_ODE_max_error_RL':float(np.max(abs(rl-i))),'omega0_rad_s':float(WN),'Rcrit_ohm':float(RCRIT),'independent_closed_form_errors_all_zeta':errs},'EP003':{'params':[10,28,8/3],'initial_A':YA[:,0].tolist(),'initial_B':YB[:,0].tolist(),'samples_each':4001,'time_s':[0,40],'solver':'DOP853 rtol 1e-10 atol 1e-12','initial_distance':float(DIST[0]),'max_distance':float(DIST.max()),'prior_max_distance':48.50855636028205,'absolute_max_distance_difference':abs(float(DIST.max())-48.50855636028205),'independent_RK45_max_abs_state_error_t0_5':short,'x_y_z_ptp_A':np.ptp(YA,axis=1).tolist(),'x_y_z_ptp_B':np.ptp(YB,axis=1).tolist(),'scope':'actual XYZ of numerical state, not physical position; sensitivity observed, not monotonic or universal'}}
Path('qa_numeric.json').write_text(json.dumps(out,indent=2));np.savez_compressed('lorenz_data.npz',t=TL,A=YA,B=YB,distance=DIST);print(json.dumps(out,indent=2))
