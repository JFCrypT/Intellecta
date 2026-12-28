from pathlib import Path
import hashlib,json,math
import numpy as np
from PIL import Image
from frame import frame,s,ROOT
p=Path(__file__).parent; b=ROOT/'build/EP071/frames'
m=json.loads((p/'QA_RENDER_v1_1.json').read_text())
for r in m['frames']:
 f=b/r['file'];assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256'];assert np.array_equal(np.asarray(Image.open(f).convert('RGB')),np.asarray(frame(r['scene'])))
ns={};exec('\n'.join(s['scenes'][5]['visual'][1]),ns)
a=math.exp(1/math.sqrt(2))/(math.exp(1/math.sqrt(2))+1)
out=np.array([2*a,4*(1-a)])
assert np.allclose(out,(ns['a']@ns['v']).ravel(),atol=1e-15)
assert np.allclose(out.round(3),[1.340,1.321])
for n in (2,3,5,7,32):
 rng=np.random.default_rng(7173+n);q=rng.normal(size=(n,4));k=rng.normal(size=(n,4));v=rng.normal(size=(n,3))
 score=q@k.T/2;mask=np.triu(np.full((n,n),-np.inf),1);mask[np.tril_indices(n)]=0
 mscore=score+mask;w=np.exp(mscore-mscore.max(axis=-1,keepdims=True));w=w/w.sum(axis=-1,keepdims=True)
 assert np.allclose(w.sum(axis=1),1);assert np.all(w[np.triu_indices(n,1)]==0);assert (w@v).shape==(n,3)
print('PASS six PNG exactos, softmax + atención',a,1-a,out,'cinco máscaras causales y forma V')
