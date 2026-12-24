"""AES from FIPS 197, for teaching only; not constant time or a production cipher."""
P = bytes.fromhex("6bc1bee22e409f96e93d7e117393172a")
K = bytes.fromhex("2b7e151628aed2a6abf7158809cf4f3c")
def mul(a,b):
    x=0
    for _ in range(8):
        if b&1: x^=a
        a=((a<<1)^ (0x11b if a&0x80 else 0))&255
        b>>=1
    return x
def power(a,n):
    x=1
    while n:
        if n&1:x=mul(x,a)
        a=mul(a,a); n>>=1
    return x
def rol(a,n):return ((a<<n)|(a>>(8-n)))&255
def box(a):
    b=power(a,254) if a else 0
    return b^rol(b,1)^rol(b,2)^rol(b,3)^rol(b,4)^0x63
SBOX=bytes(box(i) for i in range(256))
def xor(a,b):return bytes(x^y for x,y in zip(a,b))
def sub(s):return bytes(SBOX[x] for x in s)
def shift(s):return bytes(s[r+4*((c+r)%4)] for c in range(4) for r in range(4))
M=((2,3,1,1),(1,2,3,1),(1,1,2,3),(3,1,1,2))
def mix(s):
    return bytes(mul(M[r][0],s[4*c])^mul(M[r][1],s[4*c+1])^mul(M[r][2],s[4*c+2])^mul(M[r][3],s[4*c+3]) for c in range(4) for r in range(4))
def expand(k):
    nk=len(k)//4
    assert nk in (4,6,8)
    nr=nk+6
    w=[k[i:i+4] for i in range(0,len(k),4)]; rc=1
    for i in range(nk,4*(nr+1)):
        t=w[-1]
        if i%nk==0:
            t=xor(sub(t[1:]+t[:1]),bytes((rc,0,0,0)));rc=mul(rc,2)
        elif nk==8 and i%nk==4:t=sub(t)
        w.append(xor(w[i-nk],t))
    return [b''.join(w[i:i+4]) for i in range(0,len(w),4)]
def trace(p=P,k=K):
    keys=expand(k); s=xor(p,keys[0]); states=[(0,'AddRoundKey',s)]
    for r in range(1,len(keys)):
        s=sub(s);states.append((r,'SubBytes',s))
        s=shift(s);states.append((r,'ShiftRows',s))
        if r!=len(keys)-1:
            s=mix(s);states.append((r,'MixColumns',s))
        s=xor(s,keys[r]);states.append((r,'AddRoundKey',s))
    return states
def decrypt(c,k):
    """Inverse cipher; educational only."""
    keys=expand(k)
    invbox=bytes(SBOX.index(i) for i in range(256))
    def inv_shift(s):
        return bytes(s[r+4*((col-r)%4)] for col in range(4) for r in range(4))
    def inv_mix(s):
        matrix=((14,11,13,9),(9,14,11,13),(13,9,14,11),(11,13,9,14))
        return bytes(mul(matrix[r][0],s[4*col])^mul(matrix[r][1],s[4*col+1])^mul(matrix[r][2],s[4*col+2])^mul(matrix[r][3],s[4*col+3]) for col in range(4) for r in range(4))
    s=xor(c,keys[-1])
    for r in range(len(keys)-2,0,-1):
        s=bytes(invbox[x] for x in inv_shift(s))
        s=inv_mix(xor(s,keys[r]))
    return xor(bytes(invbox[x] for x in inv_shift(s)),keys[0])

# NIST AES_Core128.pdf, first block, pages 1-2. Each column serialized sequentially.
EXPECTED="""40BFABF406EE4D3042CA6B997A5C5816
090862BF6F28E3042C747FEEDA4A6A47
09287F476F746ABF2C4A6204DA08E3EE
529F16C2978615CAE01AAE54BA1A2659
F265E8D51FD2397BC3B9976D9076505C
894D9B03C0B512212E56883C6038534A
89B5884AC05653032E389B21604D123C
0F31E929319A3558AEC9589339F04D87
FDF37CDB4B0C8C1BF7FCD8E94AA9BBF8
540D10B9B3FE64AF68B0611ED6D3EA41
54FE6141B3B0EAB968D310AFD60D641E
9151ABE1E5541CFD014A713EDA7E3134
ACD1EC9CA242E2C31F690F7AB704B90F
913ECEDE3A2C982EC0F976DAA9F25676
912C76763AF956DEC0F2CE2EA93E98DA
4D25CB1EECF716467658C73B49BCC9E9
A2616E5F44A54D39C029E20092B764E9
3AEF9FCF1B06E312BAA598634FA9431E
3A06981E1BA543CFBAA99F124FEFE363
F89B35EC4E40724E025B00C734D7D81B
2C4AF31432C3EFC9C8A9B87B252ECDA7
71D60DFA232EDFDD E8D36C21 3F31BD5C
712E6C5C23D3BDFAE8310DDD3FD6DF21
A0C563696FB884E44840BFBE E1D32F0A
CD4DC0137EB3BA1993B939FF2BD3BCF7
BDE3BA7DF36DF4D4DC561216F1666568
BD6D1268F356657DDC66BAD4F1E3F416
AC394C731F8DE8C76711B210253DDB33
E26DBB7D40D22134E3B7FDA26B9B077C
983CEAFF09B5FD1811A9543A7F14C510
98B5541009A9C5FF1114EA187F3CFD3A
AB05B572C8EB2B92EC04E2FD7D21EC34
41D7C6537D669140DD2F179D02ACC51B
830EB4EDFF338109C115F05E7791A6AF
8333F0AFFF15A6EDC191B409770E815E
1741A11891C991688C36386F23AD82AA
BB36C7EB88334D49A4E7112E74F182C4
EA05C6E9C4C3E33B4994823192A1131C
EAC3821CC49413E949A1C63B9205E331
3AD77BB40D7A3660A89ECAF32466EF97""".splitlines()
def verify():
    t=trace()
    assert len(t)==len(EXPECTED)==40
    for (r,op,s),ex in zip(t,EXPECTED):
        assert s.hex()==bytes.fromhex(ex).hex(),(r,op,s.hex(),ex)
    assert len(set(SBOX))==256 and mul(2,0x80)==0x1b
    assert [len(expand(bytes(n))) for n in (16,24,32)]==[11,13,15]
    p=bytes.fromhex("00112233445566778899aabbccddeeff")
    for n,expected in [(16,"69c4e0d86a7b0430d8cdb78070b4c55a"),(24,"dda97ca4864cdfe06eaf70a0ec0d7191"),(32,"8ea2b7ca516745bfeafc49904b496089")]:
        assert trace(p,bytes(range(n)))[-1][-1].hex()==expected
        assert decrypt(bytes.fromhex(expected),bytes(range(n)))==p
    assert decrypt(t[-1][-1],K)==P
    return len(t)
if __name__=="__main__":print("NIST intermediate states:",verify(),"PASS")
