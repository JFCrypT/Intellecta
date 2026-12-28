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
# Modelo de canal largo ideal de enriquecimiento y región lineal dibujada.
vg,vt,vd=2,.5,.3
assert vg>vt and 0<vd<vg-vt
beta=1;idrain=beta*((vg-vt)*vd-vd**2/2)
assert idrain>0
assert beta*((vg-vt)*0-0**2/2)==0
# Campo eléctrico D (potencial alto)→S (bajo); deriva del electrón invertida.
field=-vd; electron_charge=-1
assert field<0 and electron_charge*field>0
print('PASS condición región lineal, corriente convencional D→S, electrones S→D; VDS=0 sin corriente neta ideal.')
