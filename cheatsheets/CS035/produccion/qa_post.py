from pathlib import Path
import json,hashlib
from PIL import Image,ImageChops
from frame import frame
P=Path(__file__).parent;ROOT=P.parents[2];bs=ROOT/'build'/'CS035'/'frames'
m=json.loads((P/'QA_RENDER_v1_1.json').read_text())['frames']
assert len(m)==4
for r in m:
 f=bs/r['file'];assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
 with Image.open(f) as img:
  assert img.size==(1080,1350);assert ImageChops.difference(img.convert('RGB'),frame(r['scene'])).getbbox() is None
assert 'Música:' not in (P/'CAPTION.txt').read_text()
(P/'QA_POST_V1_1.json').write_text(json.dumps(dict(status='PASS_POST_APROBACION_TEORICA',id='CS035',approved_png_sha_pixel_exact=4,silent=True,dimensions=[1080,1350],scope='Sin audio ni publicación; cotejo en QA_FUENTES.md.'),indent=2)+'\n')
print('CS035','4/4 exact silent')
