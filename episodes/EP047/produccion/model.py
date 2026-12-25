"""Verificación de punto Q y amplificadores MOSFET de banda media."""
import numpy as np
if __name__=="__main__":
    k=.008;VG=1.2;Vt=.7;RD=5000.;VDD=10.
    ov=VG-Vt;ID=.5*k*ov**2;VDS=VDD-ID*RD;gm=k*ov
    assert np.allclose([ID,VDS,gm],[.001,5.,.004]) and VDS>=ov>0
    for RL in np.geomspace(100,1e6,31):
        rd_eq=1/(1/RD+1/RL)
        cs=np.linalg.solve([[1/RD+1/RL]],[-gm])[0]
        cg=np.linalg.solve([[1/RD+1/RL]],[gm])[0]
        RS=1000;rs_eq=1/(1/RS+1/RL)
        cd=np.linalg.solve([[1/rs_eq+gm]],[gm])[0]
        assert np.allclose([cs,cg,cd],[-gm*rd_eq,gm*rd_eq,gm*rs_eq/(1+gm*rs_eq)])
        rd=50e3;mu=gm*rd;Rth=rd/(1+mu);Vth=mu/(1+mu)
        assert np.isclose(cd:=Vth*rs_eq/(Rth+rs_eq),gm/(gm+1/rd+1/rs_eq))
    print("PASS 31 cargas × 3 topologías más Thévenin; Q, gm")
