import numpy as np
def simpson(n,p=4):
 assert n%2==0;h=2/n;x=np.linspace(0,2,n+1);v=x**p;T=h*(sum(v[1:-1])+(v[0]+v[-1])/2);S=h/3*(v[0]+v[-1]+4*sum(v[1:-1:2])+2*sum(v[2:-1:2]));return T,S
if __name__=="__main__":
 T,S=simpson(4); assert abs(S-77/12)<1e-12;assert abs(simpson(4,3)[1]-4)<1e-12;assert abs((S-6.4)/(simpson(8)[1]-6.4)-16)<1e-9;print("PASS",T,S)
