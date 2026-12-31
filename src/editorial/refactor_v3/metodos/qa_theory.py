"""Verify models numerically/symbolically and cryptography known-answer tests."""
import json, hashlib,hmac
from pathlib import Path
from fractions import Fraction as Q
from decimal import Decimal,localcontext
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives import hashes,serialization
from cryptography.hazmat.primitives.asymmetric import ed25519,rsa,padding
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.exceptions import InvalidTag,InvalidSignature
from fontTools.ttLib import TTFont
p=Path(__file__).resolve().parent
orig=json.loads((p.parent/'source/qa_methods.json').read_text())
# EP007 exact arithmetic and independent closed form
w,eta=sp.symbols('w eta',real=True);J=(w-2)**2;grad=sp.diff(J,w);assert grad==2*w-4
assert sp.expand(w-eta*grad-2-(1-2*eta)*(w-2))==0
tests={}
for h in [Q(1,5),Q(9,10),Q(11,10)]:
 vals=[Q(-1)]
 for _ in range(12):vals.append(vals[-1]-h*2*(vals[-1]-2))
 assert all(v-2 == -3*(1-2*h)**k for k,v in enumerate(vals))
 tests[str(h)]={'factor':str(1-2*h),'w':[float(x)for x in vals],'loss':[float((v-2)**2)for v in vals]}
assert tests['1/5']['w'][:5]==[-1,.2,.92,1.352,1.6112]
assert abs(1-2*Q(1,5))<1 and abs(1-2*Q(9,10))<1 and abs(1-2*Q(11,10))>1
# EP010 exact Newton and high precision root bound
X=[Q(2)]
for _ in range(4):X.append(X[-1]-(X[-1]**2-2)/(2*X[-1]))
assert X[1]==Q(3,2) and X[2]==Q(17,12)
assert all(np.isclose(float(v),orig['EP010']['x'][i]) for i,v in enumerate(X))
with localcontext() as c:
 c.prec=60
 root=Decimal(2).sqrt(); errors=[abs(Decimal(x.numerator)/Decimal(x.denominator)-root)for x in X]
 assert errors[-1]<Decimal('2e-12')
 # for f=x²−2 Newton error exactly e²/(2x) in this positive branch
 for i in range(4):
  xx=Decimal(X[i].numerator)/Decimal(X[i].denominator)
  assert abs(errors[i+1]-errors[i]**2/(2*xx))<Decimal('1e-55')
# EP011 exact RC
R=1000; C=Q(100,10**6);tau=R*C;assert tau==Q(1,10)
s,t=sp.symbols('s t',positive=True)
H=1/(1+sp.Rational(1,10)*s);V=H/s;assert sp.simplify(V-(1/s-1/(s+10)))==0
v=1-sp.exp(-10*t)
assert sp.simplify(sp.Rational(1,10)*sp.diff(v,t)+v)==1 and v.subs(t,0)==0 and sp.limit(v,t,sp.oo)==1
assert sp.simplify(sp.laplace_transform(v,t,s,noconds=True)-V)==0
tt=np.linspace(0,.5,501); numerical=solve_ivp(lambda t,v:(1-v)/.1,(0,.5),[0],t_eval=tt,rtol=1e-11,atol=1e-13)
maxerr=float(np.max(np.abs(numerical.y[0]-(1-np.exp(-10*tt)))));assert maxerr<1e-10
# CS012 exact teaching example and algorithm tests.
P,G,a,b=23,5,6,15
assert len({pow(G,k,P)for k in range(22)})==22
A,B=pow(G,a,P),pow(G,b,P); assert (A,B,pow(B,a,P),pow(A,b,P))==(8,19,2,2)
# Known AES-GCM vector zero key, IV and one block plaintext; tag tampering fails.
k=bytes(16); nonce=bytes(12); msg=bytes(16)
gcm=AESGCM(k); ct=gcm.encrypt(nonce,msg,None)
assert ct.hex()=='0388dace60b6a392f328c2b971b2fe78ab6e47d42cec13bdf53a67b21257bddf'
assert gcm.decrypt(nonce,ct,None)==msg
try:gcm.decrypt(nonce,ct[:-1]+bytes([ct[-1]^1]),None);raise AssertionError('accepted tampered tag')
except InvalidTag:pass
# SHA-256 NIST known answer. HMAC RFC 4231 case 1.
assert hashlib.sha256(b'abc').hexdigest()=='ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
assert hmac.new(bytes.fromhex('0b'*20),b'Hi There',hashlib.sha256).hexdigest()=='b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7'
# HKDF RFC 5869 case 1
okm=HKDF(algorithm=hashes.SHA256(),length=42,salt=bytes.fromhex('000102030405060708090a0b0c'),info=bytes.fromhex('f0f1f2f3f4f5f6f7f8f9')).derive(bytes.fromhex('0b'*22))
assert okm.hex()=='3cb25f25faacd57a90434f64d0362f2a2d2d0a90cf1a5a4c5db02d56ecc4c5bf34007208d5b887185865'
# Ed25519 RFC 8032 test vector 1.
sk=ed25519.Ed25519PrivateKey.from_private_bytes(bytes.fromhex('9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60'))
pk=sk.public_key();assert pk.public_bytes(serialization.Encoding.Raw,serialization.PublicFormat.Raw).hex()=='d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a'
sig=sk.sign(b'');assert sig.hex()=='e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e065224901555fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b'
pk.verify(sig,b'')
try:pk.verify(sig,b'tampered');raise AssertionError('accepted altered message')
except InvalidSignature:pass
# RSA OAEP round trip using ephemeral standard-size key (not a published test vector).
priv=rsa.generate_private_key(public_exponent=65537,key_size=2048);oaep=padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),algorithm=hashes.SHA256(),label=None);msg=b'Intellecta QA'
ciph=priv.public_key().encrypt(msg,oaep);assert priv.decrypt(ciph,oaep)==msg
# Font coverage as an additional no-placeholder guard.
cm=TTFont('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf').getBestCmap()
missing={}
for sfile in ['metodos_v3.py','cs012.py']:
 chars={c for c in (p/sfile).read_text() if ord(c)>127};missing[sfile]=[c for c in sorted(chars) if ord(c) not in cm]
assert not any(missing.values()),missing
out={'status':'PASS','EP007':{'exact_gradient':str(grad),'tests':tests,'condition':'0<eta<1 for specific quadratic'},'EP010':{'exact_iterates':[str(x)for x in X],'errors_60digit':[str(e)for e in errors],'last_error':str(errors[-1]),'local_error_identity':'e[n+1]=e[n]^2/(2*x[n])'},'EP011':{'R_ohm':R,'C_F':float(C),'tau_s':float(tau),'H':str(H),'V':str(V),'v_at_tau':float(v.subs(t,sp.Rational(1,10))),'numerical_501_samples_max_error_V':maxerr,'laplace_and_ODE_exact':True},'CS012':{'p':P,'g':G,'a':a,'b':b,'A':A,'B':B,'s':pow(B,a,P),'g_order':22,'AES_GCM_KAT_and_tamper':True,'SHA256_KAT':True,'HMAC_RFC4231_KAT':True,'HKDF_RFC5869_KAT':True,'Ed25519_RFC8032_KAT_and_tamper':True,'RSA_OAEP_roundtrip':True},'font_missing':missing}
(p/'qa_theory.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
