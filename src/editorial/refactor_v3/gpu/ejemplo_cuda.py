"""Reconstructed from approved EP068 code frames. Requires actual CUDA unless explicitly simulated."""
import numpy as np
from numba import cuda
@cuda.jit
def sumar(a,b,c):
    i=cuda.grid(1)
    if i<a.size:
        c[i]=a[i]+b[i]
def main():
    a=np.arange(1000,dtype=np.float32)
    b=a.copy()
    ag=cuda.to_device(a)
    bg=cuda.to_device(b)
    cg=cuda.device_array_like(ag)
    B=256
    G=(a.size+B-1)//B
    sumar[G,B](ag,bg,cg)
    resultado=cg.copy_to_host()
    esperado=a+b
    np.testing.assert_allclose(resultado,esperado,rtol=1e-5,atol=1e-6,equal_nan=False)
    print(resultado[:4])
if __name__=='__main__':main()
