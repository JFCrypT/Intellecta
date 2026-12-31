"""Independent numeric checks of proposal."""
from math import sin,cos,isclose,radians
from pathlib import Path
import json
c=299792.458
dmin,dmax=54.6e6,400.2e6
mins=[d/c/60 for d in (dmin,dmax)]
assert 3.0<mins[0]<3.1 and 22.2<mins[1]<22.4
t=18*60
assert [t/60,2*t/60,3*t/60]==[18,36,54]
bdp=1_000_000*2*t
assert bdp==2_160_000_000 and bdp/8/1e6==270
def p(a):return (1.75*cos(a),1.75*sin(a)*cos(radians(50)),1.75*sin(a)*sin(radians(50)))
a,b=p(1.6),p(.23)
assert all(abs(x-y)>.1 for x,y in zip(a,b))
assert all(isclose(sum(x*x for x in v),1.75**2) for v in (a,b))
qa=dict(status='PASS theory and independent numerical checks; preliminary only',distance_minutes=mins,one_way_min=18,RTT_min=36,final_ACK_arrival_min=54,bdp_bits=bdp,bdp_decimal_MB=270,orbit_coordinates=[a,b],checks=['NASA distance/light-time bounds','TCP ideal handshake times','BDP and decimal units','inclined circular 3D orbit radius and variation in X,Y,Z'],sources=['https://science.nasa.gov/mars/mars-relay-network/','https://www.nasa.gov/solar-system/whats-mars-solar-conjunction-and-why-does-it-matter/','https://www.rfc-editor.org/rfc/rfc9293.html','https://www.rfc-editor.org/rfc/rfc2488.html','https://www.rfc-editor.org/rfc/rfc6298.html','https://www.rfc-editor.org/rfc/rfc9171.html','https://www.rfc-editor.org/rfc/rfc9174.html','https://www.nasa.gov/communicating-with-missions/delay-disruption-tolerant-networking/'])
Path('QA_TEORICA.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2))
print(qa)
