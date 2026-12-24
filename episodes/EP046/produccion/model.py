"""Toy modular relation and actual ML-KEM CLI verification; temporary keys only."""
from pathlib import Path
import tempfile,subprocess
import numpy as np
q=17;A=np.array([[2,5],[4,3]]);s=np.array([4,2]);e=np.array([1,-1]);b=(A@s+e)%q
PARAMS=[(512,800,1632,768),(768,1184,2400,1088),(1024,1568,3168,1568)]
def cmd(*args):return subprocess.run(['openssl',*args],capture_output=True,check=True)
def verify():
    assert np.array_equal(A@s,[18,22]);assert np.array_equal(b,[2,4])
    # No keys or secret bytes leave the temporary directory. Native OpenSSL FIPS203 implementation.
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp);priv=p/'key.pem';pub=p/'pub.pem';ct=p/'cipher.bin';ss=p/'s.bin';sr=p/'r.bin'
        for bits,ek,dk,clen in PARAMS:
            cmd('genpkey','-algorithm',f'ML-KEM-{bits}','-out',str(priv))
            cmd('pkey','-in',str(priv),'-pubout','-out',str(pub))
            cmd('pkeyutl','-encap','-pubin','-inkey',str(pub),'-out',str(ct),'-secret',str(ss))
            cmd('pkeyutl','-decap','-inkey',str(priv),'-in',str(ct),'-secret',str(sr))
            assert len(ct.read_bytes())==clen and len(ss.read_bytes())==32 and ss.read_bytes()==sr.read_bytes()
            c=bytearray(ct.read_bytes());c[0]^=1;ct.write_bytes(c)
            cmd('pkeyutl','-decap','-inkey',str(priv),'-in',str(ct),'-secret',str(sr))
            assert ss.read_bytes()!=sr.read_bytes()
            print(f'ML-KEM-{bits}: ciphertext {clen} B; shared secret 32 B; agreed; tamper caused different secret (implicit rejection)')
if __name__=='__main__':verify()
