from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from visual import card
def frame(i,u=1):return card(i)
if __name__=='__main__':
 import json,hashlib
 from PIL import Image,ImageChops
 m=json.loads((HERE/'QA_RENDER_v1_1.json').read_text())
 root=HERE.parents[2]
 for r in m['frames']:
  p=root/'build/CS031/frames'/r['file']
  assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
  assert ImageChops.difference(frame(r['scene']).convert('RGB'),Image.open(p).convert('RGB')).getbbox() is None
 print('PASS: 4 láminas exactas, imágenes silenciosas.')
