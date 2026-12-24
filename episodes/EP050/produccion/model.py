import numpy as np
def integrate(n=4):
 h=1/n;e=1+np.arange(n+1)*h;I=R=0.;prev=e[0]
 for x in e[1:]:R+=h*prev;I+=h/2*(x+prev);prev=x
 return R,I
if __name__=="__main__":
 assert np.allclose(integrate(),[1.375,1.5]);assert np.allclose(integrate(8),[1.4375,1.5]);print("PASS",integrate())
