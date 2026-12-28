from pathlib import Path
import hashlib,json,math
import numpy as np
from PIL import Image
from frame import frame,s,ROOT
p=Path(__file__).parent; b=ROOT/'build/EP070/frames'
m=json.loads((p/'QA_RENDER_v1_1.json').read_text())
for r in m['frames']:
 f=b/r['file'];assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256'];assert np.array_equal(np.asarray(Image.open(f).convert('RGB')),np.asarray(frame(r['scene'])))
t=s['scenes'][1]['visual'][2];txt=''.join(x[0].replace('[espacio]',' ') for x in t);assert txt=='Electrónica digital.'
row=s['scenes'][2]['visual'][2][2];assert row==['2','0,9','0,2','0,1']
ns={};exec('\n'.join(s['scenes'][5]['visual'][1]),ns);assert ns['token']=='sí'
q=[math.exp(z)/sum(math.exp(k) for k in [2,1,0]) for z in [2,1,0]]
assert np.allclose(q,ns['p'],atol=1e-15) and abs(sum(q)-1)<1e-15
for d in [-1000,-99,0,99,1000]:
 z=np.array([2.,1.,0.])+d
 assert np.allclose(np.exp(z-z.max())/np.exp(z-z.max()).sum(),q)
assert np.allclose(np.round(np.array(q)*100,1),[66.5,24.5,9.0])
print('PASS: exact frame/recomposition 6/6; tokens',txt,'ID2',row,'softmax',q)
