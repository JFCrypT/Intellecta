"""Auditoría teórica y visual posterior a aprobación. No genera audio ni video."""
from pathlib import Path
import math,hashlib,json,sys,random,base64,hmac
import numpy as np
from PIL import Image,ImageChops
from frame import frame,s,ROOT
P=Path(__file__).resolve().parent
EP=s['episode'];B=ROOT/'build'/EP/'frames'
records=json.loads((P/'QA_RENDER_v1_1.json').read_text())['frames']
assert len(records)==5
for r in records:
 f=B/r['file'];assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
 with Image.open(f) as im:
  assert im.size==(1080,1920);ref=im.convert('RGB')
 assert ImageChops.difference(ref,frame(r['scene'],1)).getbbox() is None
 assert ImageChops.difference(ref.crop((67,489,953,1370)),frame(r['scene'],.3).crop((67,489,953,1370))).getbbox() is not None
def scene(ep,i):
 p=ROOT/'episodes'/ep/'produccion'/'storyboard.json'
 return json.loads(p.read_text())['scenes'][i-1]
def run(ep,i,ns):
 a=scene(ep,i);assert a['visual'][0]=='code';exec(compile("\n".join(a['visual'][1][1]),f'{ep}:{i}','exec'),ns)
qa={'status':'PASS_POST_APROBACION_TEORICA','ep':EP,'approved_png_sha_pixel_exact':5,'scene_content_dynamic':5,'scope':'QA teórica; no audio/video final ni publicación.'}
n={};run('EP088',5,n);run(EP,4,n);assert n['top'].tolist()==[0,1]
assert np.allclose(n['s'],[3/math.sqrt(10),1/math.sqrt(10),0])
assert math.degrees(math.acos(n['s'][0]))>18
rng=random.Random(28089);checked=0
for _ in range(500):
 a,b=([rng.randint(-100,100) for _ in range(3)] for i in range(2))
 if not any(a) or not any(b):continue
 dot=sum(x*y for x,y in zip(a,b));norm=math.sqrt(sum(x*x for x in a))*math.sqrt(sum(y*y for y in b))
 assert abs(dot/norm-float(np.dot(a,b)/np.linalg.norm(a)/np.linalg.norm(b)))<1e-12;checked+=1
assert (len({'D1'}&{'D1','D2'})/2,len({'D1'}&{'D1','D2'})/len({'D1'}))==(.5,1)
assert 'coseno del ángulo' in scene(EP,2)['definition']
qa.update(scores=n['s'].tolist(),rank=n['top'].tolist(),precision_at2=.5,recall_at2=1,independent_vectors=checked,code_exact_executed=True,limit='Coseno no probabilidad; ejemplo sintético no benchmark ni ANN.')

(P/'QA_POST_V1_1.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
print(qa)
