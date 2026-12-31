from manim import *
import numpy as np
from pathlib import Path
import json
config.background_color='#071A28';config.frame_width=9;config.frame_height=16
BG='#071A28';C='#35E4DE';A='#FFC66D';W='#F5F8FA';M='#9EB2C4';D='#294455';G='#85DE91';E='#FF7D89'
def text(s,size=38,c=W,w=8.05):
 m=Text(s,font='DejaVu Sans',font_size=size,color=c)
 if m.width>w:m.scale_to_fit_width(w)
 return m
def L(s,x,y,size=38,c=W,w=8.05):return text(s,size,c,w).move_to([x,y,0])
def line(s,y,size=38,c=W,w=8.05):return L(s,0,y,size,c,w)
def xyzcurve(fun,a=0,b=TAU,col=C,sw=2,n=100):
 return VMobject(stroke_color=col,stroke_width=sw).set_points_as_corners([fun(t)for t in np.linspace(a,b,n)])
def flatten(v):return np.array(v,dtype=float)
def sphere(radius,col):
 return Sphere(radius=radius,resolution=(10,18),fill_color=col,checkerboard_colors=[col,col],stroke_width=0,fill_opacity=1)
def planet(radius,col,kind):
 g=VGroup(sphere(radius,col));r=radius*1.008
 # Native spherical curves are stylized geographic bands / surface markings, not a geographic map.
 contour='#83C3B1' if kind=='earth' else '#F6BE83'
 for phase in [0,1.9,4.10]:
  def f(t,ph=phase):
   lon=ph+t;lat=.38*np.sin(2.0*t+ph)+.24*np.cos(3*t);return r*np.array([np.cos(lat)*np.cos(lon),np.cos(lat)*np.sin(lon),np.sin(lat)])
  g.add(xyzcurve(f,-.68,.68,contour,sw=5,n=35))
 for lat in [-.55,.15,.56]:
  g.add(xyzcurve(lambda t,lat=lat:r*np.array([np.cos(lat)*np.cos(t),np.cos(lat)*np.sin(t),np.sin(lat)]),0,TAU,col=interpolate_color(ManimColor(col),ManimColor(W),.18),sw=1.1,n=65))
 return g
def marker(r=.13,col=A):
 return VGroup(sphere(r,col),sphere(r*1.55,col).set_opacity(.18))
def sat():
 body=Cube(side_length=.35,fill_color='#D9E6EA',fill_opacity=1,stroke_width=1,stroke_color=M)
 panels=VGroup(*[Prism(dimensions=[.55,.30,.045],fill_color='#2B6385',fill_opacity=1,stroke_color='#7AC4E7',stroke_width=1.5).shift(RIGHT*q*.51)for q in [-1,1]])
 boom=Line([0,0,.15],[0,0,.43],stroke_width=4,color=W)
 dish=Sphere(radius=.14,resolution=(6,10),fill_color=A,checkerboard_colors=[A,A],fill_opacity=1,stroke_width=0).shift(OUT*.4)
 return VGroup(body,panels,boom,dish)
def rover_model():
 body=Prism(dimensions=[.46,.35,.25],fill_color='#C9BCA6',fill_opacity=1,stroke_width=1,stroke_color=W)
 wheels=VGroup(*[Sphere(radius=.11,resolution=(5,8),fill_color=D,checkerboard_colors=[D,D],fill_opacity=1,stroke_width=0).shift([x,y,-.1])for x in [-.17,.17]for y in [-.21,.21]])
 mast=Line([0,0,.1],[0,0,.43],color=W,stroke_width=4)
 return VGroup(body,wheels,mast,Sphere(radius=.085,resolution=(5,8),fill_color=A,checkerboard_colors=[A,A],stroke_width=0).shift(OUT*.43))
class ES001(ThreeDScene):
 def setup(self):
  super().setup();self.boundaries=[];self.persistent=[];self.live=[]
 def fix(self,*m):
  self.add_fixed_in_frame_mobjects(*m);self.live.extend(m);return m[0]if len(m)==1 else m
 def obj(self,*m):self.add(*m);self.live.extend(m)
 def start(self):
  stars=VGroup(*[Dot([x,y,0],radius=r,color=M).set_opacity(o)for x,y,r,o in zip(np.random.default_rng(42).uniform(-4.4,4.4,41),np.random.default_rng(51).uniform(-6.75,6.5,41),np.random.default_rng(44).uniform(.012,.024,41),np.random.default_rng(45).uniform(.10,.28,41))])
  h=VGroup(line('INTELLECTA / ESPECIALES',7.48,27,C),line('ES001 · INTERNET INTERPLANETARIO',7.0,30,M),Line([-4.05,6.64,0],[4.05,6.64,0],color=D,stroke_width=2),line('CONOCIMIENTO EN MOVIMIENTO',-7.45,22,M))
  self.add_fixed_in_frame_mobjects(stars,h);self.persistent=[stars,h]
 def cut(self,phi=65,theta=-90):
  self.boundaries.append(round(self.time,4))
  self.remove(*[m for m in list(self.mobjects)if m not in self.persistent])
  self.remove_fixed_in_frame_mobjects(*self.live);self.live=[]
  self.set_camera_orientation(phi=phi*DEGREES,theta=theta*DEGREES,zoom=1)
 def heading(self,s,t):
  self.fix(line(s,5.99,47,W),line(t,5.06,33,M))
 def foot(self,s,y=-6.27,size=29,col=M):self.fix(line(s,y,size,col))
 def animlabel(self,s,y,size=35,col=W,rt=.4):
  m=self.fix(line(s,y,size,col));m.set_opacity(0);self.play(m.animate.set_opacity(1),run_time=rt);return m
 def orbitcamera(self,phi,theta,rt,anims=[]):
  self.move_camera(phi=phi*DEGREES,theta=theta*DEGREES,run_time=rt,added_anims=anims,rate_func=linear)
 def send(self,a,b,duration=1.8,col=A):
  path=Line(a,b,color=col,stroke_width=2,stroke_opacity=.43);d=marker(.12,col).move_to(a)
  self.obj(path,d);self.play(d.animate.move_to(b),run_time=duration,rate_func=linear);self.remove(d);self.live.remove(d)
 def pair(self,z=0,center_y=0):
  a=np.array([-2.5,center_y,z]);b=np.array([2.5,center_y,z+.14]);e=planet(1.25,'#326B99','earth').move_to(a);m=planet(.95,'#B96337','mars').move_to(b);self.obj(e,m)
  return a,b,e,m
 def construct(self):
  self.start()
  # 1 — Big 3-D opening and rapid payoff.
  self.cut(phi=70,theta=-90);self.heading('¿Por qué TCP/IP','no funciona igual en Marte?')
  a,b,e,m=self.pair(z=.15);self.fix(L('TIERRA',-2.5,-1.98,32,C),L('MARTE',2.5,-1.98,32,A),line('Ejemplo: 18 min por tramo',3.58,38,W),line('Radios, distancia y tiempo visual no a escala.',-6.35,25,M))
  start=a+np.array([1.25,0,0]);end=b-np.array([.95,0,0]);q=marker(.14).move_to(start);beam=Line(start,end,color=A,stroke_width=3,stroke_opacity=.55);self.obj(beam,q)
  self.orbitcamera(68,-82,2.15,[q.animate.move_to(end)])
  self.remove(q);self.live.remove(q);self.animlabel('18 min: señal recibida',-3.28,45,A,.35)
  self.send(end,start,1.75,C)
  self.animlabel('36 min: respuesta en Tierra',-4.54,51,C,.42);self.wait(1.85)
  # 2 — Heliocentric schema; visual orbit not mapped to physical extrema.
  self.cut(phi=56,theta=-91);self.heading('La señal no supera c','La geometría orbital cambia el retardo')
  sun=sphere(.58,'#F7A43C');self.obj(sun)
  ec=lambda t:np.array([1.60*np.cos(t),1.60*np.sin(t),0.])
  mc=lambda t:np.array([3.10*np.cos(t),3.10*np.sin(t)*np.cos(.13),3.10*np.sin(t)*np.sin(.13)])
  self.obj(xyzcurve(ec,col='#4B8DB7',sw=2,n=100),xyzcurve(mc,col='#D89561',sw=2,n=100))
  p=ValueTracker(.68);ee=planet(.31,'#326B99','earth').move_to(ec(.68));mm=planet(.27,'#B96337','mars').move_to(mc(1.50));self.obj(ee,mm)
  ee.add_updater(lambda q:q.move_to(ec(p.get_value())));mm.add_updater(lambda q:q.move_to(mc(1.5+.52*(p.get_value()-.68))))
  link=always_redraw(lambda:Line(ee.get_center(),mm.get_center(),color=C,stroke_width=3));self.obj(link)
  self.fix(line('Sol · Tierra · Marte (órbitas idealizadas)',3.95,28,M),line('t = d/c',-3.15,51,C),line('54,6–400,2 millones de km',-4.12,43,W),line('≈ 3–22,4 min por tramo (NASA)',-5.12,42,A),line('Órbitas, radios y distancias no a escala.',-6.3,27,M))
  self.orbitcamera(65,-78,7.0,[p.animate.set_value(3.8)]);ee.clear_updaters();mm.clear_updaters();self.wait(2.9)
  # 3 — Real handshake timing diagram; planets provide spatial anchor.
  self.cut(phi=70,theta=-90);self.heading('TCP: tres mensajes','Iniciador Tierra · servidor Marte')
  a,b,ep,mp=self.pair(z=3.0);ep.scale(.36);mp.scale(.43)
  self.fix(L('Tierra',-2.55,2.10,31,C),L('Marte',2.55,2.10,31,A),line('Ejemplo: 18 min por tramo',4.15,36,W))
  xl=-2.45;xr=2.45
  lifelines=VGroup(DashedLine([xl,1.55,0],[xl,-3.7,0],color=M,stroke_width=2),DashedLine([xr,1.55,0],[xr,-3.7,0],color=M,stroke_width=2))
  self.fix(lifelines);yy=[1.3,-.12,-1.54,-2.96]
  routes=[(xl,yy[0],xr,yy[1],'SYN','0 min','18 min',C),(xr,yy[1],xl,yy[2],'SYN-ACK','18 min','36 min',A),(xl,yy[2],xr,yy[3],'ACK','36 min','54 min',C)]
  self.fix(L('0 min',xl-.8,yy[0],28,M,w=1.3))
  for x1,y1,x2,y2,n,ts,te,col in routes:
   arrow=Arrow([x1,y1,0],[x2,y2,0],buff=.05,color=col,stroke_width=4,max_tip_length_to_length_ratio=.08);lab=line(n,(y1+y2)/2+.32,31,col)
   self.fix(arrow,lab);arrow.set_opacity(0);lab.set_opacity(0)
   d=Dot([x1,y1,0],radius=.095,color=col);self.fix(d)
   self.play(arrow.animate.set_opacity(1),lab.animate.set_opacity(1),d.animate.move_to([x2,y2,0]),run_time=2.35,rate_func=linear);self.remove(d)
   self.fix(L(te,x2+(.83 if x2>0 else -.83),y2,28,col,w=1.3))
   if n=='SYN-ACK':self.animlabel('Tierra: ESTABLISHED',-4.10,33,C,.3)
   if n=='ACK':self.animlabel('Marte: ESTABLISHED',-4.98,33,A,.3)
   self.wait(.55)
  self.fix(line('RTT = 36 min; ACK final = 54 min',-5.70,37,W),line('Sin pérdida ni procesamiento; tiempo comprimido.',-6.45,25,M));self.wait(4.4)
  # 4 — Conjunction, near-Sun path can degrade; no guaranteed blockage.
  self.cut(phi=66,theta=-90);self.heading('Y la distancia no es lo peor','Regancho · conjunción solar')
  en=np.array([-3.0,.75,0]);mn=np.array([3.0,.75,0]);e=planet(.66,'#326B99','earth').move_to(en);m=planet(.54,'#B96337','mars').move_to(mn);sol=sphere(.58,'#F8AC43');self.obj(e,m,sol)
  for rad,phase in [(0.82,0),(1.05,.49),(1.30,-.65)]:
   self.obj(xyzcurve(lambda t,r=rad,ph=phase:r*np.array([np.cos(t),np.sin(t)*np.cos(ph),np.sin(t)*np.sin(ph)]),col='#F1A963',sw=2,n=66))
  ar=Line(en+RIGHT*.66,mn- RIGHT*.54,color=E,stroke_width=3,stroke_opacity=.55);self.obj(ar)
  p=marker(.14,C).move_to(en+RIGHT*.66);self.obj(p)
  self.fix(L('Tierra',-3.0,-1.05,29,C),L('Sol',0,-1.3,29,A),L('Marte',3.0,-1.05,29,A),line('Plasma solar cerca de la línea de visión',3.52,33,W))
  self.orbitcamera(62,-81,2.5,[p.animate.move_to([-.85,.75,0])]);self.play(FadeOut(p),ar.animate.set_stroke(color=E,opacity=.15),run_time=.5)
  self.animlabel('La señal puede degradarse o interrumpirse.',-3.03,39,A,.45)
  self.animlabel('RTO/adaptación · reintentos · congestión',-4.28,30,W,.4)
  self.animlabel('No hay un timeout universal ni apagón garantizado.',-5.40,29,M,.4)
  self.wait(3.6)
  # 5 — Same propagation with different rates; train of packages and arithmetic.
  self.cut(phi=0,theta=-90);self.heading('Más ancho de banda ≠ menos retardo','Regancho · misma distancia y propagación')
  a=np.array([-3.4,2.23,0]);b=np.array([3.4,2.23,0]);u=np.array([-3.4,.65,0]);v=np.array([3.4,.65,0])
  for p,q,lab,col,n in [(a,b,'Menor tasa',M,4),(u,v,'Mayor tasa',C,9)]:
   self.fix(Line(p,q,color=D,stroke_width=6),L(lab,-2.1,p[1]+.47,28,col))
   dots=[RoundedRectangle(width=.29,height=.23,corner_radius=.05,fill_color=col,fill_opacity=1,stroke_width=0).move_to(p+LEFT*(j*.62))for j in range(n)]
   for d in dots:self.fix(d);d.set_opacity(0)
   # actual comparison shown concurrently below, so no timing discrepancy between rates.
  self.fix(line('Ambos tienen el mismo tiempo de viaje.',-1.06,34,M))
  tracks=[];t=ValueTracker(0)
  for p,q,n,col in [(a,b,4,M),(u,v,9,C)]:
   for j in range(n):
    d=RoundedRectangle(width=.26,height=.27,corner_radius=.04,fill_color=col,fill_opacity=1,stroke_width=0)
    delay=j*(1.9 if n==4 else .8)/10
    def updater(o,p=p,q=q,delay=delay):
     phase=(t.get_value()-delay);o.move_to(p+(q-p)*np.clip(phase,0,1));o.set_opacity(1 if 0<=phase<=1 else 0)
    self.fix(d);d.add_updater(updater);tracks.append(d)
  self.play(t.animate.set_value(1.7),run_time=3.8,rate_func=linear)
  for d in tracks:d.clear_updaters()
  self.animlabel('BDP = R · RTT',-2.0,53,C,.4);self.animlabel('R = 1 Mbit/s; RTT = 2160 s',-3.05,38,W,.4)
  self.animlabel('2,16·10⁹ bit / 8 = 270 MB',-4.08,53,A,.4)
  self.animlabel('Datos en vuelo para utilizar idealmente el enlace.',-5.08,30,W,.4)
  self.foot('MB decimales · ejemplo hipotético; no tasa medida.',-6.24,27,M);self.wait(4.15)
  # 6 — Store/carry/forward. Orbit geometry is genuinely XYZ and visible contact changes.
  self.cut(phi=65,theta=-90);self.heading('DTN: almacenar y reenviar','No exige un enlace continuo extremo a extremo')
  center=np.array([1.0,0,0]);earth=np.array([-3.3,0,0]);R=1.15;ro=2.05;inc=PI/4
  orb=lambda k:center+ro*np.array([np.cos(k),np.sin(k)*np.cos(inc),np.sin(k)*np.sin(inc)])
  mars=planet(R,'#B96337','mars').move_to(center);Terra=planet(.53,'#326B99','earth').move_to(earth)
  rover_pos=center+RIGHT*(R+.13);rv=rover_model().move_to(rover_pos)
  self.obj(mars,Terra,rv,xyzcurve(orb,0,TAU,col='#658CA8',sw=2,n=90))
  tr=ValueTracker(0);orbiter=sat().move_to(orb(0));self.obj(orbiter)
  orbiter.add_updater(lambda o:o.move_to(orb(tr.get_value())))
  self.fix(L('Tierra',-3.25,-.91,27,C),L('Marte',1.05,-1.78,27,A),line('Órbita inclinada 45° · esquema',3.72,31,M))
  step=self.fix(line('01 · Recibe un bundle del rover',-3.10,36,C))
  self.send(rover_pos,orb(0),1.2,A)
  bundle=Cube(side_length=.19,fill_color=A,fill_opacity=1,stroke_color=W,stroke_width=1).move_to(orb(0)+OUT*.25)
  bundle.add_updater(lambda b:b.move_to(orb(tr.get_value())+OUT*.25));self.obj(bundle)
  blocked=DashedLine(orb(0),earth,color=E,dash_length=.22,stroke_width=3);self.obj(blocked)
  waitnote=self.animlabel('Sin contacto con Tierra: se guarda.',-4.13,32,A,.4)
  self.play(FadeOut(blocked),run_time=.35);self.remove(step);self.remove_fixed_in_frame_mobjects(step);step=self.animlabel('02 · Transporta el bundle almacenado',-3.10,36,A,.45)
  self.orbitcamera(60,-78,5.3,[tr.animate.set_value(PI)])
  orbiter.clear_updaters();bundle.clear_updaters();self.remove(step);self.remove_fixed_in_frame_mobjects(step);step=self.animlabel('03 · Aparece el contacto; reenvía',-3.10,36,C,.45)
  self.remove(waitnote);self.remove_fixed_in_frame_mobjects(waitnote);self.animlabel('Contacto disponible: transmite hacia Tierra.',-4.13,30,C,.4);self.remove(bundle);self.live.remove(bundle);self.send(orb(PI),earth,2.6,C)
  self.animlabel('BPv7 · almacenamiento y reenvío',-5.18,42,C,.4)
  self.foot('No a escala; geometría y contactos idealizados.',-6.34,27,M);self.wait(2.2)
  # 7 — Closing distinction and caveats; no claim about all existing missions.
  self.cut(phi=70,theta=-90);self.heading('No es que TCP/IP sea imposible','Es otra arquitectura de comunicaciones')
  a,b,ep,mp=self.pair(z=1.05);ep.scale(.85);mp.scale(.85)
  self.obj(Line(a+RIGHT*1.05,b- RIGHT*.8,color=C,stroke_width=2.5,stroke_opacity=.6))
  self.fix(line('DTN / Bundle Protocol v7',3.55,47,A))
  self.animlabel('Puede utilizar TCP/IP en enlaces adecuados.',-2.75,36,C,.5)
  self.animlabel('BPv7 + TCPCLv4 es una opción (RFC 9174).',-3.72,32,W,.5)
  self.animlabel('DTN no elimina el retardo ni garantiza entrega.',-4.75,31,M,.5)
  self.animlabel('Conectar planetas exige tolerar interrupciones.',-5.8,35,A,.5)
  self.orbitcamera(61,-79,3.4);self.wait(1.4)
  self.boundaries.append(round(self.time,4));Path('ES001_boundaries.json').write_text(json.dumps(self.boundaries))
