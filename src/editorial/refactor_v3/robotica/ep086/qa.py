import numpy as np,json,math
from ep086 import ik,fk,L1,L2,P
rng=np.random.default_rng(8600)
def transform(theta,l):
    c,s=np.cos(theta),np.sin(theta)
    return np.array([[c,-s,l*c],[s,c,l*s],[0,0,1]])
def independent(q):
    return (transform(q[0],L1)@transform(q[1],L2))[:2,2]
err=0.; checks=0
for radius,theta in zip(rng.uniform(.050001,.349999,2000),rng.uniform(-np.pi,np.pi,2000)):
    point=radius*np.array([np.cos(theta),np.sin(theta)])
    for sign in [1,-1]:
        q=ik(point,sign);assert np.sign(q[1])==sign
        err=max(err,np.linalg.norm(independent(q)-point),np.linalg.norm(fk(q)-point)); checks+=1
for radius in [.05,.35]:
    for theta in np.linspace(-np.pi,np.pi,25):
        point=radius*np.array([np.cos(theta),np.sin(theta)])
        q1,q2=ik(point,1),ik(point,-1)
        assert np.linalg.norm(independent(q1)-point)<1e-8
        assert np.linalg.norm(independent(q2)-point)<1e-8
        assert abs(np.sin(q1[1]))<1e-7
for radius in [.035,.049,.351,.39]:
    for sign in [1,-1]:
        try: ik([radius,0],sign)
        except ValueError: pass
        else: raise AssertionError("unreachable accepted")
for sign in [0,2]:
    try: ik(P,sign)
    except ValueError: pass
    else: raise AssertionError("invalid sign accepted")
assert err<1e-12
res={ "tests_random_targets":2000,"random_branch_tests":checks,"max_endpoint_error_m":err,"boundary_checks":100,"unreachable_rejections":8,"invalid_sign_rejections":2,"target":P.tolist(),"q_plus_deg":np.degrees(ik(P,1)).tolist(),"q_minus_deg":np.degrees(ik(P,-1)).tolist(),"fk_plus":fk(ik(P,1)).tolist(),"fk_minus":fk(ik(P,-1)).tolist(),"radius_min_m":abs(L1-L2),"radius_max_m":L1+L2,"sources":["Kevin M. Lynch and Frank C. Park, Modern Robotics: Mechanics, Planning, and Control, Cambridge University Press, 2017, Chapter 6. https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/","Original approved EP086 six review frames and source ../source/robotica.py"],"status":"PASS"}
open("qa_numeric.json","w").write(json.dumps(res,indent=2))
print(json.dumps(res,indent=2))
