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
def cd(lam,na,k=D('.33')):return k*D(lam)/D(na)
values=[cd('193','1.35'),cd('13.5','.33'),cd('13.5','.55')]
assert values[0].quantize(D('.01'))==D('47.18')
assert values[1]==D('13.5') and values[2]==D('8.1')
assert values[2]<values[1]
print('PASS Rayleigh caso didáctico',values,'nm. No medida propia; 8 nm nominal según ASML no un nodo.')
