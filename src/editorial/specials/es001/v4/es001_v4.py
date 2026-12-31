from manim import *
import math, json
import numpy as np
from pathlib import Path
from es001_v3_reference import planet, sphere, xyzcurve, sat, rover_model, marker
config.background_color='#071A28';config.frame_width=9;config.frame_height=16
BG='#071A28';C='#35E4DE';A='#FFC66D';W='#F5F8FA';M='#9EB2C4';D='#294455';G='#85DE91';E='#FF7D89';BL='#4C8DDE'
def txt(s,size=42,c=W,width=8.1):
 m=Text(s,font='DejaVu Sans',font_size=size,color=c)
 if m.width>width:m.scale_to_fit_width(width)
 return m
def label(s,x,y,size=42,c=W,width=8.1):return txt(s,size,c,width).move_to([x,y,0])
def center(s,y,size=42,c=W,width=8.1):return label(s,0,y,size,c,width)
def bar(w,h,x,y,c=D):return RoundedRectangle(width=w,height=h,corner_radius=min(.13,h*.4),stroke_width=0,fill_color=c,fill_opacity=1).move_to([x,y,0])
def outline(w,h,x,y,c=D):return RoundedRectangle(width=w,height=h,corner_radius=.23,stroke_width=2,stroke_color=c,fill_color='#10283B',fill_opacity=.96).move_to([x,y,0])
def ship(c,rad=.20):
 return VGroup(Dot(radius=rad*1.65,color=c).set_opacity(.13),Dot(radius=rad*1.27,color=c).set_opacity(.22),Dot(radius=rad,color=c),Dot(radius=rad*.45,color=W))
def server(x,y,col):
 box=outline(.95,1.1,x,y,col)
 return VGroup(box,*[VGroup(Line([x-.28,y+dy,0],[x+.14,y+dy,0],color=M,stroke_width=2.5),Dot([x+.29,y+dy,0],radius=.044,color=col))for dy in [-.27,0,.27]])
def laptop(x,y,col):
 scr=RoundedRectangle(width=1.13,height=.81,corner_radius=.07,stroke_width=2,stroke_color=col,fill_color='#132B40',fill_opacity=1).move_to([x,y+.10,0])
 return VGroup(scr,Polygon([x-.50,y-.36,0],[x+.50,y-.36,0],[x+.72,y-.54,0],[x-.72,y-.54,0],color=col,fill_color='#25465F',fill_opacity=1,stroke_width=2),Line([x-.36,y+.10,0],[x+.36,y+.1,0],color=col,stroke_width=3))
def mini_planet(x,y,col,earth=False):
 b=Circle(.53,stroke_width=2,stroke_color=col,fill_color='#1E456F' if earth else '#994F34',fill_opacity=1).move_to([x,y,0])
 arcs=VGroup(*[Arc(radius=r,start_angle=ph,angle=1.8,stroke_width=4,stroke_color=col).move_to([x-.1,y+.03,0]) for r,ph in [(.32,.4),(.43,3.2)]])
 return VGroup(b,arcs)
def arrow(a,b,col=C,sw=4):return Arrow(a,b,buff=.07,color=col,stroke_width=sw,max_tip_length_to_length_ratio=.09)
def line2(a,b,col=D,sw=4):return Line(a,b,color=col,stroke_width=sw)
class ES001v4(ThreeDScene):
 def setup(self):
  super().setup();self.persistent=[];self.live=[];self.boundaries=[]
 def fix(self,*m):self.add_fixed_in_frame_mobjects(*m);self.live.extend(m);return m[0]if len(m)==1 else m
 def obj(self,*m):self.add(*m);self.live.extend(m);return m[0]if len(m)==1 else m
 def cut(self,phi=0,theta=-90):
  self.boundaries.append(round(self.time,4))
  self.remove(*[m for m in list(self.mobjects) if m not in self.persistent])
  self.remove_fixed_in_frame_mobjects(*self.live);self.live=[]
  self.set_camera_orientation(phi=phi*DEGREES,theta=theta*DEGREES,zoom=1)
 def title(self,a,b=None):
  self.fix(center(a,6.05,59,W))
  if b:self.fix(center(b,5.19,33,C))
 def foot(self,s):self.fix(center(s,-6.72,26,M))
 def reveal(self,m,rt=.3):
  self.fix(m);m.set_opacity(0);self.play(m.animate.set_opacity(1),run_time=rt)
  return m
 def replace(self,old,new,rt=.22):
  self.fix(new);new.set_opacity(0);self.play(old.animate.set_opacity(0),new.animate.set_opacity(1),run_time=rt);self.remove(old);self.remove_fixed_in_frame_mobjects(old)
  return new
 def dotflight(self,a,b,col=C,duration=1.5,three=False):
  q=marker(.12,col) if three else ship(col,.125)
  q.move_to(a)
  if three:self.obj(q)
  else:self.fix(q)
  self.play(q.animate.move_to(b),run_time=duration,rate_func=linear)
  self.remove(q)
  if not three:self.remove_fixed_in_frame_mobjects(q)
 def build(self):
  # EDITORIAL cue: the experiment is already on-screen in the opening frame.
  header=VGroup(center('INTELLECTA  /  ES001',7.47,29,C),line2([-4.05,7.0,0],[4.05,7.0,0],D,2),center('CIENCIA EN MOVIMIENTO',-7.47,24,M))
  self.add_fixed_in_frame_mobjects(header);self.persistent=[header]
 def construct(self):
  self.build()
  # 1: Same action and controlled modeled RTT. Dynamic connection demonstration.
  self.cut();self.title('¿UN CLIC DE 36 MINUTOS?','Mismo TCP. Dos mundos.')
  for y,col,top in [(2.75,C,'A  /  TIERRA → TIERRA'),(-1.52,A,'B  /  TIERRA → MARTE')]:
   self.fix(outline(8.05,3.65,0,y,col),label(top,-.4,y+1.38,30,col),laptop(-2.8,y+.20,C),
    line2([-2.12,y+.22,0],[2.12,y+.22,0],D,8))
  self.fix(server(2.83,2.95,C),mini_planet(2.83,-1.30,A))
  for y in [2.75,-1.52]:self.fix(label('ABRIR',-2.75,y-.83,26,W,1.6))
  x1,x2=-2.08,2.08;yu,yl=2.97,-1.30
  top=ship(C,.12).move_to([x1,yu,0]);bot=ship(A,.16).move_to([x1,yl,0])
  self.fix(top,bot)
  local=self.fix(label('SYN',.75,1.62,35,C,4.2));mars=self.fix(label('SYN',.75,-2.83,35,A,4.2))
  timep=ValueTracker(0);self.fix(center('RELOJ DE MARTE',-3.85,28,A),bar(6.65,.18,0,-4.46,D))
  for x,m in [(-3.32,'0'),(0,'18'),(3.32,'36 min')]:self.fix(label(m,x,-4.91,28,M,1.8))
  progress=always_redraw(lambda:Rectangle(width=max(.025,6.65*timep.get_value()),height=.18,stroke_width=0,fill_color=A,fill_opacity=1).move_to([-3.325+3.325*timep.get_value(),-4.46,0]))
  self.fix(progress);self.foot('Ejemplos de RTT · tiempo visual comprimido de forma desigual.')
  self.play(top.animate.move_to([x2,yu,0]),bot.animate.move_to([x1+.75,yl,0]),timep.animate.set_value(.09),run_time=.6,rate_func=linear)
  self.play(top.animate.move_to([x1,yu,0]),bot.animate.move_to([x1+1.55,yl,0]),timep.animate.set_value(.186),run_time=.6,rate_func=linear)
  local=self.replace(local,label('20 ms',.75,1.62,57,G,4.2),.16)
  self.fix(label('INICIADOR LISTO',.7,2.22,25,G,4.0));self.remove(top)
  self.play(bot.animate.move_to([x2,yl,0]),timep.animate.set_value(.5),run_time=1.05,rate_func=linear)
  mars=self.replace(mars,label('18 min →',.75,-2.83,47,A,4.2),.25)
  self.play(bot.animate.move_to([x1,yl,0]),timep.animate.set_value(1.0),run_time=1.62,rate_func=linear)
  self.remove(bot);mars=self.replace(mars,label('36 min',.75,-2.83,62,A,4.2),.2)
  self.fix(label('INICIADOR LISTO',.7,-2.14,25,G,4.0))
  self.reveal(center('¡108.000 veces más espera!',-5.72,53,A),.18)
  self.play(Indicate(mars,color=A,scale_factor=1.12),Indicate(local,color=G,scale_factor=1.07),run_time=.8)
  progress.clear_updaters();self.wait(.9)
  # 2: Causal mechanism. Actual geometry moves; distance and time change together.
  self.cut(phi=40,theta=-95);self.title('EL LÍMITE ES FÍSICO','No importa cuán rápido sea el módem')
  # Real orbital motion, explicitly illustrative and not scaled.
  epath=lambda t:np.array([1.45*np.cos(t),1.45*np.sin(t),0.])
  mpath=lambda t:np.array([3.26*np.cos(t),3.26*np.sin(t)*np.cos(.18),3.26*np.sin(t)*np.sin(.18)])
  sun=sphere(.52,'#F6AD43');e=planet(.36,'#326B99','earth').move_to(epath(.1));m=planet(.31,'#B96337','mars').move_to(mpath(.1))
  self.obj(sun,e,m,xyzcurve(epath,col=BL,sw=2,n=90),xyzcurve(mpath,col=A,sw=2,n=100))
  t=ValueTracker(.1)
  m.add_updater(lambda o:o.move_to(mpath(t.get_value())))
  l=always_redraw(lambda:Line(e.get_center(),m.get_center(),color=C,stroke_width=4));self.obj(l)
  self.fix(center('c = 299.792 km/s',3.75,50,C),center('t = d/c',-3.70,63,W))
  near=self.reveal(center('54,6 millones de km  ≈ 3 min',-4.56,40,C),.4)
  self.move_camera(phi=38*DEGREES,theta=-76*DEGREES,run_time=3.6,added_anims=[t.animate.set_value(2.65)],rate_func=linear)
  far=self.replace(near,center('400,2 millones de km  ≈ 22,4 min',-4.56,40,A),.3)
  self.move_camera(phi=54*DEGREES,theta=-96*DEGREES,run_time=2.6,added_anims=[t.animate.set_value(3.24)],rate_func=linear)
  self.fix(center('Distancia y tiempos aproximados: NASA',-5.3,32,M));self.foot('Órbitas esquemáticas, no a escala; cifras no derivadas del dibujo.')
  m.clear_updaters();self.wait(.45)
  # 3: another dramatic payoff: initiating side ready at 36, server only at 54.
  self.cut();self.title('¡Y 36 MIN NO ES EL FINAL!','TCP abre una conexión con tres mensajes.')
  xl,xr=-2.65,2.65; y0,y1,y2,y3=2.58,.8,-1.0,-2.8
  self.fix(laptop(xl,3.72,C),mini_planet(xr,3.72,A),label('TIERRA',xl,4.64,30,C),label('MARTE',xr,4.64,30,A))
  for x in (xl,xr):self.fix(DashedLine([x,3.0,0],[x,-3.34,0],stroke_width=2,color=M,dash_length=.13))
  self.fix(label('0 min',xl-.03,3.03,27,W,1.6))
  for name,a,b,col,tend in [('SYN',(xl,y0,0),(xr,y1,0),C,'18 min'),('SYN-ACK',(xr,y1,0),(xl,y2,0),A,'36 min'),('ACK',(xl,y2,0),(xr,y3,0),C,'54 min')]:
   ar=arrow(a,b,col,5);self.fix(ar);ar.set_opacity(.23)
   p=ship(col,.15).move_to(a);self.fix(p)
   lab=label(name,0,(a[1]+b[1])/2+.36,37,col);self.fix(lab);lab.set_opacity(0)
   self.play(p.animate.move_to(b),lab.animate.set_opacity(1),ar.animate.set_opacity(1),run_time=2.19,rate_func=linear)
   self.remove(p);self.fix(label(tend,b[0],b[1]-.42,31,col,1.8))
   if name=='SYN-ACK':self.reveal(label('LISTO',xl,-4.02,43,G,2.65),.25)
   if name=='ACK':self.reveal(label('LISTO',xr,-4.02,43,G,2.65),.25)
  self.fix(center('54 MIN',-5.2,77,A),center('hasta establecer ambos extremos',-5.94,33,W))
  self.foot('Modelo: 18 min/tramo, sin pérdidas ni procesamiento.')
  self.play(Indicate(self.live[-3],color=A,scale_factor=1.04),run_time=.7)
  # 4: Controlled experiment on throughput: same transit time, different occupancy.
  self.cut();self.title('¿MÁS ANCHO DE BANDA?','Misma distancia, distinta tasa de envío.')
  xx1,xx2=-3.38,3.38
  self.fix(center('TASA BAJA',3.95,33,M),center('TASA ALTA',.55,33,C))
  for y in (2.9,-.5):
   self.fix(bar(7.4,.60,0,y,D),server(xx2,y,C),laptop(xx1,y,C))
  tracker=ValueTracker(0)
  for y,count,spacing,col in [(2.9,4,.26,M),(-.5,9,.12,C)]:
   for j in range(count):
    obj=bar(.27,.28,xx1,y,col);self.fix(obj);obj.set_opacity(0)
    def follow(o,j=j,y=y,spacing=spacing):
     phase=tracker.get_value()-j*spacing
     o.move_to([xx1+(xx2-xx1)*np.clip(phase,0,1),y,0]);o.set_opacity(1 if 0<=phase<=1 else 0)
    obj.add_updater(follow)
  self.fix(center('Los primeros llegan a la vez',-2.15,39,W))
  self.play(tracker.animate.set_value(1),run_time=3.35,rate_func=linear)
  self.reveal(center('18 min',-3.15,55,A),.25)
  flashes=VGroup(Circle(radius=.59,color=G,stroke_width=5).move_to([xx2,2.9,0]),Circle(radius=.59,color=G,stroke_width=5).move_to([xx2,-.5,0]));self.fix(flashes);self.play(flashes.animate.set_opacity(.16),run_time=.38)
  self.play(tracker.animate.set_value(1.85),run_time=2.7,rate_func=linear)
  self.remove(flashes)
  for m in self.live:m.clear_updaters()
  self.reveal(center('Más datos en viaje ≠ menor retardo',-4.6,40,C),.4)
  self.foot('Dos enlaces ideales con el mismo retardo de propagación.')
  # 5: mathematically justified visual of window/BDP. Fill before ACK.
  self.cut();self.title('LA RED TIENE QUE LLENARSE','A 1 Mbit/s con RTT = 36 min')
  a,b=np.array([-3.20,2.35,0]),np.array([3.20,2.35,0])
  self.fix(laptop(-3.4,2.35,C),server(3.4,2.35,A),line2(a,b,D,8),arrow([3.25,1.32,0],[-3.25,1.32,0],D,3),center('ACK',.8,25,M))
  # A large visual inventory of unacknowledged data; each illustrated cell 10 MB.
  cells=VGroup()
  for n in range(27):
   x=-3.40+(n%9)*.85;y=-.45-(n//9)*.62
   cells.add(bar(.67,.46,x,y,C).set_opacity(.08))
  self.fix(cells)
  s=ValueTracker(0)
  digits=VGroup(*[center(f'{10*i} MB',-3.0,66,A).set_opacity(1 if i==0 else 0)for i in range(28)]);self.fix(digits)
  def update_digits(g):
   n=min(27,int(s.get_value()+1e-7))
   for i,q in enumerate(g):q.set_opacity(1 if i==n else 0)
  digits.add_updater(update_digits)
  for ix,cell in enumerate(cells):cell.add_updater(lambda o,i=ix:o.set_opacity(.08 if s.get_value()<i+1 else .94))
  stream=VGroup(*[ship(C,.10).move_to(a)for i in range(9)]);self.fix(stream)
  for j,p in enumerate(stream):
   def update_stream(o,j=j):
    o.move_to(a+(b-a)*((s.get_value()/8+j/9)%1.0));o.set_opacity(1 if s.get_value()>3*j else 0)
   p.add_updater(update_stream)
  self.play(s.animate.set_value(27),run_time=4.0,rate_func=linear)
  digits.clear_updaters();self.remove(digits);counter=self.fix(center('270 MB',-3.0,66,A))
  for m in [cells,stream]:m.clear_updaters(recursive=True)
  self.reveal(center('BDP = tasa × RTT',-4.02,50,W),.3)
  self.reveal(center('1.000.000 bit/s × 2.160 s ÷ 8',-4.85,34,C),.3)
  self.reveal(center('270 MB sin confirmar idealmente',-5.63,35,A),.35)
  self.foot('Ejemplo hipotético · MB decimales · celdas de 10 MB.')
  self.play(Indicate(counter,color=A,scale_factor=1.12),run_time=.55)
  # 6: disruption by conjunction, geometry actually moves.
  self.cut(phi=46,theta=-90);self.title('PERO ¿Y SI SE CORTA?','Conjunción solar: el camino pasa cerca del Sol.')
  et=np.array([-2.98,1.16,0]);mt=np.array([2.96,1.16,.20]);earth=planet(.90,'#326B99','earth').move_to(et)
  mar=planet(.83,'#B96337','mars').move_to(mt);sol=sphere(.92,'#F8AC43');self.obj(earth,mar,sol)
  for radius,phase in [(1.18,.2), (1.58,-.45),(1.99,.67)]:
   self.obj(xyzcurve(lambda t,r=radius,p=phase:r*np.array([np.cos(t),np.sin(t)*np.cos(p),np.sin(t)*np.sin(p)]),col='#CB7546',sw=2,n=70))
  aa=et+RIGHT*.90;bb=mt-RIGHT*.83
  link=Line(aa,bb,color=C,stroke_width=5,stroke_opacity=.63);self.obj(link)
  packet=marker(.17,A).move_to(aa);self.obj(packet)
  self.fix(label('TIERRA',-3.0,-.74,31,C),label('MARTE',3.0,-.74,31,A));signal_state=self.fix(center('SEÑAL EN VUELO',3.93,36,W))
  self.move_camera(phi=42*DEGREES,theta=-82*DEGREES,added_anims=[packet.animate.move_to(aa+.44*(bb-aa))],run_time=2.4,rate_func=linear)
  self.play(FadeOut(packet),link.animate.set_stroke(color=E,opacity=.22),run_time=.28)
  signal_state=self.replace(signal_state,center('SEÑAL DEGRADADA',3.93,36,E),.25)
  self.reveal(center('¡SIN RESPUESTA!',-2.85,64,E),.3)
  self.reveal(center('El plasma solar puede interferir',-4.18,39,W),.3)
  self.move_camera(phi=58*DEGREES,theta=-98*DEGREES,run_time=2.9,rate_func=linear)
  self.fix(center('Reintentos y temporizadores adaptativos',-5.22,34,A))
  self.foot('Interrupción ilustrativa; no siempre ocurre un corte total.')
  # 7: alternate architecture stores-and-carries during a blocked direct link.
  self.cut(phi=45,theta=-90);self.title('¿CÓMO ENVIAR SI HAY CORTES?','DTN: conservar el dato hasta tener contacto.')
  ctr=np.array([.70,0,0]);ter=np.array([-3.45,.0,0]);R=1.45;rr=2.32;inc=PI/4
  orb=lambda t:ctr+rr*np.array([np.cos(t),np.sin(t)*np.cos(inc),np.sin(t)*np.sin(inc)])
  mar=planet(R,'#B96337','mars').move_to(ctr);e=planet(.52,'#326B99','earth').move_to(ter);rr_pos=ctr+RIGHT*(R+.11)
  rover=rover_model().move_to(rr_pos);o=sat().scale(1.17).move_to(orb(0));track=xyzcurve(orb,col='#658CA8',sw=2.5,n=90)
  self.obj(mar,e,rover,track,o)
  self.fix(label('TIERRA',-3.45,-.98,29,C),label('MARTE',.70,-2.20,29,A),center('ROVER → RELÉ → TIERRA',3.8,35,M))
  state=self.fix(center('RECIBE EL DATO',-3.3,48,C));self.dotflight(rr_pos,orb(0),A,.85,True)
  q=Cube(side_length=.23,fill_color=A,fill_opacity=1,stroke_color=W,stroke_width=1).move_to(orb(0)+OUT*.35)
  a=ValueTracker(0);o.add_updater(lambda z:z.move_to(orb(a.get_value())));q.add_updater(lambda z:z.move_to(orb(a.get_value())+OUT*.35))
  self.obj(q)
  blocked=DashedLine(orb(0),ter,color=E,stroke_width=3,dash_length=.2);self.obj(blocked)
  state=self.replace(state,center('GUARDA Y TRANSPORTA',-3.3,45,A),.25)
  contact_state=self.fix(center('Sin contacto disponible',-4.4,39,E));self.play(FadeOut(blocked),run_time=.2)
  self.move_camera(phi=54*DEGREES,theta=-79*DEGREES,run_time=5.0,added_anims=[a.animate.set_value(PI)],rate_func=linear)
  self.remove(q);o.clear_updaters();q.clear_updaters()
  state=self.replace(state,center('REENVÍA CUANDO PUEDE',-3.3,44,G),.2)
  contact=center('Hay contacto disponible',-4.4,38,G);self.replace(contact_state,contact,.2)
  self.obj(Line(orb(PI),ter,color=C,stroke_width=4))
  self.dotflight(orb(PI),ter,C,2.3,True)
  self.reveal(center('Bundle Protocol v7',-5.35,42,C),.4)
  self.play(Indicate(contact,color=C,scale_factor=1.04),run_time=.65)
  self.foot('Órbita de 45° y ventanas de contacto idealizadas.')
  # 8: conclusion answers question, three sequential takeaways with moving packet.
  self.cut();self.title('INTERNET ENTRE PLANETAS','No hay magia: hay otra arquitectura.')
  left=mini_planet(-3.0,2.0,C,True);right=mini_planet(3.0,2.0,A)
  self.fix(left,right,bar(4.8,.13,0,2.0,D))
  p=ship(A,.16).move_to([-2.45,2,0]);self.fix(p)
  self.fix(center('TCP/IP no es imposible',3.68,45,W))
  self.play(p.animate.move_to([2.45,2,0]),run_time=1.25,rate_func=linear)
  self.reveal(center('DTN tolera cortes y retrasos',.55,44,C),.4)
  self.reveal(center('BPv7 puede usar TCPCLv4',-.65,37,W),.3)
  self.reveal(center('La luz sigue tardando igual.',-2.05,53,A),.4)
  self.fix(center('No garantiza entrega ni elimina el retardo.',-3.38,32,M))
  self.play(Indicate(p,color=A,scale_factor=1.15),run_time=1.35)
  self.foot('RFC 9293 · 2488 · 9171 · 9174 · NASA/JPL')
  self.wait(1.35)
  self.boundaries.append(round(self.time,4));Path('ES001_v4_boundaries.json').write_text(json.dumps(self.boundaries))
