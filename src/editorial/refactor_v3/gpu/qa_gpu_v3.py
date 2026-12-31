from pathlib import Path
import ast,hashlib,json,zipfile,subprocess,sys,os
from decimal import Decimal
import numpy as np
from PIL import Image
P=Path(__file__).parent;sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
zp=P.parent/'CPU_GPU_Manim_v2.0_checkpoint.zip';assert sha(zp)=='cb541a17366e6cc4be7d0410f74a7dc1988523c59095f5abdca3868e673784d7'
zf=zipfile.ZipFile(zp);assert zf.testzip()is None
source=P.parent/'source';man=json.loads((source/'gpu_input'/'manifest.json').read_text());assert len(man['frames'])==25
verified=0
for r in man['frames']:
 p=source/'original_sources'/'flat'/r['file']
 if p.exists():assert sha(p)==r['sha256'];verified+=1
assert verified==5
# Code reconstructed from legible approved source frames; previous audit documented actual Numba simulator but source ZIP omitted scripts.
for p in [P/'ejemplo_cuda.py',P/'benchmark_cpu_gpu.py']:ast.parse(p.read_text())
tree=ast.parse((P/'ejemplo_cuda.py').read_text());fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name=='sumar');fn.decorator_list=[]
class Index:
 i=0
 def grid(self,d):assert d==1;return self.i
cuda=Index();ns={'cuda':cuda};exec(compile(ast.Module(body=[fn],type_ignores=[]),'<CPU index adapter>','exec'),ns)
rng=np.random.default_rng(9182);cases=[]
for N,B in [(1,32),(4,32),(31,32),(32,32),(33,32),(255,256),(256,256),(257,256),(1000,256),(1024,256)]:
 a=rng.random(N,dtype=np.float32)-.5;b=rng.random(N,dtype=np.float32)-.5;c=np.zeros_like(a)
 for i in range(((N+B-1)//B)*B):cuda.i=i;ns['sumar'](a,b,c)
 np.testing.assert_array_equal(c,a+b);cases.append([N,B,float(np.max(abs(c-(a+b))))])
assert 1*4+2==6 and (np.array([1,2,3,4])+[10,20,30,40]).tolist()==[11,22,33,44]
count=0
for n in [1,4,31,32,33,127,128,129,255,256,257,511,512,1000,1024,1025,2048]:
 for B in [1,2,4,8,16,32,64,128,256,512]:
  G=(n+B-1)//B;ij=[b*B+t for b in range(G)for t in range(B)];assert len(ij)==G*B and [i for i in ij if i<n]==list(range(n));assert 0<=len(ij)-n<B;count+=1
A=np.array([[1,2],[3,4]]);B=np.array([[5,6],[7,8]]);assert (A@B).tolist()==[[19,22],[43,50]]
r=np.random.default_rng(7)
for i in range(250):
 m,n,p=r.integers(1,9,3);a=r.integers(-10,11,(m,n)).astype(np.float32);b=r.integers(-10,11,(n,p)).astype(np.float32)
 oracle=[[sum(int(a[j,k])*int(b[k,l])for k in range(n))for l in range(p)]for j in range(m)]
 np.testing.assert_array_equal(a@b,np.array(oracle))
for i in range(40):
 ref=r.normal(size=10);atol=1e-6;rtol=1e-5
 act=ref+(atol+rtol*abs(ref))*r.uniform(-1.3,1.3,10)
 assert np.all(abs(act-ref)<=atol+rtol*abs(ref))==np.allclose(act,ref,atol=atol,rtol=rtol,equal_nan=False)
# Smaller FP32 vs FP64 checks locally. Historical n128–2048 CPU error tests recorded in exact prior QA.
errs=[]
for n in [128,256,512]:
 a=r.random((n,n),dtype=np.float32);b=r.random((n,n),dtype=np.float32);x=a@b;y=a.astype(np.float64)@b.astype(np.float64)
 np.testing.assert_allclose(x,y,rtol=2e-4,atol=1e-3,equal_nan=False);errs.append({'n':n,'max_abs':float(np.max(abs(x-y))),'max_rel':float(np.max(abs(x-y)/abs(y)))})
large=Decimal('16')/Decimal('.3');small=Decimal('5.8')/Decimal('27');assert large>50 and small<1
media={}
for p in sorted((P/'videos').glob('*.mp4')):
 q=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,avg_frame_rate,nb_frames:format=duration','-of','json',str(p)]))
 st=q['streams'];assert len(st)==1 and st[0]['codec_type']=='video' and st[0]['width']==540 and st[0]['height']==960 and st[0]['avg_frame_rate']=='24/1';subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(p),'-f','null','-'],check=True);media[p.name]={'sha':sha(p),'probe':q,'decode':'PASS'}
for p in sorted((P/'CS026').glob('*.png')):
 with Image.open(p)as im:assert im.size==(1080,1350);im.verify()
 media[p.name]={'sha':sha(p),'size':[1080,1350]}
if '--partial'not in sys.argv:assert len(media)==8
out={'status':'PASS theory; partial media'if '--partial'in sys.argv else 'PASS theory and media','source_sha':sha(zp),'manifest_records':25,'manifest_CS_original_frames_verified':verified,'manifest_other_original_frame_bytes_available':False,'code_provenance':'reconstructed from approved code frames; exact ZIP omitted original py scripts. No independent claim of identical original bytes.','sources':['https://web.ece.ucsb.edu/~zhengzhang/conf/2021_SC_GPU_QTensor.pdf#page=6','https://arxiv.org/abs/2204.06045','https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/writing-cuda-kernels.html','https://docs.nvidia.com/cuda/cuda-programming-guide/03-advanced/advanced-kernel-programming.html','https://docs.cupy.dev/en/stable/user_guide/performance.html','https://docs.cupy.dev/en/stable/install.html','https://nvidia.github.io/numba-cuda/user/installation.html','https://nvidia.github.io/numba-cuda/user/kernels.html','https://numpy.org/doc/stable/reference/generated/numpy.testing.assert_allclose.html'],'EP067':{'index':6,'sum':[11,22,33,44],'logical_grid_cases':count,'scope':'conceptual not physical core counts'},'EP068':{'cpu_index_adapter_cases':cases,'previous_QA':'10 simulator CPU cases historically documented; no new CUDA simulator or physical execution claimed','guard_1000_256':[4,1024,24],'tolerance_cases':40},'EP069':{'published_measurements':{'large':'465x465 complex128 Lykov SC21 p6 §III-E.1: NumPy CPU16ms, CuPy V100 .3ms, ratio rounded 53.3, authors 50x','small':'10x10 CPU NumPy5.8us, GPU PyTorch27us; different backend, ratio .2148'},'ratios':[str(large),str(small)],'cpu_matmul_integer_small_cases':250,'local_cpu_FP32_vs_FP64':errs,'scope':'no new physical GPU measurement; separate FP32 proposed test from complex128 historical paper, operation timing not end-to-end'},'media':media}
(P/'qa'/'QA_GPU.json').write_text(json.dumps(out,indent=2,ensure_ascii=False));print(out['status'],count,errs)
