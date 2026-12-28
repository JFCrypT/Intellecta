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
for _ in range(24):
 a=ec.generate_private_key(ec.SECP256R1());b=ec.generate_private_key(ec.SECP256R1())
 z=a.exchange(ec.ECDH(),b.public_key());assert z==b.exchange(ec.ECDH(),a.public_key()) and len(z)==32
 assert z!=a.exchange(ec.ECDH(),ec.generate_private_key(ec.SECP256R1()).public_key())
transcript=b'fictional-handshake-transcript-not-real';th=hashlib.sha256(transcript).digest()
data=b'\x20'*64+b'TLS 1.3, server CertificateVerify'+b'\x00'+th
a=ec.generate_private_key(ec.SECP256R1());sig=a.sign(data,ec.ECDSA(hashes.SHA256()));a.public_key().verify(sig,data,ec.ECDSA(hashes.SHA256()))
for wrong in [transcript,th,b'\x20'*64+b'TLS 1.3, client CertificateVerify'+b'\x00'+th]:
 try:a.public_key().verify(sig,wrong,ec.ECDSA(hashes.SHA256()));raise AssertionError()
 except InvalidSignature:pass
f=hmac.new(b'\x01'*32,th,hashlib.sha256).digest();assert len(f)==32
assert f!=hmac.new(b'\x01'*32,hashlib.sha256(transcript+b'!').digest(),hashlib.sha256).digest()
qa.update(ECDHE_P256_pairs=24,shared_secret_bytes=32,CertificateVerify_structure_verified=True,wrong_signature_context_tests=3,Finished_HMAC_primitive=True,limit='Primitivas aisladas. Sin prueba integral de PKI, handshake TLS, HKDF de tráfico ni interoperabilidad.')

(P/'QA_POST_V1_1.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
print(qa)
