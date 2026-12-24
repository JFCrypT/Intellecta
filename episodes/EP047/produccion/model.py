import numpy as np
if __name__=="__main__":
 V,R,Ron=12,6,.05;I=V/(R+Ron);P=I*I*Ron;assert abs(I-1.983471)<1e-6 and abs(P-.196707)<1e-5;assert abs(P/2-.0983535)<1e-5
 t=np.linspace(0,1,10001);i=I*t;v=V-R*i;assert abs(np.trapezoid(v*i,t)-(V*I/2-R*I**2/3))<1e-6;print("PASS",I,P,P/2)
