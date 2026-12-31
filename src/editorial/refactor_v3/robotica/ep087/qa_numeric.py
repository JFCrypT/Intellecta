import numpy as np, json
from jacobiano import *
rng=np.random.default_rng(87)
qset=rng.uniform(-np.pi,np.pi,(2000,2))
def fd(q,h=1e-6):
    return np.column_stack([(fk(q+h*np.eye(2)[i])-fk(q-h*np.eye(2)[i]))/(2*h) for i in range(2)])
jerr=max(float(np.max(np.abs(J(q)-fd(q)))) for q in qset)
derr=max(float(abs(np.linalg.det(J(q))-L1*L2*np.sin(q[1]))) for q in qset)
assert jerr<2e-9 and derr<1e-15
for a in np.linspace(-np.pi,np.pi,21):
    for b in (0,np.pi,-np.pi,2*np.pi):
        j=J((a,b));assert np.linalg.matrix_rank(j,tol=1e-10)==1
        radial=np.array([np.cos(a),np.sin(a)])
        assert np.allclose(radial@j,0,atol=1e-14)
for q in qset:
    assert np.linalg.matrix_rank(J(q))==2
for q in [(0,0),(0,np.pi/2),(0,np.pi),(.18,.75),(.18,1.35)]:
    v=J(q)@qd; vn=(fk(np.asarray(q)+1e-6*qd)-fk(np.asarray(q)-1e-6*qd))/(2e-6)
    assert np.allclose(v,vn,atol=1e-9)
assert np.allclose(J((0,np.pi/2))@qd,[-.045,.020])
assert np.allclose(J((0,0))@qd,[0,.065])
assert np.allclose(J((0,np.pi))@qd,[0,-.025])
path=np.linspace(A,B,100)
reached=np.array([fk(ik(p)) for p in path]); err=np.linalg.norm(reached-path,axis=1)
# Velocity ellipse comes from a linear image of the unit circle.
angles=np.linspace(0,2*np.pi,81)
U=np.vstack([np.cos(angles),np.sin(angles)])
for q in [(0,np.pi/2),(0,0),(0,np.pi),(.18,.75)]:
    V=J(q)@U
    if q[1] in (0,np.pi): assert np.max(np.abs(V[0]))<1e-14
pathdense=np.linspace(A,B,1001); qdense=np.array([ik(p) for p in pathdense])
det=np.array([np.linalg.det(J(q)) for q in qdense])
assert err.max()<1e-7 and np.min(qdense[:,1])>0 and np.max(qdense[:,1])<np.pi and det.min()>0
r=np.linalg.norm(pathdense,axis=1);assert r.min()>.05 and r.max()<.35
result=dict(status="PASS",seed=87,jacobian_cases=len(qset),max_jacobian_abs_error_m_per_rad=jerr,max_det_abs_error=derr,singular_cases=84,example_v_m_per_s=(J((0,np.pi/2))@qd).tolist(),extended_v_m_per_s=(J((0,0))@qd).tolist(),folded_v_m_per_s=(J((0,np.pi))@qd).tolist(),path_original_n=100,path_max_error_m=float(err.max()),dense_n=1001,path_det_min=float(det.min()),path_radius_range_m=[float(r.min()),float(r.max())],path_joint2_range_deg=np.rad2deg([qdense[:,1].min(),qdense[:,1].max()]).tolist(),assumptions="Ideal planar 2R with rotary joints, no particular joint stops, no dynamics or physical controller. q1 absolute q2 relative; angles degrees on screen, rad/s for rates. White vectors are hypothetical instantaneous velocities at each pose; tracker is an illustrative configuration sweep, not the time integration of these velocities.",references=["https://modernrobotics.northwestern.edu/nu-gm-book-resource/velocity-kinematics-and-statics/","https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-3-singularities/","https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-4-manipulability/","https://modernrobotics.northwestern.edu/nu-gm-book-resource/2-5-task-space-and-workspace/"])
with open('QA_NUMERIC.json','w') as f:json.dump(result,f,indent=2)
print(json.dumps(result,indent=2))
