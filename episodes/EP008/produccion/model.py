"""Finite-field toy Diffie–Hellman, never production parameters."""
P,G,A_PRIV,B_PRIV=23,5,6,15
A=pow(G,A_PRIV,P)
B=pow(G,B_PRIV,P)
ZA=pow(B,A_PRIV,P)
ZB=pow(A,B_PRIV,P)
def powers(g,e,p):
    v=1
    for _ in range(e):
        v=v*g%p
        yield v
def verify():
    assert (A,B,ZA,ZB)==(8,19,2,2)
    assert 5**6==15625 and divmod(15625,23)==(679,8)
    assert len(set(powers(G,22,P)))==22
    n=0
    for a in range(1,P-1):
        for b in range(1,P-1):
            x,y=pow(G,a,P),pow(G,b,P)
            assert pow(y,a,P)==pow(x,b,P)==pow(G,a*b,P)
            n+=1
    assert list(powers(G,A_PRIV,P))==[5,2,10,4,20,8]
    return n
if __name__=='__main__': print(f'{verify()} pares; ejemplo A={A}, B={B}, Z={ZA} PASS')
