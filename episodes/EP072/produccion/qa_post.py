from pathlib import Path
import hashlib,json,math
from decimal import Decimal
import numpy as np
from PIL import Image
from frame import frame,s,ROOT
p=Path(__file__).parent; b=ROOT/'build/EP072/frames'
m=json.loads((p/'QA_RENDER_v1_1.json').read_text())
glob=json.loads((ROOT/'docs/MANIFIESTO_FOTOGRAMAS_PRIORITARIOS_v1.1.json').read_text())
for r in m['frames']:
 f=b/r['file'];assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
 assert next(x for x in glob['records'] if x['id']=='EP072' and x['scene']==r['scene'])['sha256']==r['sha256']
 assert np.array_equal(np.asarray(Image.open(f).convert('RGB')),np.asarray(frame(r['scene'])))
 assert not np.array_equal(np.asarray(frame(r['scene'],.35))[:1370],np.asarray(frame(r['scene']))[:1370])
ns={};exec('\n'.join(s['scenes'][3]['visual'][1]),ns)
# calculate independently using Decimal
vals=[Decimal(x) for x in ('.23','-.64','.70','-.82')]
scale=Decimal('.1')
q=[max(-7,min(7,round(w/scale))) for w in vals]
errs=[abs(w-scale*i) for w,i in zip(vals,q)]
assert q==[2,-6,7,-7] and [float(i) for i in errs]==[.03,.04,0,.12]
assert np.allclose(ns['q'],q) and np.allclose(abs(ns['w']-ns['wh']),[float(x) for x in errs])
for i in range(-7000,7001):
 w=Decimal(i)/10000
 assert abs(w-scale*round(w/scale))<=scale/2
assert [7*10**9*b//8 for b in (16,8,4)]==[14*10**9,7*10**9,3500000000]
assert round(230/71,2)==3.24
print('PASS: 6 approved frames exact; 6 dynamic; code executed; 14001 unsaturated samples, memory 14/7/3.5 GB; source Table 6 ratio=3.23943661971831; no physical benchmark')
