"""Symbolically verify the complete temporal derivative and numerically check J(q)qdot."""
from pathlib import Path
import json
import numpy as np
import sympy as s
P=Path(__file__).resolve().parent.parent
t=s.symbols('t',real=True); a=s.Function('q1')(t); b=s.Function('q2')(t); l1,l2=s.symbols('L1 L2',positive=True)
q=s.Matrix([a,b]); p=s.Matrix([l1*s.cos(a)+l2*s.cos(a+b),l1*s.sin(a)+l2*s.sin(a+b)])
J=s.Matrix([[-l1*s.sin(a)-l2*s.sin(a+b),-l2*s.sin(a+b)],[l1*s.cos(a)+l2*s.cos(a+b),l2*s.cos(a+b)]])
assert (p.diff(t)-J*q.diff(t)).applyfunc(s.trigsimp)==s.zeros(2,1)
assert s.trigsimp(J.det()-l1*l2*s.sin(b))==0
r=np.random.default_rng(20270101);err=[]
for _ in range(4000):
    q0=r.uniform(-np.pi,np.pi,2);v=r.uniform(-2,2,2);h=1e-6
    def f(q):return np.array([.2*np.cos(q[0])+.15*np.cos(sum(q)),.2*np.sin(q[0])+.15*np.sin(sum(q))])
    a,b=q0
    jm=np.array([[-.2*np.sin(a)-.15*np.sin(a+b),-.15*np.sin(a+b)],[.2*np.cos(a)+.15*np.cos(a+b),.15*np.cos(a+b)]])
    err.append(np.max(np.abs((f(q0+h*v)-f(q0-h*v))/(2*h)-jm@v)))
assert max(err)<1e-8
x=json.loads((P/'QA_TEORIA_V4.json').read_text());x.update(version='v5',symbolic_chain_rule='PASS exact',symbolic_det='PASS exact',temporal_derivative_tests=4000,temporal_max_abs_error_m_s=max(err),new_source='https://modernrobotics.northwestern.edu/nu-gm-book-resource/velocity-kinematics-and-statics/',bibliography='Lynch & Park, Modern Robotics, Cambridge University Press (2017), ch. 5 sec. 5.1; planar 2R differential kinematics')
(P/'QA_TEORIA_V5.json').write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n');print('symbolic PASS',max(err))
