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
assert D('10')/D('0.2')==50
assert D('0.45')/D('0.4')==D('1.125')
# Interpretar sólo el fragmento didáctico: no ejecutar G-code real ni afirmar impresión.
pos=(D(10),D(10),D('.2')); end=(D(30),D(10),D('.2'))
assert math.dist(pos,end)==20 and D('.70')>0
print('PASS capas uniformes = 50; ancho/boquilla 1.125; ejemplo G1 avance 20 mm con E relativa 0.70')
print('Límite: no ejecución de OrcaSlicer ni firmware/máquina.')
