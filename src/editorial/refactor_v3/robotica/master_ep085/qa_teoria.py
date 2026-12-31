import numpy as np,json,pathlib
O=pathlib.Path(__file__).resolve().parent; L1,L2=.20,.15
def fk(q):
 a,b=q;return np.array([L1*np.cos(a)+L2*np.cos(a+b),L1*np.sin(a)+L2*np.sin(a+b)])
def h(q):
 a,b=q
 def T(t,L):
  c,s=np.cos(t),np.sin(t);return np.array([[c,-s,L*c],[s,c,L*s],[0,0,1.]])
 return (T(a,L1)@T(b,L2))[:2,2]
r=np.random.default_rng(20270101);err=max(np.linalg.norm(fk(q)-h(q)) for q in r.uniform(-np.pi,np.pi,(2000,2)));assert err<1e-14
p=fk([0,np.pi/2]);assert np.allclose(p,[.20,.15])
q={'status':'PASS','theory':'2R plano, ideal, q2 relativa a primer eslabón, orientación absoluta q1+q2; x=L1cos(q1)+L2cos(q1+q2); y=L1sin(q1)+L2sin(q1+q2); q rad; longitudes m','sources':['Kevin M. Lynch & Frank C. Park, Modern Robotics: Mechanics, Planning, and Control, Cambridge University Press 2017, cap. 3 y 5','https://modernrobotics.northwestern.edu/nu-gm-book-resource/velocity-kinematics-and-statics/'],'example_m':p.tolist(),'numeric_comparisons':2000,'max_error':err,'limitations':'modelo geométrico, sin fuerzas, dinámica, precisión física o seguimiento real'}
(O/'QA_TEORICA_FINAL.json').write_text(json.dumps(q,ensure_ascii=False,indent=2));print(q)
