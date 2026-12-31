import numpy as np,json,pathlib
O=pathlib.Path(__file__).resolve().parent;L1,L2=.20,.15
def T(t,L):
 c,s=np.cos(t),np.sin(t);return np.array([[c,-s,L*c],[s,c,L*s],[0,0,1.]])
def fk(q):return (T(q[0],L1)@T(q[1],L2))[:2,2]
def ik(p,sgn):
 x,y=p;c=(x*x+y*y-L1*L1-L2*L2)/(2*L1*L2)
 if abs(c)>1+1e-12:raise ValueError('fuera del alcance')
 q2=sgn*np.arccos(np.clip(c,-1,1));q1=np.arctan2(y,x)-np.arctan2(L2*np.sin(q2),L1+L2*np.cos(q2));return np.array([q1,q2])
rng=np.random.default_rng(20270101);mx=0
for q in rng.uniform(-np.pi,np.pi,(2000,2)):
 p=fk(q);assert abs(L1-L2)-1e-12<=np.linalg.norm(p)<=L1+L2+1e-12
 for s in (-1,1):mx=max(mx,np.linalg.norm(fk(ik(p,s))-p))
P=np.array([.20,.15]);plus,minus=ik(P,1),ik(P,-1);assert np.allclose(np.rad2deg(plus),[0,90]) and np.allclose(np.rad2deg(minus),[73.73979529168804,-90]) and mx<1e-12
for r in (.05,.35):
 p=np.array([r,0]);a,b=ik(p,1),ik(p,-1);assert np.allclose(fk(a),p) and np.allclose(fk(b),p) and np.allclose(np.exp(1j*a),np.exp(1j*b),atol=1e-7)
for p in ((.04,0),(.36,0)):
 try:ik(p,1);raise AssertionError("unreachable accepted")
 except ValueError:pass
q={'status':'PASS','sources':['Kevin M. Lynch and Frank C. Park, Modern Robotics: Mechanics, Planning, and Control, Cambridge 2017, cap.6','https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/'],'scope':'2R plano ideal, q2 relativa, giro libre, sin obstáculos ni límites articulares','reach_radius_m':[.05,.35],'example_P_m':P.tolist(),'qplus_deg':np.rad2deg(plus).tolist(),'qminus_deg':np.rad2deg(minus).tolist(),'comparisons':4000,'max_fk_ik_error_m':float(mx),'boundary_branches_mod_2pi':'PASS','unreachable':'PASS'}
(O/'QA_TEORICA_FINAL.json').write_text(json.dumps(q,indent=2,ensure_ascii=False));print(q)
