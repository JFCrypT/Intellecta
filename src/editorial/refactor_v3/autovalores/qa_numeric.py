"""Independent symbolic and numerical correctness audit, not derived from Manim code."""
import json, numpy as np, sympy as sp
from pathlib import Path
A=sp.Matrix([[3,1],[1,3]])
V1=sp.Matrix([1,1]);V2=sp.Matrix([-1,1]);W=sp.Matrix([1,0]);I=sp.eye(2)
P=sp.Matrix([[1,-1],[1,1]])/sp.sqrt(2)
D=sp.diag(4,2);M=sp.diag(-2,0);R=sp.Matrix([[0,-1],[1,0]]);J=sp.Matrix([[2,1],[0,2]])
QH=sp.Matrix([[0,1],[1,0]]);QP=sp.ones(2)
l,c,u,v,x,y,a,b,k=sp.symbols('lambda c u v x y a b k', real=True)
z=sp.Matrix([u,v]); xy=P*z
checks={}
def check(name,assertion):
 assert assertion,name
 checks[name]="PASS"
check("EP054 Av1=4v1",A*V1==4*V1)
check("EP054 Av2=2v2",A*V2==2*V2)
check("EP054 w maps to (3,1), not scalar multiple",A*W==sp.Matrix([3,1]) and sp.Matrix.hstack(W,A*W).det()==1)
check("EP054 arbitrary nonzero representative",A*(c*V1)==4*c*V1)
check("EP054 unit normalized representative", ((V1/sp.sqrt(2)).T*(V1/sp.sqrt(2)))[0]==1)
check("EP054 negative eigenvalue", M*W==-2*W)
check("EP054 zero eigenvalue",M*sp.Matrix([0,1])==sp.zeros(2,1))
check("EP054 rotation is orthogonal det+1",R.T*R==I and R.det()==1)
check("EP054 real vector orthogonal to rotation",sp.expand((sp.Matrix([x,y]).T*R*sp.Matrix([x,y]))[0])==0)
check("EP054 R characteristic",sp.factor((R-l*I).det())==l*l+1)
check("EP055 characteristic",(A-l*I).det().expand()==l*l-6*l+8)
check("EP055 roots and multiplicities",sp.factor((A-l*I).det())==(l-4)*(l-2))
check("EP055 nullspace λ4",(A-4*I).rank()==1 and (A-4*I)*V1==sp.zeros(2,1))
check("EP055 nullspace λ2",(A-2*I).rank()==1 and (A-2*I)*V2==sp.zeros(2,1))
check("EP055 diagonalization exact",P.T*P==I and P.det()==1 and P.T*A*P==D and A*P==P*D)
check("EP055 J eigenvalue repeated",sp.factor((J-l*I).det())==(l-2)**2)
check("EP055 defective J",(J-2*I).rank()==1 and len((J-2*I).nullspace())==1)
check("EP056 b/2 cross term", sp.expand((sp.Matrix([x,y]).T*sp.Matrix([[a,b/2],[b/2,k]])*sp.Matrix([x,y]))[0])==a*x*x+b*x*y+k*y*y)
check("EP056 ellipse passive rotation",sp.expand((xy.T*A*xy)[0])==4*u*u+2*v*v)
check("EP056 explicit mixed cancellation",sp.expand((3*(u-v)**2+2*(u-v)*(u+v)+3*(u+v)**2)/2)==4*u*u+2*v*v)
check("EP056 canonical ellipse semiaxes",sp.simplify((4*u*u+2*v*v)/8)==u*u/2+v*v/4)
check("EP056 hyperbola form",sp.expand((xy.T*QH*xy)[0])==u*u-v*v and P.T*QH*P==sp.diag(1,-1))
check("EP056 parabola form",sp.expand((xy[0]+xy[1])**2-2*(xy[1]-xy[0]))==2*u*u-2*sp.sqrt(2)*v)
check("EP056 parabola matrix",P.T*QP*P==sp.diag(2,0))
# Actual NumPy run, same snippet as on screen. Exact GNU Octave example uses documented API;
# standalone Octave runtime is not installed here. Independent NumPy residual validates target equality.
An=np.array([[3.,1.],[1.,3.]])
w,V=np.linalg.eigh(An);res=float(np.linalg.norm(An@V-V@np.diag(w)))
check("NumPy displayed code executed",np.allclose(An@V,V@np.diag(w)) and np.allclose(w,[2,4]) and res<1e-12)
Pn=np.array(P).astype(float)
tt=np.linspace(0,2*np.pi,10001);unit=np.column_stack((np.cos(tt),np.sin(tt)))
img=unit@An.T; x1,y1=img.T
r_image=float(np.max(abs((3*x1-y1)**2+(-x1+3*y1)**2-64)))
check("EP054 image of circle",r_image<1e-12)
s=np.linspace(0,1,10001);As=(1-s[:,None,None])*np.eye(2)+s[:,None,None]*An
err=max(float(np.max(abs(As@np.array([1.,1.])-(1+3*s[:,None])*np.array([1.,1.])))),float(np.max(abs(As@np.array([-1.,1.])-(1+s[:,None])*np.array([-1.,1.])))),float(np.max(abs(As@np.array([1.,0.])-np.column_stack((1+2*s,s))))))
check("EP054 interpolation",err<1e-13)
ze=np.column_stack((np.sqrt(2)*np.cos(tt),2*np.sin(tt)));xe=ze@Pn.T
r_ell=float(np.max(abs(3*xe[:,0]**2+2*xe[:,0]*xe[:,1]+3*xe[:,1]**2-8)))
hy=np.linspace(-1,1,10001);zh=np.vstack([np.column_stack((sg*2*np.cosh(hy),2*np.sinh(hy))) for sg in (1,-1)]);xh=zh@Pn.T
r_hyp=float(np.max(abs(2*xh[:,0]*xh[:,1]-4)))
up=np.linspace(-2.15,2.15,10001);zp=np.column_stack((up,up*up/np.sqrt(2)));xp=zp@Pn.T
r_par=float(np.max(abs((xp[:,0]+xp[:,1])**2-2*(xp[:,1]-xp[:,0]))))
check("EP056 numerical ellipse locus",r_ell<1e-12)
check("EP056 numerical hyperbola locus",r_hyp<1e-12)
check("EP056 numerical parabola locus",r_par<1e-12)
r90=np.array([[0.,-1.],[1.,0.]])
rot_err=float(np.max(abs(np.sum(unit*(unit@r90.T),axis=1))))
check("EP054 rotation perpendicular",rot_err<1e-12)
angle=float(np.degrees(np.arctan2(1,3)))
out={"status":"PASS","assertions":len(checks),"checks":checks,"samples":{"circle":10001,"linear_interpolation":10001,"ellipse":10001,"hyperbola":20002,"parabola":10001,"rotation":10001},"max_residuals":{"image_circle":r_image,"interpolation":err,"ellipse":r_ell,"hyperbola":r_hyp,"parabola":r_par,"rotation":rot_err},"generic_rotation_deg":angle,"numpy_actual":{"eigenvalues":w.tolist(),"V":V.tolist(),"allclose":True,"residual_norm":res},"octave":{"execution":"not available; syntax and output semantics validated against official GNU Octave docs; target equality verified mathematically, not claimed executed"}}
Path(__file__).with_name("qa").joinpath("qa_teorica.json").write_text(json.dumps(out,indent=2,ensure_ascii=False))
print(json.dumps(out,indent=2,ensure_ascii=False))
