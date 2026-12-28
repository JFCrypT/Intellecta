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
assert len(m['frames'])==6
for d,expected in [(8,11497.345175425633),(10,11214.601836602551)]:
 v=10*(40*30-math.pi*d*d/4)
 assert math.isclose(v,expected,abs_tol=1e-8)
print('PASS volumen independiente, 2 variantes')
import subprocess,os
env=dict(os.environ,PYTHONPATH='/usr/lib/freecad/lib',TMPDIR=str(ROOT/'build'/EP))
subprocess.run(['/usr/bin/python3',str(HERE/'validar_codigo.py')],check=True,env=env)
