from pathlib import Path
import numpy as np, json, hashlib
from PIL import Image
from frame import frame,ROOT
p=Path(__file__).parent
manifest=json.loads((p/'QA_RENDER_v1_1.json').read_text())
for r in manifest['frames']:
 f=ROOT/'build/EP085/frames'/r['file']
 assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
 final=np.asarray(frame(r['scene']))
 assert np.array_equal(np.asarray(Image.open(f).convert('RGB')),final),(r['scene'],'final')
 for u in (0.0,.5):
  test=np.asarray(frame(r['scene'],u))
  assert test.shape==final.shape
print('EP085: PASS approved PNG SHA and dynamic renderer endpoint')

import subprocess,sys
subprocess.run([sys.executable,str(p/"qa_numerica.py")],check=True)

# Ejecuta literalmente los bloques Python que aparecen en las escenas, no una transcripción alternativa.
import ast
tree=ast.parse((p/'visual.py').read_text())
blocks=[]
for x in ast.walk(tree):
 if isinstance(x,ast.Call) and isinstance(x.func,ast.Name) and x.func.id=='code':
  if isinstance(x.args[1],ast.List): blocks.append(ast.literal_eval(x.args[1]))
groups={s[0]:s for s in blocks}
ns={}
for first in ('import numpy as np','def ik(p,sign=1):','print(fk(ik([.20,.15], 1)))','A=np.array([.16,.10])'):
 exec('\n'.join(groups[first]),ns)
assert np.allclose(ns['fk']([0,np.pi/2]),[.2,.15],atol=1e-15)
assert ns['err'].max()<1e-12
print('PASS literal Python blocks from approved frames')
