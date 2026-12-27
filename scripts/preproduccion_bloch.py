"""Añadido v1.2 al ciclo cuántico: esfera de Bloch de un qubit puro.
La geometría se proyecta ortográficamente desde coordenadas tridimensionales.
No sustituye ni cambia las definiciones, fórmulas o gráficos previamente aprobados.
"""
from pathlib import Path
import sys, math, hashlib, json
import numpy as np
from PIL import Image,ImageDraw,ImageChops
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from scripts import preproduccion_cuantica as old
from src.produccion.revision_didactica import compose,font,place_formula,BG,PANEL,GRID,WHITE,MUTED,CYAN,AMBER
from cheatsheets import style as cs

TITLE='Esfera de Bloch'
DEFINITION='Un qubit puro, sin su fase global, se representa por un punto de la superficie de una esfera unitaria.'
FORMULA=r'|\psi\rangle=\cos(\theta/2)|0\rangle+e^{i\phi}\sin(\theta/2)|1\rangle'
APPLICATION='Ejemplo anterior: θ=π/3 y φ=π/2. El ángulo θ fija las probabilidades en Z; φ es la fase relativa.'
VOICE='La esfera de Bloch representa geométricamente un qubit puro, sin su fase global. El ángulo theta se mide desde el eje zeta, y fi en el plano ecuatorial. En el ejemplo anterior, theta vale pi sobre tres y fi pi sobre dos. Theta determina las probabilidades en la base computacional, y fi expresa la fase relativa.'
THETA=math.pi/3;PHI=math.pi/2
def bloch(theta,phi):
 return np.array([math.sin(theta)*math.cos(phi),math.sin(theta)*math.sin(phi),math.cos(theta)])
def diagram(im,box,u=1,compact=False):
 d=ImageDraw.Draw(im);left,top,right,bottom=box
 cx=(left+right)/2;cy=top+(bottom-top)*.5
 R=min((right-left)*.31,(bottom-top)*.34)
 az=math.radians(38);el=math.radians(18)
 sx=np.array([-math.sin(az),math.cos(az),0])
 sy=np.array([-math.sin(el)*math.cos(az),-math.sin(el)*math.sin(az),math.cos(el)])
 def p(v):
  v=np.asarray(v);return (cx+R*np.dot(sx,v),cy-R*np.dot(sy,v))
 def label(v,s,col=WHITE,n=33,anchor='mm',dx=0,dy=0):
  x,y=p(v);d.text((x+dx,y+dy),s,font=font(n,True),fill=col,anchor=anchor)
 def curve(points,col,w=3):
  d.line([p(v) for v in points],fill=col,width=w,joint='curve')
 def arrow(a,b,c,w=6):
  aa,bb=p(a),p(b);d.line((aa,bb),fill=c,width=w)
  ang=math.atan2(bb[1]-aa[1],bb[0]-aa[0]);k=15 if compact else 21
  d.polygon((bb,(bb[0]-k*math.cos(ang-.5),bb[1]-k*math.sin(ang-.5)),(bb[0]-k*math.cos(ang+.5),bb[1]-k*math.sin(ang+.5))),fill=c)
 # Wireframe: exact unit sphere, projected great circles and parallels.
 d.ellipse((cx-R,cy-R,cx+R,cy+R),fill=PANEL,outline=MUTED,width=3)
 t=np.linspace(0,2*np.pi,241)
 curve([(math.cos(a),math.sin(a),0) for a in t],GRID,4)
 curve([(math.cos(a),0,math.sin(a)) for a in t],GRID,3)
 curve([(0,math.cos(a),math.sin(a)) for a in t],GRID,3)
 for z0 in [-.5,.5]:
  rr=math.sqrt(1-z0*z0);curve([(rr*math.cos(a),rr*math.sin(a),z0) for a in t],GRID,2)
 for q,name in [(np.array([1,0,0]),'x'),(np.array([0,1,0]),'y'),(np.array([0,0,1]),'z')]:
  curve([-1.05*q,1.05*q],MUTED,3)
  arrow(.94*q,1.20*q,MUTED,3)
  if name!='z':label(1.28*q,name,MUTED,28 if compact else 35)
  else:label(1.23*q,'z',MUTED,28 if compact else 35,dx=30)
 # The poles are the computational basis, typeset to avoid missing glyphs.
 fsize=58 if compact else 64
 for q,expr in [((0,0,1),r'|0\rangle'),((0,0,-1),r'|1\rangle')]:
  x,y=p(q);place_formula(im,expr,(round(x-100),round(y-fsize/2),round(x-12),round(y+fsize/2)))
 # Projection and angular arcs. Animate orientation toward the approved example.
 th=THETA*(.15+.85*u);ph=PHI*u
 r=bloch(th,ph);proj=np.array([r[0],r[1],0]);origin=np.zeros(3)
 curve([r,proj],AMBER,3);curve([origin,proj],AMBER,3)
 theta_pts=[.57*bloch(a,ph) for a in np.linspace(0,th,65)]
 phi_pts=[.49*np.array([math.cos(a),math.sin(a),0]) for a in np.linspace(0,ph,65)]
 curve(theta_pts,CYAN,5);curve(phi_pts,AMBER,5)
 label(.72*bloch(th/2,ph),'θ',CYAN,34 if compact else 43,dx=16)
 label(.64*np.array([math.cos(ph/2),math.sin(ph/2),0]),'φ',AMBER,34 if compact else 43,dy=28)
 arrow(origin,r,CYAN,8 if not compact else 6)
 x,y=p(r);d.ellipse((x-8,y-8,x+8,y+8),fill=CYAN)
 place_formula(im,r'|\psi\rangle',(round(x+16),round(y-55),round(x+123),round(y+5)))
def art(u=1):
 im=Image.new('RGB',(1080,1920),BG);d=ImageDraw.Draw(im)
 old.mid(d,535,'ESTADO PURO DE UN QUBIT',35,CYAN,True)
 diagram(im,(100,595,920,1280),u)
 old.mid(d,1290,'θ: ángulo polar    φ: fase relativa',34,WHITE,True)
 old.mid(d,1350,'Ejemplo: θ = π/3, φ = π/2',32,AMBER)
 return im

def frame(i,u=1):
 if i==4:return compose(art(u),old.D['EP060'][0],dict(title=TITLE,definition=DEFINITION,formula=FORMULA,application=APPLICATION),i,6,'EP060',u)
 j=i if i<4 else i-1
 topic,rows=old.D['EP060'];a,b,c,d,k,_=rows[j-1]
 return compose(old.art(k,u),topic,dict(title=a,definition=b,formula=c,application=d),i,6,'EP060',u)

def card(i):
 if i==2:
  im,d=cs.page('CS024','Esfera de Bloch','02 / Geometría del estado puro',i,5,'COMPUTACIÓN CUÁNTICA')
  diagram(im,(90,245,990,845),1,True)
  cs.box(d,(60,840,1020,1055),'PARAMETRIZACIÓN DEL QUBIT')
  place_formula(im,FORMULA,(78,895,1002,970))
  place_formula(im,r'0\leq\theta\leq\pi,\quad 0\leq\phi<2\pi',(85,977,560,1036))
  cs.text(d,(580,996),'Sin fase global.',28,cs.FG)
  cs.box(d,(60,1070,1020,1245),'EJEMPLO: θ = π/3, φ = π/2')
  place_formula(im,r'P(0)=\cos^2(\theta/2)=3/4,\quad P(1)=1/4',(80,1130,1000,1202))
  return im
 j=i if i==1 else i-1
 title,sub,panels,end=old.CS[j-1]
 sub=f'{i:02}'+sub[2:]
 im,d=cs.page('CS024',title,sub,i,5,'COMPUTACIÓN CUÁNTICA')
 for k,(t,f,b) in enumerate(panels):
  y=260+k*260;cs.box(d,(60,y,1020,y+235),t);place_formula(im,f,(90,y+62,990,y+139))
  assert cs.wrapped(d,(90,y+157),b,900,26,cs.MUTED)<y+238
 assert cs.wrapped(d,(77,1070),end,935,32,cs.TEAL,True)<1260
 return im
def checks():
 rng=np.random.default_rng(6012);errs=[]
 X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
 for theta,phi in rng.uniform([0,0],[np.pi,2*np.pi],size=(500,2)):
  psi=np.array([np.cos(theta/2),np.exp(1j*phi)*np.sin(theta/2)])
  v=bloch(theta,phi);actual=np.array([np.vdot(psi,M@psi).real for M in (X,Y,Z)])
  errs.append(np.max(abs(v-actual)));assert np.allclose(np.linalg.norm(v),1)
  assert np.allclose(np.abs(psi)**2,[(1+v[2])/2,(1-v[2])/2])
 assert max(errs)<1e-12
 psi=np.array([np.cos(THETA/2),np.exp(1j*PHI)*np.sin(THETA/2)])
 assert np.allclose(psi,[np.sqrt(3)/2,1j/2])
 return dict(cases=500,max_pauli_error=float(max(errs)),example_bloch=bloch(THETA,PHI).tolist(),example_born=(np.abs(psi)**2).tolist(),prior_checks=old.checks())
def main(out):
 out.mkdir(parents=True,exist_ok=True);frames=[]
 for i in range(1,7):
  im=frame(i,1);p=out/f'EP060_v1.2_{i:02}.png';im.save(p,optimize=True)
  assert ImageChops.difference(frame(i,.4),im).crop((60,489,960,1370)).getbbox()
  frames.append(dict(id='EP060',scene=i,file=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size))
 for i in range(1,6):
  p=cs.export(card(i),'CS024',i,out)
  frames.append(dict(id='CS024',scene=i,file=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size))
 (out/'manifest.json').write_text(json.dumps(dict(version='v1.2',state='pendiente_aprobacion',frames=frames,QA=checks()),ensure_ascii=False,indent=2)+'\n')
 print(checks())
if __name__=='__main__':main(Path(sys.argv[1]))
