import numpy as np,json,pathlib
O=pathlib.Path(__file__).resolve().parent;L1,L2=.20,.15
def T(t,L):
 c,s=np.cos(t),np.sin(t);return np.array([[c,-s,L*c],[s,c,L*s],[0,0,1.]])
def fk(q):return (T(q[0],L1)@T(q[1],L2))[:2,2]
def J(q):
 a,b=q;return np.array([[-L1*np.sin(a)-L2*np.sin(a+b),-L2*np.sin(a+b)],[L1*np.cos(a)+L2*np.cos(a+b),L2*np.cos(a+b)]])
def ik(p):
 x,y=p;c=(x*x+y*y-L1*L1-L2*L2)/(2*L1*L2);b=np.arccos(np.clip(c,-1,1));a=np.arctan2(y,x)-np.arctan2(L2*np.sin(b),L1+L2*np.cos(b));return np.array([a,b])
rng=np.random.default_rng(20270101);mx=0;md=0
for q in rng.uniform(-np.pi,np.pi,(2000,2)):
 h=1e-6;num=np.column_stack([(fk(q+h*np.eye(2)[i])-fk(q-h*np.eye(2)[i]))/(2*h) for i in range(2)])
 mx=max(mx,np.max(abs(num-J(q))));md=max(md,abs(np.linalg.det(J(q))-L1*L2*np.sin(q[1])))
assert mx<1e-8 and md<1e-12
v=J([0,np.pi/2])@np.array([.1,.2]);assert np.allclose(v,[-.045,.020])
assert all(np.linalg.matrix_rank(J([0,q]),tol=1e-12)==1 for q in (0,np.pi))
A=np.array([.16,.10]);B=np.array([.22,.08]);pts=np.linspace(A,B,100);err=max(np.linalg.norm(fk(ik(p))-p) for p in pts);mindet=min(abs(np.linalg.det(J(ik(p)))) for p in pts);assert err<1e-7 and mindet>0
q={'status':'PASS','sources':['Kevin M. Lynch and Frank C. Park, Modern Robotics: Mechanics, Planning, and Control, Cambridge 2017, cap.5','https://modernrobotics.northwestern.edu/nu-gm-book-resource/velocity-kinematics-and-statics/','https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-3-singularities/','https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-4-manipulability/'],'model':'brazo 2R ideal plano, q2 relativo, no dinámica ni precisión física; elipse imagen por J de círculo unidad articular','finite_difference_2000_samples_max_error':float(mx),'det_2000_samples_max_error':float(md),'v_example_m_s':v.tolist(),'rank_singular':1,'trajectory_100_points_geometric_error_m':float(err),'min_abs_detJ_m2':float(mindet)}
(O/'QA_TEORICA_FINAL.json').write_text(json.dumps(q,indent=2,ensure_ascii=False));print(q)
