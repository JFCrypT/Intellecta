"""Suma de vectores con CuPy y Numba-CUDA; requiere GPU y driver compatibles."""
import numpy as np
import cupy as cp
from numba import cuda

@cuda.jit
def sumar(a,b,c):
    i=cuda.grid(1)
    if i<a.size:
        c[i]=a[i]+b[i]

a=np.array([1,2,3,4],dtype=np.float32)
b=np.array([10,20,30,40],dtype=np.float32)
c_gpu=cp.asarray(a)+cp.asarray(b)
np.testing.assert_allclose(cp.asnumpy(c_gpu),a+b,equal_nan=False)
print(cp.asnumpy(c_gpu))

a=np.arange(1000,dtype=np.float32)
b=a.copy()
ag=cuda.to_device(a)
bg=cuda.to_device(b)
cg=cuda.device_array_like(ag)
B=256
G=(a.size+B-1)//B
sumar[G,B](ag,bg,cg)
resultado=cg.copy_to_host()
np.testing.assert_allclose(resultado,a+b,rtol=1e-5,atol=1e-6,equal_nan=False)
print(resultado[:4])
