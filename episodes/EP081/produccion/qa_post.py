from pathlib import Path
import hashlib,json,math,itertools
from decimal import Decimal as D
from PIL import Image, ImageChops
from frame import frame
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
EP=HERE.parent.name
m=json.loads((HERE/'QA_RENDER_v1_1.json').read_text())
assert m['status']=='APPROVED_EXACT'
for r in m['frames']:
 p=ROOT/'build'/EP/'frames'/r['file']
 assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
 assert ImageChops.difference(frame(r['scene']).convert('RGB'),Image.open(p).convert('RGB')).getbbox() is None
print('PASS imágenes hash y pixel exactos:',len(m['frames']))
hlo,hhi,slo,shi=map(D,['8.1','8.3','7.9','8.1'])
gaps=[h-s for h,s in itertools.product([hlo,hhi],[slo,shi])]
assert min(gaps)==0 and max(gaps)==D('.4')
assert D('8.2')-D('8.0')==D('.2')
assert (D('8.2')-D('8.0'))/2==D('.1')
assert D('8.0')-D('8.2')==D('-.2')
assert [D(x)-D('8.0') for x in ['8.0','8.2','8.4','8.6']]==[D(0),D('.2'),D('.4'),D('.6')]
print('PASS: límites',gaps,'holgura radial 0.1; error hipotético -0.2; Cmin=0 no garantiza ajuste.')
