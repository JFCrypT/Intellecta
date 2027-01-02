import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
os.environ["MKL_NUM_THREADS"]="1"
import numpy as np, sys, time, platform, statistics, subprocess, json
N=1_000_000
x=[(i*17%1024-512)/1024 for i in range(N)]
y=[(i*31%1024-512)/1024 for i in range(N)]
xa=np.array(x,dtype=np.float64); ya=np.array(y,dtype=np.float64)
def dot(x,y):
    assert len(x)==len(y)
    s=0.0
    for a,b in zip(x,y): s+=a*b
    return s
def sample(fn):
    for _ in range(3): fn()
    values=[]; timings=[]
    for _ in range(15):
        t=time.perf_counter_ns(); s=fn(); ms=(time.perf_counter_ns()-t)/1e6
        values.append(float(s)); timings.append(ms)
    return {"result":values[0],"all_results_equal":len(set(values))==1,"ms":timings,"median_ms":statistics.median(timings),"min_ms":min(timings),"max_ms":max(timings)}
results={"CPython loop":sample(lambda:dot(x,y)), "NumPy dot":sample(lambda:np.dot(xa,ya))}
rustraw=subprocess.check_output(["./bench_rust"],text=True)
rs=[list(map(float,l.split())) for l in rustraw.splitlines()]
times=[r[0]*1000 for r in rs]
results["Rust -O"]={"result":rs[0][1],"all_results_equal":len(set(r[1] for r in rs))==1,"ms":times,"median_ms":statistics.median(times),"min_ms":min(times),"max_ms":max(times)}
expected=sum((i*17%1024-512)*(i*31%1024-512) for i in range(N))/1024**2
assert all(v["result"]==expected and v["all_results_equal"] for v in results.values())
cpu=next(l.split(":")[1].strip() for l in open("/proc/cpuinfo") if l.startswith("model name"))
print(json.dumps({"n":N,"python":sys.version,"numpy":np.__version__,"cpu":cpu,"affinity":sorted(os.sched_getaffinity(0)),"expected":expected,"results":results,"ratios":{k:results["CPython loop"]["median_ms"]/v["median_ms"] for k,v in results.items()}},indent=2))
