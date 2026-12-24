"""Independent comparison with OpenSSL for deterministic non-secret test inputs."""
import random,subprocess
from model import trace,decrypt
def verify():
    rng=random.Random(197)
    for n in (16,24,32):
        for _ in range(40):
            p=rng.randbytes(16);k=rng.randbytes(n)
            ref=subprocess.run(['openssl','enc',f'-aes-{8*n}-ecb','-K',k.hex(),'-nopad','-nosalt'],input=p,check=True,capture_output=True).stdout
            assert ref==trace(p,k)[-1][-1]
            assert decrypt(ref,k)==p
    return 120
if __name__=='__main__':print(verify(),'blocks PASS')
