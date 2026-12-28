from pathlib import Path
import numpy as np, json, hashlib
from PIL import Image
from frame import frame,ROOT
p=Path(__file__).parent
manifest=json.loads((p/'QA_RENDER_v1_1.json').read_text())
for r in manifest['frames']:
 f=ROOT/'build/EP075/frames'/r['file']
 assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
 final=np.asarray(frame(r['scene']))
 assert np.array_equal(np.asarray(Image.open(f).convert('RGB')),final),(r['scene'],'final')
 for u in (0.0,.5):
  test=np.asarray(frame(r['scene'],u))
  assert test.shape==final.shape
print('EP075: PASS approved PNG SHA and dynamic renderer endpoint')

from fractions import Fraction
i=Fraction(5-2,330);power=i*i*330
assert round(float(i)*1000,2)==9.09 and round(float(power)*1000,2)==27.27
print("PASS corriente y potencia LED")
