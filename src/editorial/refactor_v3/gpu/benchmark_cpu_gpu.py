"""Reconstructed from approved EP069 frames. ONLY measures real device if CUDA accessible.
No fallback CPU or simulator times are labeled GPU; no claim of reproducing Lykov or personal GPU test."""
import os
os.environ["CUPY_TF32"]="0"  # before CuPy import
import numpy as np
from statistics import median
from time import perf_counter
def med(fn,sync=lambda:None):
    fn();sync()
    times=[]
    for _ in range(7):
        sync();t0=perf_counter();fn();sync();times.append(perf_counter()-t0)
    return median(times)
def run():
    try:
        import cupy as cp
        if cp.cuda.runtime.getDeviceCount()<1:raise RuntimeError("No CUDA device")
        # CuPy actual device only, no simulator fallback.
        print("GPU real:",cp.cuda.runtime.getDeviceProperties(0)["name"],"CuPy",cp.__version__)
    except Exception as exc:
        print("No se midió GPU física:",exc);return
    rng=np.random.default_rng(7)
    for n in [128,512,1024,2048]:
        A=rng.random((n,n),dtype=np.float32);B=rng.random((n,n),dtype=np.float32)
        Ag=cp.asarray(A);Bg=cp.asarray(B);sync=cp.cuda.get_current_stream().synchronize
        C_cpu=A@B;C_gpu=Ag@Bg;sync()
        np.testing.assert_allclose(cp.asnumpy(C_gpu),C_cpu,rtol=2e-4,atol=1e-3,equal_nan=False)
        tc=med(lambda:A@B);tg=med(lambda:Ag@Bg,sync)
        def whole():
            a=cp.asarray(A);b=cp.asarray(B);c=a@b;return cp.asnumpy(c)
        total=med(whole,sync)
        print(n,"FP32, CUPY_TF32=0; resident CPU/GPU wall seconds:",tc,tg,"ratio",tc/tg,"end-to-end GPU wall seconds:",total)
if __name__=='__main__':run()
