import numpy as np
if __name__=="__main__":
 RC=5000.;Ic=.001;VT=.02585;Vcc=10;Q=Vcc-RC*Ic;a=-RC*Ic/VT
 v=np.linspace(-.002,.002,101);vc=Vcc-RC*Ic*np.exp(v/VT)
 assert Q==5 and -194<a<-193 and .2<vc.min()<vc.max()<10
 assert abs(((-RC*Ic*np.exp(1e-8/VT))-(-RC*Ic*np.exp(-1e-8/VT)))/2e-8-a)<1e-5;print("PASS",Q,a,vc.min(),vc.max())
