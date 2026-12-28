"""Demostración didáctica de un clasificador binario TinyML.
No pretende representar datos de una IMU real ni medir rendimiento de hardware.
El modelo se entrena en CPU con ocho muestras sintéticas. No usa LiteRT:
implementa directamente su propio caso especial de cuantización simétrica.
"""
import numpy as np
X=np.array([[.65,.15],[.90,.30],[.70,.10],[.55,.30],
            [.15,.65],[.30,.90],[.10,.70],[.30,.55]])
y=np.array([1,1,1,1,0,0,0,0])
def sigmoid(z): return 1/(1+np.exp(-z))
def train():
    w=np.zeros(2)
    for _ in range(1000):
        w-=.2*(X.T@(sigmoid(X@w)-y))/len(y)
    return w
def features(a):
    # a se expresa como múltiplo de g0; se retira el valor medio por eje.
    return np.sqrt(np.mean((a-a.mean(axis=0))**2,axis=0))
def quantize(r,s):
    return np.clip(np.rint(r/s),-127,127).astype(np.int8)
w=train().astype(np.float32)
a=np.array([[.813,.237],[-.813,-.237],[.813,.237],[-.813,-.237]])
x=features(a)
s_x=.01
s_w=np.max(np.abs(w))/127
q_x=quantize(x,s_x);q_w=quantize(w,s_w)
acc=int(q_w.astype(np.int32)@q_x.astype(np.int32))
z=float(w@x.astype(np.float32));zq=float(s_x*s_w*acc)
assert np.allclose(x,[.813,.237])
assert np.array_equal(q_x,[81,24]) and np.array_equal(q_w,[127,-127])
assert acc==7239 and z>0 and zq>0
if __name__=='__main__':
    import json
    print(json.dumps(dict(weights=w.tolist(),x=x.tolist(),s_x=s_x,s_w=float(s_w),q_x=q_x.tolist(),q_w=q_w.tolist(),acc=acc,z=z,zq=zq,p=float(sigmoid(z)),pq=float(sigmoid(zq))),indent=2))
