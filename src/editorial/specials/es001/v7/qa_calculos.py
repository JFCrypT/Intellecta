from decimal import Decimal
from fractions import Fraction
import numpy as np,json
c=Decimal("299792.458");d=[Decimal("54600000"),Decimal("400200000")];minutos=[float(x/c/60)for x in d]
t=18*60;rtt=t*2;ack=t*3;dist=c*t
assert d[0]<dist<d[1];assert [t,rtt,ack]==[1080,2160,3240]
bits=1_000_000*rtt;assert bits/8==270_000_000==27*10_000_000
# Tasa comparativa: todos los paquetes cruzan el mismo espacio con igual tiempo,
# la tasa solo modifica separación de instantes de salida.
departures_low=np.arange(4)*.34;departures_high=np.arange(10)*.135
arrivals_low=departures_low+1;arrivals_high=departures_high+1
assert arrivals_low[0]==arrivals_high[0]==1
assert departures_high[1]<departures_low[1]
# Geometría del relay, exactamente igual a la escena:
ctr=np.array([.70,0.,0.]);ter=np.array([-3.45,0.,0.]);R=1.45;rr=2.32;i=np.pi/4
orbit=lambda t:ctr+rr*np.array([np.cos(t),np.sin(t)*np.cos(i),np.sin(t)*np.sin(i)])
def minseg(a,b,center):
    v=b-a;u=np.clip(np.dot(center-a,v)/np.dot(v,v),0,1);return float(np.linalg.norm(a+u*v-center))
vals=np.stack([orbit(x)for x in np.linspace(0,np.pi,401)])
assert np.allclose(np.linalg.norm(vals-ctr,axis=1),rr)
a0=minseg(orbit(0),ter,ctr);a1=minseg(orbit(np.pi),ter,ctr)
assert a0<R<a1 and np.ptp(vals[:,2])>1.6
rv=ctr+np.array([R+.13,0,0]);assert np.dot(orbit(0)-rv,rv-ctr)>0
# Segmento durante conjunción: pasa corona esquemática sin intersectar fotosfera.
sunR=1.17
sunA=np.array([-3.2,1.49,.0])+np.array([.48,0,0]);sunB=np.array([3.2,1.49,.12])-np.array([.41,0,0])
solar=minseg(sunA,sunB,np.zeros(3));assert sunR<solar<2.1
out={'status':'PASS','c_km_s':str(c),'distances_km':[str(x)for x in d],'minutes_exact_from_rounded_NASA_distances':minutos,'NASA_light_time_min_approx':[3,22.4],'example_distance_km':str(dist),'handshake_s':[t,rtt,ack],'bottleneck_bits_per_s':1_000_000,'bdp_bits':bits,'bdp_decimal_MB':bits/8/1e6,'visual_blocks':27,'arrival_first_both_normalized':1,'relative_emission_spacing':[.34,.135],'dtn':{'R':R,'r':rr,'inclination_deg':45,'xyz_span':np.ptp(vals,axis=0).tolist(),'initial_los_min_radius':a0,'final_los_min_radius':a1},'solar':{'sun_radius':sunR,'ray_min_radius':solar,'outer_corona_radius':2.1}}
json.dump(out,open('QA_calculos.json','w'),indent=2)
print(json.dumps(out,indent=2))
