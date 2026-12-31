from fractions import Fraction
import numpy as np,json
c=299792.458
minutes=[d/c/60 for d in [54.6e6,400.2e6]]
assert round(minutes[0])==3 and round(minutes[1],1)==22.2 # NASA 22.4 published approximate; precise 400.2M/c ≈22.25.
# Source pair differs slightly from exact calculation; display NASA approximation and distinguish exact derived value.
trip=18*60;rtt=2*trip;ack=3*trip;assert (trip,rtt,ack)==(1080,2160,3240)
bdp=1_000_000*rtt;assert bdp==2160000000 and bdp/8==270000000
R=1.15;ro=2.05;i=np.pi/4;center=np.array([1.0,0.,0.]);earth=np.array([-3.3,0.,0.]);rover=center+np.array([R,0,0])
def orbit(t):return center+ro*np.array([np.cos(t),np.sin(t)*np.cos(i),np.sin(t)*np.sin(i)])
def min_seg(a,b):
 v=b-a;t=np.clip(np.dot(center-a,v)/np.dot(v,v),0,1);return np.linalg.norm(a+t*v-center)
start,end=orbit(0),orbit(np.pi);series=np.array([orbit(t)for t in np.linspace(0,np.pi,401)])
assert np.allclose(np.linalg.norm(series-center,axis=1),ro)
assert np.ptp(series[:,2])>1.4
assert min_seg(start,earth)<R and min_seg(end,earth)>R
assert np.dot(start-rover,rover-center)>0
json.dump(dict(source_reported_min=[3,22.4],exact_from_reported_distance_min=minutes,distances_km=[54.6e6,400.2e6],c_km_s=c,round_trip_s=rtt,handshake_seconds=[trip,rtt,ack],bdp_bits=bdp,bdp_bytes=bdp//8,mb_decimal=bdp/8e6,dtN_geometry=dict(radius=R,orbit_radius=ro,inclination_deg=45,xyz_span=np.ptp(series,axis=0).tolist(),initial_earth_path_minradius=min_seg(start,earth),final_earth_path_minradius=min_seg(end,earth)),status='PASS'),open('qa_es001.json','w'),indent=2)
