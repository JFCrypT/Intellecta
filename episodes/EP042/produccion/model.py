"""Illustrative block-mode traces, not a production encryption API."""
import sys
from pathlib import Path
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
# independent educational AES from EP038
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'EP038'/'produccion'))
import importlib.util
spec=importlib.util.spec_from_file_location('aes_core',Path(__file__).resolve().parents[2]/'EP038'/'produccion'/'model.py');aes=importlib.util.module_from_spec(spec);spec.loader.exec_module(aes);trace=aes.trace
K=bytes.fromhex('2b7e151628aed2a6abf7158809cf4f3c')
P=bytes.fromhex('6bc1bee22e409f96e93d7e117393172aae2d8a571e03ac9c9eb76fac45af8e51')
IV=bytes(range(16))
CTR=bytes.fromhex('f0f1f2f3f4f5f6f7f8f9fafbfcfdfeff')
def E(x,k=K):return trace(x,k)[-1][-1]
def xor(x,y):return bytes(a^b for a,b in zip(x,y))
def mode(name,p=P):
    s=IV; result=[]
    for i in range(0,len(p),16):
        x=p[i:i+16]
        if name=='ECB':c=E(x)
        elif name=='CBC':c=E(xor(x,s));s=c
        elif name=='CFB':c=xor(x,E(s));s=c
        elif name=='OFB':s=E(s);c=xor(x,s)
        elif name=='CTR':c=xor(x,E((int.from_bytes(CTR,'big')+i//16).to_bytes(16,'big')))
        else:raise ValueError(name)
        result.append(c)
    return b''.join(result)
V={
'ECB':'3ad77bb40d7a3660a89ecaf32466ef97f5d3d58503b9699de785895a96fdbaaf',
'CBC':'7649abac8119b246cee98e9b12e9197d5086cb9b507219ee95db113a917678b2',
'CFB':'3b3fd92eb72dad20333449f8e83cfb4ac8a64537a0b3a93fcde3cdad9f1ce58b',
'OFB':'3b3fd92eb72dad20333449f8e83cfb4a7789508d16918f03f53c52dac54ed825',
'CTR':'874d6191b620e3261bef6864990db6ce9806f66b7970fdff8617187bb9fffdff'}
GCM_C='0388dace60b6a392f328c2b971b2fe78';GCM_T='ab6e47d42cec13bdf53a67b21257bddf'
def verify():
    for name,val in V.items():
        x=mode(name)
        assert x.hex()==val,(name,x.hex())
        m={'ECB':modes.ECB(),'CBC':modes.CBC(IV),'CFB':modes.CFB(IV),'OFB':modes.OFB(IV),'CTR':modes.CTR(CTR)}[name]
        enc=Cipher(algorithms.AES(K),m).encryptor();assert enc.update(P)+enc.finalize()==x
    a=AESGCM(bytes(16));c=a.encrypt(bytes(12),bytes(16),None)
    assert c.hex()==GCM_C+GCM_T
    assert a.decrypt(bytes(12),c,None)==bytes(16)
    try:a.decrypt(bytes(12),bytes([c[0]^1])+c[1:],None)
    except Exception:pass
    else:raise AssertionError('modified ciphertext accepted')
    from cryptography.exceptions import InvalidTag
    # Prueba didáctica independiente de autenticación de datos asociados.
    b=AESGCM(bytes([1])*16); n=bytes(12); aad=b'metadata'
    authenticated=b.encrypt(n,b'payload',aad)
    assert b.decrypt(n,authenticated,aad)==b'payload'
    try:b.decrypt(n,authenticated,b'metadata altered')
    except InvalidTag:pass
    else:raise AssertionError('modified AAD accepted')
    for name in V:
        r=mode(name,P[:16]*2)
        assert (r[:16]==r[16:])==(name=='ECB')
    return '5 official NIST two-block vectors, 5 independent OpenSSL-backed comparisons, GCM vector, ciphertext and AAD tamper rejection, 5 repeated block checks'
if __name__=='__main__':print(verify())
