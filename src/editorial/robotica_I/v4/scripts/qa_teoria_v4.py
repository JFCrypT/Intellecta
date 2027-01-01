"""Numerical independent checks for ideal revolute planar arm 2R.
No claims about control, collision, torque, physical accuracy, or joint limits."""
from pathlib import Path
import json, numpy as np
P=Path(__file__).resolve().parent.parent
L1,L2=.20,.15
def fk(q):
 a,b=q
 return np.array([L1*np.cos(a)+L2*np.cos(a+b),L1*np.sin(a)+L2*np.sin(a+b)])
def fk_hom(q):
 def T(a,l):
  c,s=np.cos(a),np.sin(a)
  return np.array([[c,-s,l*c],[s,c,l*s],[0,0,1.]])
 return (T(q[0],L1)@T(q[1],L2))[:2,2]
def ik(p,sign=1):
 x,y=p;c=(x*x+y*y-L1*L1-L2*L2)/(2*L1*L2)
 if abs(c)>1+1e-12:raise ValueError('alcance')
 b=sign*np.arccos(np.clip(c,-1,1));a=np.arctan2(y,x)-np.arctan2(L2*np.sin(b),L1+L2*np.cos(b))
 return np.array([a,b])
def jac(q):
 a,b=q
 return np.array([[-L1*np.sin(a)-L2*np.sin(a+b),-L2*np.sin(a+b)],[L1*np.cos(a)+L2*np.cos(a+b),L2*np.cos(a+b)]])
rng=np.random.default_rng(20261231)
Q=rng.uniform(-np.pi,np.pi,(2000,2));fk_err=max(np.linalg.norm(fk(q)-fk_hom(q)) for q in Q)
ik_err=max(np.linalg.norm(fk(ik(fk(q),s))-fk(q)) for q in Q for s in [-1,1])
h=1e-6;eye=np.eye(2)
j_err=max(np.max(abs(jac(q)-np.column_stack([(fk(q+h*e)-fk(q-h*e))/(2*h) for e in eye]))) for q in Q)
det_err=max(abs(np.linalg.det(jac(q))-L1*L2*np.sin(q[1])) for q in Q)
p=np.array([.2,.15]);qa=ik(p,1);qb=ik(p,-1);v=jac(qa)@np.array([.1,.2])
traj=np.linspace([.16,.10],[.22,.08],100);R=np.array([fk(ik(x)) for x in traj]);traj_err=float(np.max(np.linalg.norm(R-traj,axis=1)))
assert fk_err<1e-15 and ik_err<1e-15 and j_err<1e-8 and det_err<1e-15
assert np.allclose(np.rad2deg(qa),[0,90]) and np.allclose(np.rad2deg(qb),[73.739795291688,-90])
assert np.allclose(v,[-.045,.020]) and traj_err<1e-15
assert np.linalg.matrix_rank(jac([0,0]))==1 and np.linalg.matrix_rank(jac([0,np.pi]))==1
for e in [1e-3,1e-4,1e-5,1e-6]:
 assert np.linalg.matrix_rank(jac([0,np.pi-e]))==2
for x in [.0,.049,.351,.40]:
 try: ik([x,0]);raise AssertionError(x)
 except ValueError: pass
for x in [.05,.35]:assert np.allclose(fk(ik([x,0])),[x,0])
res={'status':'PASS','model':'ideal revolute planar 2R; position and instantaneous kinematics only','L_m':[L1,L2],'independent_FK_homogeneous_tests':2000,'FK_max_error_m':fk_err,'IK_branch_comparisons':4000,'IK_max_error_m':ik_err,'Jacobian_finite_difference_tests':2000,'Jacobian_max_abs_error':j_err,'determinant_max_error':det_err,'singularity_rank_0_pi':1,'near_pi_rank':2,'reachable_radius_m':[.05,.35],'target_m':p.tolist(),'branches_deg':[np.rad2deg(qa).tolist(),np.rad2deg(qb).tolist()],'velocity_m_s':v.tolist(),'trajectory_samples':100,'trajectory_max_numerical_error_m':traj_err,'trajectory_min_radius_m':float(np.min(np.linalg.norm(traj,axis=1))),'trajectory_max_radius_m':float(np.max(np.linalg.norm(traj,axis=1))),'sources':['https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/','https://modernrobotics.northwestern.edu/nu-gm-book-resource/velocity-kinematics-and-statics/','https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-3-singularities/','https://www.ieee-ras.org/ras-university/?ras_page=docs%2Fchap1_basic_motion_ctrl%2Fkinematics.html'],'limitation':'numerical checks with double precision not physical experiments'}
(P/'QA_TEORIA_V4.json').write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n');print(json.dumps(res,indent=2))
