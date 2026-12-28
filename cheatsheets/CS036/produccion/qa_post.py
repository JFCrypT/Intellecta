from pathlib import Path
import hashlib,json
from PIL import Image
p=Path(__file__).parent;root=p.parents[2]
m=json.loads((p/'QA_RENDER_v1_1.json').read_text())
assert m['silent'] and len(m['frames'])==4
for r in m['frames']:
 f=root/'build'/m['cheatsheet']/'frames'/r['file']
 assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
 with Image.open(f) as im:assert im.size==(1080,1350);im.verify()
print('PASS cuatro PNG íntegros y exactos; ficha silenciosa')
