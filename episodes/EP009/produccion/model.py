import numpy as np
VIN=5.;FSW=1000.;T=1/FSW; TAU=.01
def pwm(t,d):
    return VIN*(np.mod(t,T)<d*T)
def rc_periodic(t,d):
    p=d*T;q=(1-d)*T;a=np.exp(-p/TAU);b=np.exp(-q/TAU)
    vmax=VIN*(1-a)/(1-a*b);vmin=vmax*b;s=np.mod(t,T)
    return np.where(s<p,VIN+(vmin-VIN)*np.exp(-s/TAU),vmax*np.exp(-(s-p)/TAU))
def verify():
    t=(np.arange(100000)+.5)*T/100000
    for d in (.25,.5,.75):
        x=pwm(t,d);y=rc_periodic(t,d)
        assert np.isclose(np.mean(x),VIN*d,atol=1e-10)
        assert np.isclose(np.sqrt(np.mean(x*x)),VIN*np.sqrt(d))
        assert abs(np.mean(y)-VIN*d)<1e-7
    return [(d,float(np.ptp(rc_periodic(t,d)))) for d in (.25,.5,.75)]
if __name__=='__main__':print(verify())
