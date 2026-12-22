"""EP030: dos ensayos clásicos de Ziegler–Nichols, ejemplos simulados independientes."""
from dataclasses import dataclass
from math import exp, pi, sqrt
import numpy as np

# Método 1. Planta normalizada estable G1(s) = 1/(s+1)^3.
K, PASO = 1., 1.
INFLEXION=2.
PENDIENTE=2*exp(-2)
def escalon(t):
    return 0. if t<0 else 1-exp(-t)*(1+t+t*t/2)
L=INFLEXION-escalon(INFLEXION)/PENDIENTE
T=1/PENDIENTE

# Método 2. Otra planta, G2(s) = 6/[(s+1)(s+2)(s+3)].
# Característica P: s³+6s²+11s+6(1+kp). Routh: 6*11=6*(1+Ku).
WU, KU = sqrt(11), 10.
TU=2*pi/WU
PU=TU  # notación alternativa de Ogata: P_cr
def ensayo_p(kp,t):
    """Respuesta exacta al escalón unitario del lazo P, no medición física."""
    if kp==0: return 0.
    den=[1,6,11,6*(1+kp)]
    poles=np.roots(den)
    res=[6*kp/(z*(3*z*z+12*z+11)) for z in poles]
    return float((kp/(1+kp)+sum(a*np.exp(z*t) for a,z in zip(res,poles))).real)

# Picos de la respuesta P al límite, después del transitorio.
# Período estimado a partir de muestras (paso de muestreo conocido).
DT=.005
def muestreo(kp,fin=16.):
    ts=np.arange(0,fin+DT/2,DT)
    poles=np.roots([1,6,11,6*(1+kp)])
    res=6*kp/(poles*(3*poles*poles+12*poles+11))
    y=kp/(1+kp)+np.sum(res[:,None]*np.exp(poles[:,None]*ts),axis=0).real
    return ts,y
TS,YS=muestreo(KU)
PICOS=tuple(i for i in range(1,len(YS)-1) if TS[i]>2 and YS[i-1]<YS[i]>=YS[i+1])[:5]
TU_MEDIDO=(PICOS[-1]-PICOS[0])*DT/(len(PICOS)-1)

@dataclass(frozen=True)
class Ajuste:
    kp: float
    ti: float
    td: float
    @property
    def ki(self): return self.kp/self.ti
    @property
    def kd(self): return self.kp*self.td

CURVA=Ajuste(1.2*T/L,2*L,L/2)
ULTIMA=Ajuste(.6*KU,TU_MEDIDO/2,TU_MEDIDO/8)
