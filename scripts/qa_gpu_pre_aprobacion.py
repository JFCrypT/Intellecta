"""Auditoría independiente de aritmética, geometrias CUDA y criterio NumPy.
No sustituye ejecución física GPU. Emulación algebraica no es benchmark.
"""
from pathlib import Path
from collections import Counter
from decimal import Decimal, getcontext
from fractions import Fraction
from statistics import median
import ast, json, math, random, sys
import numpy as np

ROOT=Path(__file__).resolve().parents[1]

def manual_product(a,b):
    # Scalar reference independent of BLAS, use Python integers.
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def main(out):
    r=random.Random(3227)
    A=[[1,2],[3,4]]
    B=[[5,6],[7,8]]
    assert manual_product(A,B)==[[19,22],[43,50]]
    for _ in range(250):
        m,k,n=[r.randint(1,9) for _ in range(3)]
        A=[[r.randint(-20,20) for _ in range(k)] for _ in range(m)]
        B=[[r.randint(-20,20) for _ in range(n)] for _ in range(k)]
        expected=manual_product(A,B)
        assert np.array_equal(np.asarray(A,dtype=np.float32)@np.asarray(B,dtype=np.float32),expected)
    # Independent ceil using math.ceil; every logical index represented once,
    # then explicit guard ensures exactly N writes.
    cases=0
    for N in [1,2,3,31,32,33,255,256,257,511,512,513,999,1000,1024,2048,2049]:
        for B in (1,2,4,8,32,64,128,256,512,1024):
            G=math.ceil(N/B)
            assert G==(N+B-1)//B
            launched=[b*B+t for b in range(G) for t in range(B)]
            counts=Counter(i for i in launched if i<N)
            assert counts==Counter({i:1 for i in range(N)})
            assert sum(i>=N for i in launched)==G*B-N
            cases+=1
    assert math.ceil(1000/256)==4 and 4*256-1000==24
    assert 1*4+2==6
    assert [a+b for a,b in zip([1,2,3,4],[10,20,30,40])]==[11,22,33,44]
    assert [2*i for i in range(4)]==[0,2,4,6]
    # Exact decimal operations; no use of source's expected speedup to derive ours.
    getcontext().prec=35
    large=Decimal('16')/Decimal('0.3')
    small=Decimal('5.8')/Decimal('27')
    assert round(large,1)==Decimal('53.3')
    assert round(small,2)==Decimal('0.21')
    assert median([7,1,4,2,3,6,5])==4
    # Check asymmetric comparison criterion against NumPy with finite inputs,
    # including small, negative, zero, near threshold and large magnitude.
    tol_checks=0
    for ref in [-2.,-1.,-0.001,0.,0.001,1.,2.,500.]:
        for scale in [-1.01,-.999,0.,.999,1.01]:
            rtol,atol=1e-5,1e-6
            got=ref+scale*(atol+rtol*abs(ref))
            manual=abs(got-ref)<=atol+rtol*abs(ref)
            passed=True
            try:np.testing.assert_allclose([got],[ref],rtol=rtol,atol=atol,equal_nan=False)
            except AssertionError:passed=False
            assert passed==manual
            tol_checks+=1
    # Compare CPU FP32 to a higher-precision reference for the benchmark input
    # sizes. This is a CPU numerical check, never a GPU measurement.
    rng=np.random.default_rng(7);precision=[]
    for n in (128,512,1024,2048):
        a=rng.random((n,n),dtype=np.float32);b=rng.random((n,n),dtype=np.float32)
        fp32=a@b;fp64=a.astype(np.float64)@b.astype(np.float64)
        assert fp32.dtype==np.float32 and np.isfinite(fp32).all()
        np.testing.assert_allclose(fp32,fp64,rtol=2e-4,atol=1e-3,equal_nan=False)
        precision.append(dict(n=n,max_abs_error=float(np.max(abs(fp32-fp64))),max_relative_error=float(np.max(abs(fp32-fp64)/abs(fp64)))))
    for f in (ROOT/'episodes/EP068/produccion/ejemplo_cuda.py',ROOT/'episodes/EP069/produccion/benchmark_cpu_gpu.py'):
        ast.parse(f.read_text(),filename=str(f))
    out.write_text(json.dumps(dict(status='PASS_CON_LIMITACION_GPU_FISICA',random_matrix_products=250,grid_cases=cases,tolerance_cases=tol_checks,indices_1000_256=dict(blocks=4,threads=1024,guarded=24),small_speedup=str(small),large_speedup=str(large),cpu_fp32_vs_fp64=precision,syntax_files=2,note='No ejecución real de GPU ni medición propia de rendimiento GPU'),indent=2,ensure_ascii=False)+'\n')
    print(out.read_text())
if __name__=='__main__':main(Path(sys.argv[1]))
