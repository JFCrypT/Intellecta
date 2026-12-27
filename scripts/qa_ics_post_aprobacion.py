from pathlib import Path
import hashlib,json,math
import numpy as np
from scipy.integrate import solve_ivp
from PIL import Image
items=[
('EP025',Path('build/purdue_v31/QA_RENDER_v3_1.json'),Path('build/purdue_v31')),
('EP026',Path('episodes/EP026/produccion/QA_RENDER_v3.json'),Path('build/ICS_review/frames')),
('EP027',Path('episodes/EP027/produccion/QA_RENDER_v3.json'),Path('build/ICS_review/frames')),
('CS009',Path('cheatsheets/CS009/MANIFEST_REVISION.json'),Path('build/ICS_review/frames'))]
for ep,manifest,folder in items:
 m=json.load(open(manifest));fs=m.get('frames',m.get('archivos'))
 assert len(fs)==6
 for item in fs:
  p=folder/item.get('file',item.get('nombre'))
  assert hashlib.sha256(p.read_bytes()).hexdigest()==item['sha256'] and p.stat().st_size==item['bytes']
  with Image.open(p) as im:im.load();assert im.size==(1080,1350 if ep=='CS009' else 1920)
 print(ep, '6/6 SHA bytes dimensión exactos')
assert 640*.001==.64
assert 640<2**16
assert 10000*100e-6==1
assert .1/10==.01
print('Escala 640*0.1 pp = 64%%; RC tau=1s RL tau=.01s; 1tau %.6f%%, 5tau %.6f%%'%(100*(1-math.exp(-1)),100*(1-math.exp(-5))))
L=.1;C=100e-6
w=1/math.sqrt(L*C);rc=2*math.sqrt(L/C)
print('omega',w,'Rcrit serie',rc,'Rcrit paralelo',.5*math.sqrt(L/C))
for xi in [0,.25,1,4]:
 R=rc*xi
 tau=np.linspace(0,40,500)
 # ODE dimensionless second order normalized, independent vs analytic formulas
 y=solve_ivp(lambda t,y:[y[1],1-2*xi*y[1]-y[0]],(0,40),[0,0],t_eval=tau,rtol=1e-10,atol=1e-12).y[0]
 if xi<1:
  z=math.sqrt(1-xi*xi);a=1-np.exp(-xi*tau)*(np.cos(z*tau)+xi/z*np.sin(z*tau))
 elif xi==1:a=1-(1+tau)*np.exp(-tau)
 else:
  p=-xi+math.sqrt(xi*xi-1);q=-xi-math.sqrt(xi*xi-1);a=1+(q*np.exp(p*tau)-p*np.exp(q*tau))/(p-q)
 err=float(max(abs(y-a)));assert err<1e-8
 roots=np.linalg.eigvals([[-R/L,-1/L],[1/C,0]])
 print('xi',xi,'R',R,'pole',roots,'max ODE error',err)
rng=np.random.default_rng(2501)
for _ in range(200):
 R,L,C=np.exp(rng.uniform(-4,5,3))
 for model,t in [([[-R/L,-1/L],[1/C,0]],-R/L),([[-1/(R*C),-1/C],[1/L,0]],-1/(R*C))]:
  assert np.isclose(np.trace(model),t) and np.isclose(np.linalg.det(model),1/(L*C))
  assert np.max(np.linalg.eigvals(model).real)<0
print('400 state matrices trace/det and poles PASS')
