import numpy as np
def rules(n):
 x=np.linspace(0,2,n+1); h=2/n; y=x*x
 return h*sum(y[:-1]),h*sum(y[1:]),h*(sum(y[1:-1])+(y[0]+y[-1])/2)
if __name__=="__main__":
 assert np.allclose(rules(4),[1.75,3.75,2.75]);assert abs((rules(4)[2]-8/3)/(rules(8)[2]-8/3)-4)<1e-10;print("PASS",rules(4),rules(8))
