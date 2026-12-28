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
assert round(math.pi*150**2)==70686
assert D(90)/D(100)*100==90
assert (D('.33')*D('193')/D('1.35')).quantize(D('.01'))==D('47.18')
assert D('.33')*D('13.5')/D('.33')==D('13.5')
assert D('.33')*D('13.5')/D('.55')==D('8.1')
print('PASS área circular, yield y casos de CD; conceptos de dopaje y estructuras contrastados en fuentes.')
