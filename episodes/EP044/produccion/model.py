"""Verificación numérica de puntos Q, modelos y configuraciones."""
import numpy as np
if __name__=="__main__":
    Vcc=10.;Vbe=.7;RB=930e3;RC=5e3;beta=100;VT=.026
    Ib=(Vcc-Vbe)/RB; Ic=beta*Ib; Ie=Ic+Ib; Vce=Vcc-Ic*RC
    gm=Ic/VT; rpi=beta/gm; re=VT/Ie
    assert np.allclose([Ib,Ic,Vce,rpi,re],[1e-5,.001,5.,2600.,26/1.01])
    assert np.isclose(rpi,(beta+1)*re)
    # KCL independiente para cada configuración con entrada unitaria,
    # cargas diversas y fuente ideal, Early omitido.
    for RL in np.geomspace(100,1e6,31):
        rp=1/(1/RC+1/RL)
        ce=np.linalg.solve([[1/RC+1/RL]],[-gm])[0]
        cb=np.linalg.solve([[1/RC+1/RL]],[gm])[0]
        RE=1000.; rpE=1/(1/RE+1/RL)
        cc=np.linalg.solve([[1/rpE+1/rpi+gm]],[1/rpi+gm])[0]
        assert np.allclose([ce,cb,cc],[-gm*rp,gm*rp,rpE/(rpE+re)])
        assert np.isclose((1/rpi+gm)*(-1),-1/re)
    print("PASS 31 cargas × 3 topologías; Q, gm, rπ y re")
