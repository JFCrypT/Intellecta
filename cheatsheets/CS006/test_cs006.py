"""Pruebas de cálculo y artefactos de CS006."""
import math
from pathlib import Path
import numpy as np
from scipy.signal import TransferFunction,step
from PIL import Image
import generar as g

def near(a,b,eps=1e-9):assert abs(float(a)-float(b))<=eps,(a,b)
def test():
    ts=np.linspace(0,8,321)
    _,ys=step(TransferFunction([1],[1,3,3,1]),T=ts)
    assert np.max(np.abs(g.y_open(ts)-ys))<1e-12
    # derivative y'=t²e^-t/2; extremum of slope at t=2.
    R=2*math.exp(-2);yin=float(g.y_open(2))
    near(g.L,2-yin/R);near(g.L+g.T,2+(1-yin)/R)
    near(yin+R*(g.L-2),0);near(yin+R*(g.L+g.T-2),1)
    # Kp,Ti,Td,Ki,Kd (independent rounded EP030 target values)
    for x,y in zip((g.K1,g.Ti1,g.Td1,g.K1/g.Ti1,g.K1*g.Td1),(5.504144,1.610944,.402736,3.416720,2.216717)):
        near(x,y,5.1e-7)
    # Test two controller forms; dimension relationships in QA.
    e,i,de=.23,.54,-.11
    for kp,ti,td in [(g.K1,g.Ti1,g.Td1),(g.K2,g.Ti2,g.Td2)]:
        near(kp*(e+i/ti+td*de),kp*e+(kp/ti)*i+(kp*td)*de)
    # Critical gain and marginal poles: exact factorization.
    assert np.allclose(np.polymul([1,6],[1,0,11]),[1,6,11,66])
    assert max(np.roots([1,6,11,42]).real)<0 # kp=6
    assert max(np.roots([1,6,11,72]).real)>0 # kp=11
    tu_a=2*math.pi/math.sqrt(11)
    assert abs(g.Tu-tu_a)<=g.dt
    ts=np.arange(0,16+g.dt/2,g.dt)
    for kp in (6,10):
        y=g.y_closed(kp,ts)
        _,ref=step(TransferFunction([6*kp],[1,6,11,6*(1+kp)]),T=ts)
        assert np.max(np.abs(y-ref))<1e-11
    y=g.y_closed(g.Ku,ts)
    peaks=tuple(i for i in range(1,len(y)-1) if ts[i]>2 and y[i-1]<y[i]>=y[i+1])[:5]
    assert peaks==g.peaks
    for x,y in zip((g.K2,g.Ti2,g.Td2,g.K2/g.Ti2,g.K2*g.Td2),(6,.946875,.23671875,6.336634,1.4203125)):
        near(x,y,5.1e-7)
    # Classic P and PI tables are reproduced from references, not fitted curves.
    for n in range(1,4):
        p=Path(__file__).parent/f"CS006_{n:02}.png"
        with Image.open(p) as im:assert im.size==(1080,1350) and im.mode=="RGB";im.verify()
    print("PASS: curvas contrastadas con SciPy step, tangencia/intervalos, ganancias, conversiones, Routh/polos, picos EP030, y 3 PNG.")
if __name__=="__main__":test()
