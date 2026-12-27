"""Benchmark reproducible de matmul NumPy/CuPy, FP32.
Ejecutar en GPU NVIDIA con CUDA compatible. --cpu-only NO produce comparación.
No usa datos privados; no promete un speedup determinado.
"""
import argparse
import os
import json
from statistics import median
from time import perf_counter
import numpy as np
import platform
from pathlib import Path

def measure(fn, sync=lambda: None, repetitions=7):
    # Warm-up, incluido establecimiento de contexto/librería fuera de las medidas.
    result=fn()
    sync()
    times=[]
    for _ in range(repetitions):
        sync()
        t0=perf_counter()
        result=fn()
        sync()
        times.append((perf_counter()-t0)*1000)
    return result, median(times), times

def run(sizes, cpu_only, output):
    rng=np.random.default_rng(7)
    meta=dict(cpu=platform.processor() or platform.machine(),numpy=np.__version__,python=platform.python_version(),dtype='float32',repetitions=7,warmup=1,mode='CPU_ONLY' if cpu_only else 'CPU_AND_GPU')
    if Path('/proc/cpuinfo').exists():
        cpu=next((line.split(':',1)[1].strip() for line in Path('/proc/cpuinfo').read_text().splitlines() if line.startswith('model name')),None)
        if cpu:meta['cpu']=cpu
    try:
        from threadpoolctl import threadpool_info
        meta['blas']=threadpool_info()
    except ImportError:meta['blas']='threadpoolctl no instalado'
    cp=None
    if not cpu_only:
        os.environ["CUPY_TF32"]="0"
        import cupy as cp
        if cp.cuda.runtime.getDeviceCount()==0:
            raise RuntimeError('No se detectó GPU CUDA; no se generan mediciones GPU.')
        device=cp.cuda.Device()
        props=cp.cuda.runtime.getDeviceProperties(device.id)
        meta.update(cupy_tf32=os.environ["CUPY_TF32"],gpu=props['name'].decode() if isinstance(props['name'],bytes) else props['name'],cupy=cp.__version__,cuda_runtime=cp.cuda.runtime.runtimeGetVersion(),cuda_driver=cp.cuda.runtime.driverGetVersion())
    rows=[]
    for n in sizes:
        A=rng.random((n,n),dtype=np.float32)
        B=rng.random((n,n),dtype=np.float32)
        cpu_result,cpu_ms,cpu_samples=measure(lambda:A @ B)
        row=dict(n=n,cpu_ms=cpu_ms,cpu_samples_ms=cpu_samples)
        if cp is not None:
            with cp.cuda.Stream.null:
                sync=cp.cuda.Stream.null.synchronize
                Ag,Bg=cp.asarray(A),cp.asarray(B)
                gpu_result,gpu_ms,gpu_samples=measure(lambda:Ag @ Bg,sync)
                back=cp.asnumpy(gpu_result)
                np.testing.assert_allclose(back,cpu_result,rtol=2e-4,atol=1e-3,equal_nan=False)
                row.update(gpu_timing_scope='host wall clock, synchronized, resident inputs',gpu_ms=gpu_ms,gpu_samples_ms=gpu_samples,speedup_calculation=cpu_ms/gpu_ms,max_abs_error=float(np.max(np.abs(cpu_result-back))))
                del Ag,Bg,gpu_result,back
                def full():
                    return cp.asnumpy(cp.asarray(A) @ cp.asarray(B))
                total_result,total_ms,total_samples=measure(full,sync)
                np.testing.assert_allclose(total_result,cpu_result,rtol=2e-4,atol=1e-3,equal_nan=False)
                row.update(total_timing_scope='host wall clock, H2D + matmul + D2H + overhead',gpu_total_ms=total_ms,gpu_total_samples_ms=total_samples,speedup_total=cpu_ms/total_ms,total_max_abs_error=float(np.max(np.abs(cpu_result-total_result))))
        rows.append(row)
        print(json.dumps(row,ensure_ascii=False))
    Path(output).write_text(json.dumps(dict(metadata=meta,results=rows),indent=2,ensure_ascii=False)+'\n')
    print('Resultado guardado:',output)
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--cpu-only',action='store_true')
    parser.add_argument('--sizes',nargs='+',type=int,default=[128,512,1024,2048])
    parser.add_argument('--output',default='benchmark_resultados.json')
    args=parser.parse_args()
    if any(n<=0 for n in args.sizes):parser.error('Tamaños positivos')
    run(args.sizes,args.cpu_only,args.output)
