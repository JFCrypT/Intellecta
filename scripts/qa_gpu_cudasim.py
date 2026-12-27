from pathlib import Path
import ast, json, importlib.metadata as md, os, sys
import numpy as np
assert os.environ.get('NUMBA_ENABLE_CUDASIM')=='1'
from numba import cuda
assert cuda.config.ENABLE_CUDASIM
p=Path(sys.argv[1])
module=ast.parse(p.read_text())
fn=next(x for x in module.body if isinstance(x,ast.FunctionDef) and x.name=='sumar')
scope={'cuda':cuda};exec(compile(ast.Module(body=[fn],type_ignores=[]),str(p),'exec'),scope)
sumar=scope['sumar'];rng=np.random.default_rng(9182)
records=[]
for N,B in [(1,32),(4,32),(31,32),(32,32),(33,32),(255,256),(256,256),(257,256),(1000,256),(1024,256)]:
    a=(rng.random(N,dtype=np.float32)-.5).astype(np.float32)
    b=(rng.random(N,dtype=np.float32)-.5).astype(np.float32)
    ag=cuda.to_device(a);bg=cuda.to_device(b);cg=cuda.device_array_like(ag)
    G=(N+B-1)//B
    sumar[G,B](ag,bg,cg);result=cg.copy_to_host();expected=a+b
    np.testing.assert_array_equal(result,expected)
    records.append({'N':N,'B':B,'G':G,'max_abs_error':float(np.max(abs(result-expected)))})
a=np.arange(1000,dtype=np.float32);ag=cuda.to_device(a);bg=cuda.to_device(a.copy());cg=cuda.device_array_like(ag)
sumar[4,256](ag,bg,cg);x=cg.copy_to_host();np.testing.assert_array_equal(x,a+a)
obj={'backend':'Numba-CUDA simulator on CPU; NO physical GPU or measured speedup','numba_cuda':md.version('numba-cuda'),'numba':md.version('numba'),'cases':records,'exact_example_N1000_first4':x[:4].tolist(),'exact_example_max_abs_error':float(np.max(abs(x-(a+a))))}
Path(sys.argv[2]).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n');print(json.dumps(obj))
