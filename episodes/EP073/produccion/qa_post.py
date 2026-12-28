from pathlib import Path
import numpy as np, json, hashlib
from PIL import Image
from frame import frame,ROOT
p=Path(__file__).parent
manifest=json.loads((p/'QA_RENDER_v1_1.json').read_text())
for r in manifest['frames']:
 f=ROOT/'build/EP073/frames'/r['file']
 assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
 final=np.asarray(frame(r['scene']))
 assert np.array_equal(np.asarray(Image.open(f).convert('RGB')),final),(r['scene'],'final')
 for u in (0.0,.5):
  test=np.asarray(frame(r['scene'],u))
  assert test.shape==final.shape
print('EP073: PASS approved PNG SHA and dynamic renderer endpoint')

assert 2**10==1024 and 2**12==4096 and 32*1024==32768
