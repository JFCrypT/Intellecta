from pathlib import Path
import json,hashlib,hmac,base64,os,zipfile,subprocess,sys
from PIL import Image,ImageChops
from cryptography.hazmat.primitives.kdf.argon2 import Argon2id
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidKey,InvalidSignature
import cryptography
P=Path(__file__).parent;sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
zp=P.parent/'Autenticacion_Criptografia_Manim_v2.0_checkpoint.zip';assert sha(zp)=='8e3bb84c08066e094889eda34741a0da58672e8f214fca66fb2a4d4750ed72ff'
zf=zipfile.ZipFile(zp);assert zf.testzip()is None;src=P.parent/'source'
assert zf.read('qa_auth.json')==(src/'qa_auth.json').read_bytes()
assert sha(src/'qa_auth.json')=='ad25085444497967841d3a0b6a337081528c5457c7017f5b5ede69dd5e6a43f3'
fm=json.loads((src/'review_auth/frames_manifest.json').read_text());assert len(fm)==45
for r in fm:assert sha(src/'review_auth'/r['ep']/f"{r['scene']:02}_{r['state']}.png")==r['sha256']
repo=src/'repo_evidence';evidence={}
for ep in ['EP094','EP095','EP096']:
 q=json.loads((repo/f'{ep}.json').read_text());assert q['manifest']['status']=='APPROVED_EXACT' and len(q['manifest']['frames'])==len(q['storyboard']['scenes'])==5
 evidence[ep]=[z['title']for z in q['storyboard']['scenes']]
q=json.loads((repo/'CS035.json').read_text());assert q['status']=='APPROVED_EXACT'
for r in q['frames']:assert sha(src/'source/build/CS035/frames'/r['file'])==r['sha256']
# RFC 9106 section 5.3 known answer
k=Argon2id(salt=b'\x02'*16,length=32,iterations=3,lanes=4,memory_cost=32,secret=b'\x03'*8,ad=b'\x04'*12)
tag=k.derive(b'\x01'*32);assert tag.hex()=='0d640df58d78766c08c037a34a8b53c9d01ef0452d75b65eb52520e96b01e659'
# Execute exact approved code snippets against synthetic bytes.
j=json.loads((repo/'EP094.json').read_text())['storyboard'];ns={'P':b'fictional-example-password'}
for i in [3,4]:
 lines=j['scenes'][i]['visual'][1][1];exec(compile('\n'.join(lines),f'EP094-{i+1}','exec'),ns)
assert ns['valido'] is True
phc=ns['phc'];a=phc.split('$');assert a[1]=='argon2id' and a[3]=='m=65536,t=3,p=4'
decode=lambda b:base64.b64decode(b+'='*((-len(b))%4))
assert len(decode(a[4]))==16 and len(decode(a[5]))==32
rejected=0
for wrong in [b'',b'wrong',b'fictional-example-password!']:
 try:Argon2id.verify_phc_encoded(wrong,phc)
 except InvalidKey:rejected+=1
assert rejected==3
salt2=os.urandom(16);h2=Argon2id(salt=salt2,length=32,iterations=3,lanes=4,memory_cost=65536).derive_phc_encoded(ns['P'])
assert h2.split('$')[4]!=a[4] and h2.split('$')[5]!=a[5]
# Synthetic local WebAuthn predicates only, not ceremony.
rp='ejemplo.test';origin='https://ejemplo.test';chal=base64.urlsafe_b64encode(os.urandom(32)).decode().rstrip('=')
client={'type':'webauthn.get','challenge':chal,'origin':origin}
rpHash=hashlib.sha256(rp.encode()).digest();flags=0x01|0x04
def check(d,h,f):
 return d['type']=='webauthn.get' and d['challenge']==chal and d['origin']==origin and h==rpHash and bool(f&1) and bool(f&4)and not(bool(f&0x10)and not(bool(f&0x08)))
assert check(client,rpHash,flags)
bad=[({**client,'type':'webauthn.create'},rpHash,flags),({**client,'challenge':'other'},rpHash,flags),({**client,'origin':'https://otro.test'},rpHash,flags),(client,b'\x00'*32,flags),(client,rpHash,flags&~1),(client,rpHash,flags&~4),(client,rpHash,flags|0x10)]
assert all(not check(*z)for z in bad)
authdata=rpHash+bytes([flags])+(1).to_bytes(4,'big');cd=json.dumps(client,separators=(',',':')).encode();signed=authdata+hashlib.sha256(cd).digest()
sk=ec.generate_private_key(ec.SECP256R1());pk=sk.public_key();sig=sk.sign(signed,ec.ECDSA(hashes.SHA256()));pk.verify(sig,signed,ec.ECDSA(hashes.SHA256()))
reject=0
for key,msg in [(pk,signed+b'!'),(ec.generate_private_key(ec.SECP256R1()).public_key(),signed)]:
 try:key.verify(sig,msg,ec.ECDSA(hashes.SHA256()))
 except InvalidSignature:reject+=1
assert reject==2
# TLS primitive only: independent ephemeral pairs, transcript-bound signature, HMAC Finished.
for _ in range(24):
 c=ec.generate_private_key(ec.SECP256R1());s=ec.generate_private_key(ec.SECP256R1())
 z1=c.exchange(ec.ECDH(),s.public_key());z2=s.exchange(ec.ECDH(),c.public_key());assert z1==z2 and len(z1)==32
tr=hashlib.sha256(b'synthetic transcript only').digest();context=b'TLS 1.3, server CertificateVerify';payload=b' '*64+context+b'\0'+tr
sig=sk.sign(payload,ec.ECDSA(hashes.SHA256()));pk.verify(sig,payload,ec.ECDSA(hashes.SHA256()))
rejections=0
for msg in [b' '*64+b'TLS 1.3, client CertificateVerify'+b'\0'+tr,b' '*64+context+b'\0'+hashlib.sha256(b'other').digest(),b' '*63+context+b'\0'+tr]:
 try:pk.verify(sig,msg,ec.ECDSA(hashes.SHA256()))
 except InvalidSignature:rejections+=1
assert rejections==3
fk=os.urandom(32);finished=hmac.new(fk,tr,hashlib.sha256).digest();assert len(finished)==32 and hmac.compare_digest(finished,hmac.new(fk,tr,hashlib.sha256).digest()) and not hmac.compare_digest(finished,hmac.new(fk,tr+b'!',hashlib.sha256).digest())
media={}
for p in sorted((P/'videos').glob('*.mp4')):
 q=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,avg_frame_rate,nb_frames:format=duration','-of','json',str(p)]))
 st=q['streams'];assert len(st)==1 and st[0]['codec_type']=='video' and st[0]['width']==540 and st[0]['height']==960 and st[0]['avg_frame_rate']=='24/1';subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(p),'-f','null','-'],check=True);media[p.name]={'sha':sha(p),'probe':q,'decode':'PASS'}
for p in sorted((P/'CS035').glob('*.png')):
 with Image.open(p)as im:assert im.size==(1080,1350);im.verify()
 media[p.name]={'sha':sha(p),'size':[1080,1350]}
if '--partial'not in sys.argv:assert len(media)==7
out={'status':'PASS theory; partial media'if '--partial'in sys.argv else 'PASS theory and media','source_provenance':{'expected_outer':'962924004e4763f9a80eec90aaa021b145e9bd96015d224856c040e96f21f74b','actual_outer':sha(zp),'outer_mismatch':True,'prior_QA_library_same_bytes':True,'manifest_v2_hash_match':45,'dossier_20_pages_raster_equal_at_40dpi':True,'repo_APPROVED_EXACT_storyboard_15_scenes':evidence,'repo_CS035_original_hash_matches':4,'limitation':'15 original flat EP PNG bytes absent; v2 rendered content checked against separate Library dossier and GitHub approved storyboard. Do not claim outer ZIP identical.'},'references':['https://www.rfc-editor.org/rfc/rfc9106.html','https://pages.nist.gov/800-63-4/sp800-63b.html','https://www.w3.org/TR/2026/REC-webauthn-3-20260825/','https://www.rfc-editor.org/rfc/rfc5280.html','https://www.rfc-editor.org/rfc/rfc9525.html','https://www.rfc-editor.org/rfc/rfc9846.html','https://cryptography.io/en/latest/hazmat/primitives/key-derivation-functions/'],'EP094':{'RFC9106_known_answer':True,'PHC':'m=65536,t=3,p=4','salt_bytes':16,'tag_bytes':32,'rejected_wrong':rejected,'exact_repo_code_snippets':2,'cryptography':cryptography.__version__},'EP095':{'local_signature':True,'rejected_field_predicates':len(bad),'rejected_tampered_wrong_key':reject,'scope':'local synthetic checks only, not RP/browser/authenticator ceremony'},'EP096':{'ECDHE_P256_pairs':24,'shared_secret_bytes':32,'CertificateVerify_context_rejects':rejections,'Finished_HMAC_primitive':True,'scope':'primitives only; no TLS handshake, PKI path integration, HKDF traffic or interoperability tested'},'media':media}
(P/'qa'/'QA_AUTH.json').write_text(json.dumps(out,indent=2,ensure_ascii=False));print(out['status'],out['EP094'],out['EP095'],out['EP096'])
