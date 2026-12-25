"""Verificación de equivalencia de formas normalizadas y físicas idealizadas."""
import numpy as np
from scipy import signal
from model import H, f0, pb, pa, bp, br
checks=0
for fc in (50,200,3000,10000):
 wc=2*np.pi*fc
 s=1j*2*np.pi*np.geomspace(fc/100,fc*100,200)
 sn=s/wc
 for a,b in [(np.sqrt(2),1),(2.1853,5.5339),(.1964,1.2009)]:
  # PB: elegir C2 con discriminante positivo y calcular R1/R2.
  c1=10e-9;c2=1.2*4*b*c1/a**2
  disc=(a*c2)**2-4*b*c1*c2
  r1,r2=[(a*c2+sign*np.sqrt(disc))/(2*wc*c1*c2) for sign in (1,-1)]
  np.testing.assert_allclose(1/(1+(r1+r2)*c1*s+r1*r2*c1*c2*s*s),1/(1+a*sn+b*sn*sn),rtol=1e-11,atol=1e-12)
  assert r1>0 and r2>0;checks+=len(s)
  # PA: C igual a C1, cálculo de R1/R2 de la referencia.
  c=c1;r1=2/(wc*a*c);r2=a/(2*wc*b*c)
  np.testing.assert_allclose(r1*r2*c*c*s*s/(1+2*c*r2*s+r1*r2*c*c*s*s), sn*sn/(sn*sn+a*sn+b),rtol=1e-11,atol=1e-12)
  checks+=len(s)
for fc,high,actual in [(50,False,pb),(200,True,pa)]:
 b,a=signal.butter(2,2*np.pi*fc,btype='highpass' if high else 'lowpass',analog=True)
 np.testing.assert_allclose(actual,signal.freqs(b,a,2*np.pi*f0)[1],atol=1e-12)
 checks+=len(f0)
np.testing.assert_allclose(bp,H(50,True)*H(200)); np.testing.assert_allclose(br,H(50)+H(200,True))
print(f'{checks} comparaciones normalizadas/físicas y SciPy; PASS')
