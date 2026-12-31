"""Auditoría reproducible de fk real y del ejemplo NumPy mostrado."""
import ast,json,hashlib,math
from pathlib import Path
import numpy as np
p=Path(__file__).resolve().parent/"EP085_v3.py"
src=p.read_text(); t=ast.parse(src)
ns={"np":np,"L1":.20,"L2":.15}
fn=next(x for x in t.body if isinstance(x,ast.FunctionDef) and x.name=="fk")
exec(compile(ast.Module(body=[fn],type_ignores=[]),str(p),"exec"),ns)
fk=ns["fk"]
def H(a,L):
    c,s=math.cos(a),math.sin(a)
    return np.array([[c,-s,L*c],[s,c,L*s],[0.,0.,1.]])
rng=np.random.default_rng(85); errors=[]; lens=[]
for q1,q2 in rng.uniform(-2*np.pi,2*np.pi,(2000,2)):
    e,x=fk([q1,q2])
    t1=H(q1,.20);t2=H(q2,.15); x_ref=(t1@t2)[:2,2]
    errors.append(float(np.max(np.abs(x-x_ref))))
    lens.append(float(max(abs(np.linalg.norm(e)-.20),abs(np.linalg.norm(x-e)-.15))))
assert max(errors)<1e-12 and max(lens)<1e-12
assert np.allclose(fk(np.deg2rad([0,90]))[1],[.20,.15])
assert np.allclose(fk(np.deg2rad([30,90]))[1],[.20*math.cos(math.pi/6)+.15*math.cos(2*math.pi/3),.20*math.sin(math.pi/6)+.15*math.sin(2*math.pi/3)])
# Extract actual displayed Python list, execute unmodified and compare output.
from contextlib import redirect_stdout
from io import StringIO
code_assignment=next(n for n in ast.walk(t) if isinstance(n,ast.Assign) and any(isinstance(s,ast.Name) and s.id=="lines" for s in n.targets) and isinstance(n.value,ast.List) and len(n.value.elts)==9)
example="\n".join(ast.literal_eval(code_assignment.value))
out=StringIO()
with redirect_stdout(out): exec(example,{})
assert out.getvalue().strip()=="[0.2  0.15]"
# Actual animation configurations match bounds and hypotheses; independent test on interpolations.
segments=[((12,-22),(0,90)),((0,90),(30,90)),((30,90),(30,45)),((30,45),(0,90)),
          ((0,90),(40,60)),((40,60),(20,115)),((20,115),(50,20))]
radius=[]
for a,b in segments:
    for t0 in np.linspace(0,1,300):
        q=np.deg2rad(np.array(a)*(1-t0)+np.array(b)*t0)
        e,x=fk(q)
        radius.append(float(np.linalg.norm(x)))
        assert .05-1e-12<=np.linalg.norm(x)<=.35+1e-12
data={"status":"PASS","scope":"preliminar muda, modelo plano 2R ideal; no mide precisión mecánica ni dinámica","source_sha256":hashlib.sha256(p.read_bytes()).hexdigest(),
"bibliography":[{"title":"Lynch y Park, Modern Robotics, Cambridge UP, cap. 5, 2R example","url":"https://modernrobotics.northwestern.edu/nu-gm-book-resource/velocity-kinematics-and-statics/"},
{"title":"University of Illinois Urbana-Champaign, Robotic Systems, Kinematics, nR serial-link formulas","url":"https://motion.cs.illinois.edu/RoboticSystems/Kinematics.html"},
{"title":"UIUC ECE470 Introduction to robot dynamics, slides 6 onward: 2R geometry and orientation","url":"https://publish.illinois.edu/ece470-intro-robotics/files/2023/11/ECE470FA23RobotDynamics.pdf#page=6"}],
"checks":{"random_configurations":2000,"maximum_error_m_vs_homogeneous_transforms":max(errors),"maximum_link_length_error_m":max(lens),"trajectory_configurations":len(radius),"radial_range_m":[min(radius),max(radius)],"q0_90_m":fk(np.deg2rad([0,90]))[1].tolist(),"q30_90_m":fk(np.deg2rad([30,90]))[1].tolist(),"phi_q30_90_deg":120,"phi_q0_90_deg":90,"example_executed":example,"example_output":out.getvalue().strip()}}
(p.parent/"QA_EP085_teorica.json").write_text(json.dumps(data,indent=2,ensure_ascii=False))
print(json.dumps(data,indent=2,ensure_ascii=False))
