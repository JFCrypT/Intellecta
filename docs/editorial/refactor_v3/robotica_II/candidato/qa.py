import numpy as np
from scipy.spatial.transform import Rotation as S
from fontTools.ttLib import TTFont
from PIL import Image,ImageDraw,ImageFont
import json
from pathlib import Path
d=Path('.')
def rx(a):
 c,s=np.cos(a),np.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a):
 c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rz(a):
 c,s=np.cos(a),np.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def mul(p,q):
 a,u=p[0],p[1:];b,v=q[0],q[1:]
 return np.r_[a*b-u@v,a*v+b*u+np.cross(u,v)]
a=np.pi/2
A=rx(a)@rz(a); B=rz(a)@rx(a)
assert np.allclose(A@np.eye(3)[0],[0,0,1])
assert np.allclose(B@np.eye(3)[0],[0,1,0])
assert np.allclose(A @ np.eye(3)[1],[-1,0,0]) and np.allclose(B @ np.eye(3)[1],[0,0,1])
Q=np.sqrt(.5)
qx=np.array([Q,Q,0,0]); qz=np.array([Q,0,0,Q])
p=mul(qx,qz); q=mul(qz,qx)
assert np.allclose(p,[.5,.5,-.5,.5]) and np.allclose(q,[.5,.5,.5,.5])
assert np.allclose(S.from_quat(p,scalar_first=True).as_matrix(),A)
assert np.allclose(S.from_quat(q,scalar_first=True).as_matrix(),B)
rng=np.random.default_rng(20270102); err=0;orth=0;det=0;quat=0
for phi,theta,psi in rng.uniform(-np.pi,np.pi,(4000,3)):
 R=rz(psi)@ry(theta)@rx(phi)
 ref=S.from_euler('ZYX',[psi,theta,phi])
 err=max(err,np.max(np.abs(ref.as_matrix()-R)))
 orth=max(orth,np.max(np.abs(R.T@R-np.eye(3))))
 det=max(det,abs(np.linalg.det(R)-1))
 Q=ref.as_quat(scalar_first=True)
 qq=mul(mul(Q,np.array([0,1,0,0.])),Q*np.array([1,-1,-1,-1]))
 quat=max(quat,np.max(np.abs(qq[1:]-R[:,0])))
lock=max(np.max(np.abs(rz(t)@ry(a)@rx(t)-ry(a))) for t in np.linspace(-np.pi,np.pi,2001))
assert max(err,orth,det,quat,lock)<1e-12
results=dict(random_rotations=4000,euler_vs_scipy_max_error=err,orthogonality_max_error=orth,det_max_error=det,quaternion_action_max_error=quat,gimbal_lock_2001_samples_max_error=lock,sequence_z_then_x=A.round(12).tolist(),sequence_x_then_z=B.round(12).tolist(),q_xq_z=p.tolist(),q_zq_x=q.tolist())
font_paths={'Inter':('/usr/share/fonts/truetype/artifacts/inter/Inter_400Regular.ttf','/usr/share/fonts/truetype/artifacts/inter/Inter_700Bold.ttf'),'DejaVu Sans':('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')}
glyphs='áéíóúñ¿¡°₀₁₂₃θφψπᵀ⁻¹√×·→−≠±'
im=Image.new('RGB',(1080,1260),'#071A28'); dr=ImageDraw.Draw(im)
for i,(name,paths) in enumerate(font_paths.items()):
 y=30+620*i
 f=lambda n,b=False:ImageFont.truetype(paths[b],n)
 for j,(s,n,b,c) in enumerate([(name,32,True,'#35E4DE'),('Dos giros, dos resultados',62,True,'#F5F8FA'),('¿Por qué importa el orden?',43,False,'#A7BEC9'),('R = Rz(ψ) Ry(θ) Rx(φ)',52,False,'#FFC66D'),('θ = 90°   ·   x₁ → x₂',48,False,'#35E4DE'),('RᵀR = I   ·   det(R) = 1',44,False,'#F5F8FA')]):
  dr.text((50,y+j*87),s,font=f(n,b),fill=c)
 cmap=TTFont(paths[0]).getBestCmap()
 box=f(100).getbbox('x')
 results[name]={'x_bbox_at_100px':box,'x_height_px':box[3]-box[1],'title_width_at_62px':f(62,True).getlength('Dos giros, dos resultados'),'missing_glyphs':[c for c in glyphs if ord(c) not in cmap]}
im.save(d/'tipografia_ab_1080.png');im.resize((360,420),Image.Resampling.LANCZOS).save(d/'tipografia_ab_movil.png')
(d/'qa_modelo_tipografia.json').write_text(json.dumps(results,indent=2,ensure_ascii=False))
print(json.dumps(results,indent=2,ensure_ascii=False))
