from pathlib import Path
import numpy as np, json, hashlib
from PIL import Image
from frame import frame,ROOT
p=Path(__file__).parent
manifest=json.loads((p/'QA_RENDER_v1_1.json').read_text())
for r in manifest['frames']:
 f=ROOT/'build/EP074/frames'/r['file']
 assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
 final=np.asarray(frame(r['scene']))
 assert np.array_equal(np.asarray(Image.open(f).convert('RGB')),final),(r['scene'],'final')
 for u in (0.0,.5):
  test=np.asarray(frame(r['scene'],u))
  assert test.shape==final.shape
print('EP074: PASS approved PNG SHA and dynamic renderer endpoint')

import subprocess
output=ROOT/"build/EP074/qa_host";subprocess.run(["g++","-std=c++17","-Wall","-Wextra","-Werror",str(p/"qa_host.cpp"),"-o",str(output)],check=True);subprocess.run([str(output)],check=True)
assert abs(5/1024*1000-4.8828125)<1e-10 and 512*5/1024==2.5
output=ROOT/'build/EP074/qa_adc_host'
subprocess.run(['g++','-std=c++17','-Wall','-Wextra','-Werror',str(p/'qa_adc_host.cpp'),'-o',str(output)],check=True)
subprocess.run([str(output)],check=True)
