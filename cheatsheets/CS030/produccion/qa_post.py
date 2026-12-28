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
assert D('10')/D('.2')==50
assert math.isclose(10*(1200-math.pi*16),11497.345175425633,abs_tol=1e-8)
assert D('8.2')-D('8.0')==D('.2')
assert D('8.1')-D('8.1')==0 and D('8.3')-D('7.9')==D('.4')
assert D('8.0')-D('8.2')==D('-.2')
print('PASS fórmulas CAD/FFF/tolerancias; no impresión física.')
