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
# Signos de deriva: E positivo, q electrónica negativa y vector velocidad opuesto.
E=2;n,p=7,3;mun,mup=4,2;q=1
ve,vh=-mun*E,mup*E
je,jh=-q*n*ve,q*p*vh
assert je>0 and jh>0 and je+jh==q*(n*mun+p*mup)*E
assert round(math.pi*150**2)==70686
assert D(90)*100/D(100)==90
print('PASS deriva y contribuciones de corriente; oblea',math.pi*150**2,'yield hipotético 90%.')
