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
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidSignature
rp='example.test';origin='https://example.test';challenge=base64.urlsafe_b64encode(bytes(range(32))).decode().rstrip('=')
key=ec.generate_private_key(ec.SECP256R1())
def A(rpid=rp,flag=5):return hashlib.sha256(rpid.encode()).digest()+bytes([flag])+bytes(4)
def C(type='webauthn.get',ch=challenge,ori=origin):return json.dumps({'type':type,'challenge':ch,'origin':ori},separators=(',',':')).encode()
def sign(a,c,k=key):return k.sign(a+hashlib.sha256(c).digest(),ec.ECDSA(hashes.SHA256()))
def check(a,c,s,uv):
 d=json.loads(c);f=a[32]
 if (d['type'],d['challenge'],d['origin'])!=('webauthn.get',challenge,origin):return False
 if a[:32]!=hashlib.sha256(rp.encode()).digest() or not f&1:return False
 if uv and not f&4:return False
 if f&16 and not f&8:return False
 try:key.public_key().verify(s,a+hashlib.sha256(c).digest(),ec.ECDSA(hashes.SHA256()))
 except InvalidSignature:return False
 return True
a,c=A(),C();s=sign(a,c)
assert check(a,c,s,True)
cases=[(A(),C(ch='WRONG'),True),(A(),C(ori='https://other.test'),True),(A(),C(type='webauthn.create'),True),(A('other.test'),C(),True),(A(flag=4),C(),False),(A(flag=1),C(),True),(A(flag=21),C(),True)]
for aa,cc,uv in cases:assert not check(aa,cc,sign(aa,cc),uv)
assert check(A(flag=1),C(),sign(A(flag=1),C()),False)
assert not check(a,c+b' ',s,True)
assert not check(a,c,sign(a,c,ec.generate_private_key(ec.SECP256R1())),True)
qa.update(primitive_signed=True,field_rejections=7,tampered_and_wrong_key_rejected=True,UP_mandatory=True,UV_if_required=True,limit='Simulación de predicados y firmas locales. Sin ceremonia WebAuthn, RP, navegador ni autenticador real.')

(P/'QA_POST_V1_1.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
print(qa)
