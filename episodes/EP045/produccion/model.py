import numpy as np
if __name__=="__main__":
 T=np.log(2); y=[0.]
 for _ in range(8): y.append(.5*y[-1]+.5)
 assert np.allclose(y,1-np.exp(-np.arange(9)*T));assert .5<1;print("PASS",y)
