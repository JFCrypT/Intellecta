"""Sanity checks for the conceptual diagrams. Toy parameters are NOT deployable."""
import hashlib,hmac
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa,padding,ed25519
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag,InvalidSignature
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
# DH known toy example, validate mapping of public/secret powers and equality.
p,g,a,b=23,5,6,15
A=pow(g,a,p);B=pow(g,b,p)
assert (A,B,pow(B,a,p),pow(A,b,p))==(8,19,2,2)
print("DH didáctico (no seguro): A=8 B=19 Z=2; igualdad verificada")
# AES-GCM NIST known vector (zero key/nonce/plaintext for test only, not reuse).
aes=AESGCM(bytes(16))
nonce=bytes(12)
out=aes.encrypt(nonce,bytes(16),None)
assert out.hex()=="0388dace60b6a392f328c2b971b2fe78ab6e47d42cec13bdf53a67b21257bddf"
assert aes.decrypt(nonce,out,None)==bytes(16)
try: aes.decrypt(nonce,out[:-1]+bytes([out[-1]^1]),None)
except InvalidTag: pass
else: raise AssertionError("modified tag accepted")
print("AES-GCM: vector conocido, descifrado con misma clave y rechazo tag alterado")
m=b"Intellecta, ejemplo didactico"
sk=rsa.generate_private_key(public_exponent=65537,key_size=2048)
pk=sk.public_key()
oaep=padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()),algorithm=hashes.SHA256(),label=None)
assert sk.decrypt(pk.encrypt(m,oaep),oaep)==m
print("RSA-OAEP: pública cifra, privada descifra")
assert hashlib.sha256(b"abc").hexdigest()=="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
assert hmac.new(bytes([0x0b])*20,b"Hi There",hashlib.sha256).hexdigest()=="b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7"
print("SHA-256 y HMAC-SHA-256: vectores conocidos")
sk=ed25519.Ed25519PrivateKey.generate();pk=sk.public_key()
sig=sk.sign(m);pk.verify(sig,m)
try:pk.verify(sig,m+b"!")
except InvalidSignature:pass
else:raise AssertionError("modified message signature accepted")
print("Ed25519: firma privada, verificación pública y mensaje alterado rechazado")
# RFC 5869 test case 1
ikm=bytes([0x0b])*22
salt=bytes.fromhex("000102030405060708090a0b0c");info=bytes.fromhex("f0f1f2f3f4f5f6f7f8f9")
k=HKDF(algorithm=hashes.SHA256(),length=42,salt=salt,info=info).derive(ikm)
assert k.hex()=="3cb25f25faacd57a90434f64d0362f2a2d2d0a90cf1a5a4c5db02d56ecc4c5bf34007208d5b887185865"
print("HKDF-SHA256: vector RFC 5869 caso 1")
