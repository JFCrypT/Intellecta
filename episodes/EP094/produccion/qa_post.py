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
from cryptography.hazmat.primitives.kdf.argon2 import Argon2id
from cryptography.exceptions import InvalidKey
import cryptography
k=Argon2id(salt=b'\x02'*16,length=32,iterations=3,lanes=4,memory_cost=32,secret=b'\x03'*8,ad=b'\x04'*12)
expected='0d640df58d78766c08c037a34a8b53c9d01ef0452d75b65eb52520e96b01e659'
assert k.derive(b'\x01'*32).hex()==expected
n={'P':b'ejemplo-ficticio-no-produccion'}
run(EP,4,n);a=n['phc'];run(EP,4,n);b=n['phc'];p=a.split('$')
decode=lambda v:base64.b64decode(v+'='*(-len(v)%4),validate=True)
assert p[3]=='m=65536,t=3,p=4' and len(decode(p[4]))==16 and len(decode(p[5]))==32
assert p[4]!=b.split('$')[4] and p[5]!=b.split('$')[5]
n['phc']=a;run(EP,5,n);assert n['valido']
for x in [b'ficticio-incorrecto',b'',b'ejemplo-ficticio-no-produccion ']:
 n['P']=x;run(EP,5,n);assert not n['valido']
qa.update(rfc9106_known_answer=True,PHC_parameters=p[3],salt_bytes=16,tag_bytes=32,verified=True,rejected_incorrect=3,code_exact_executed=2,cryptography_version=cryptography.__version__,limit='No política regulatoria o seguridad absoluta; ejemplo ficticio local.')

(P/'QA_POST_V1_1.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
print(qa)
