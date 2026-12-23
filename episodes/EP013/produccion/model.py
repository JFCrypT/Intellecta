"""Datos reproducibles de ejemplo, no prueba de la hipótesis de Riemann."""
import math, json
from pathlib import Path
import numpy as np
import mpmath as mp
from scipy.special import expi
from functools import lru_cache

def sieve(n):
    a=np.ones(n+1,dtype=bool);a[:2]=False
    for k in range(2,math.isqrt(n)+1):
        if a[k]: a[k*k::k]=False
    return a
PRIMES=sieve(10000)
COUNT=np.cumsum(PRIMES)
def prime_count(x):return COUNT[np.asarray(x,dtype=int)]
def li(x):return expi(np.log(x))
@lru_cache(None)
def zeros():
    with mp.workdps(45):
        return tuple(mp.zetazero(k) for k in range(1,4))
@lru_cache(None)
def zeta_line():
    with mp.workdps(25):
        ts=np.linspace(1,30,241)
        # Incluye exactamente las ordinadas de los ceros calculados.
        ts=np.sort(np.r_[ts,[float(z.imag) for z in zeros()]])
        vals=np.array([float(abs(mp.zeta(mp.mpc(.5,str(t))))) for t in ts])
    return ts,vals
def audit():
    def trial(n):return n>=2 and all(n%k for k in range(2,math.isqrt(n)+1))
    assert all(PRIMES[n]==trial(n) for n in range(len(PRIMES)))
    assert [int(COUNT[n]) for n in (10,100,1000,10000)]==[4,25,168,1229]
    with mp.workdps(45):
        z=zeros(); residual=[float(abs(mp.zeta(v))) for v in z]
        assert all(v.real==mp.mpf('.5') for v in z) and max(residual)<1e-40
        assert max(abs(mp.zeta(-2*k)) for k in range(1,4))==0
        assert abs(mp.zeta(2)-mp.pi**2/6)<mp.mpf('1e-40')
        assert all(abs(mp.zeta(v.conjugate()))<mp.mpf('1e-40') for v in z)
        # Independently bracket zeros using Hardy Z, not ζ computed only at returned roots.
        for v in z:
            a=mp.siegelz(v.imag-mp.mpf('.00001'));b=mp.siegelz(v.imag+mp.mpf('.00001'))
            assert a*b<0
    xs=np.arange(2,1001)
    assert abs(li(1000)-float(mp.li(1000)))<1e-10
    t,y=zeta_line();assert np.isfinite(y).all()
    evidence={"primes_checked":len(PRIMES),"pi_values":{str(n):int(COUNT[n]) for n in (10,100,1000,10000)},
              "zeros":[str(v.imag) for v in z],"max_abs_zeta_residual":max(residual),"hardy_sign_brackets":3,
              "li_1000":float(li(1000)),"zeta_line_samples":len(t),"scope":"muestras numéricas ilustrativas; no demostración general ni certificación de todos los ceros"}
    return evidence
if __name__=='__main__':
    e=audit(); print(json.dumps(e,ensure_ascii=False,indent=2))
