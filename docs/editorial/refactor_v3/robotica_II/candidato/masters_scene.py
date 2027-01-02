"""Full-length candidates driven by verified voice-take durations; Manim 0.19."""
from scenes_v3 import *
import json
from pathlib import Path
D=Path(__file__).resolve().parent
beats=json.loads((D/"beat_times.json").read_text())
class Timed(Base):
 def beat(self,i):return beats[type(self).__name__][i]
 def rotate(self,g,c,fun,d):self.play(UpdateFromAlphaFunc(g,lambda m,t:m.become(body(fun(t),c))),run_time=d,rate_func=linear)
 def dual(self,g,h,a,b,f,gg,d):self.play(UpdateFromAlphaFunc(g,lambda m,t:m.become(body(f(t),a))),UpdateFromAlphaFunc(h,lambda m,t:m.become(body(gg(t),b))),run_time=d,rate_func=linear)
 def cap(self,*lines):
  if getattr(self,'labels',None) is not None:
   self.remove_fixed_in_frame_mobjects(self.labels);self.remove(self.labels)
  self.labels=VGroup(*[tx(c,-3.05-k*.70,37 if k else 43,A if k else C) for k,c in enumerate(lines)])
  self.add_fixed_in_frame_mobjects(self.labels)
 def detail(self,text,y=3.86):
  if getattr(self,'details',None) is not None:
   self.remove_fixed_in_frame_mobjects(self.details);self.remove(self.details)
  self.details=tx(text,y,32,M);self.add_fixed_in_frame_mobjects(self.details)
 def hold(self,d,rate=.035):
  self.begin_ambient_camera_rotation(rate=rate);self.wait(d);self.stop_ambient_camera_rotation()
 def axes_mark(self,c,R):
  return VGroup(*[DashedLine(c,c+2.1*R[:,i],color="#BDF7A9",stroke_width=4,dash_length=.18) for i in range(3)])
class EP154(Timed):
 def construct(self):
  self.start("Dos giros, dos resultados","¿Por qué el orden cambia la orientación?")
  l=np.array([-2.1,-.4,0]);r=np.array([2.1,-.4,0]);I=np.eye(3);a=body(I,l);b=body(I,r);self.add(axes(l),axes(r),a,b)
  self.detail("x = cian     y = ámbar     z = rosa")
  self.cap("A: Z → X          B: X → Z")
  d=self.beat(0);self.dual(a,b,l,r,lambda u:Rz(u*pi/2),lambda u:Rx(u*pi/2),d*.4);self.dual(a,b,l,r,lambda u:Rx(u*pi/2)@Rz(pi/2),lambda u:Rz(u*pi/2)@Rx(pi/2),d*.4);self.cap("A: y → −x          B: y → +z");self.wait(d*.2)
  d=self.beat(1);self.cap("Marco global fijo","Marco local: gira con la pinza");self.dual(a,b,l,r,lambda u:Rx((1-u)*pi/2)@Rz(pi/2),lambda u:Rz((1-u)*pi/2)@Rx(pi/2),d*.4);self.dual(a,b,l,r,lambda u:Rz((1-u)*pi/2),lambda u:Rx((1-u)*pi/2),d*.4);self.wait(d*.2)
  d=self.beat(2);self.cap("A: primero Z         B: primero X");self.dual(a,b,l,r,lambda u:Rz(u*pi/2),lambda u:Rx(u*pi/2),d*.45);self.cap("A: después X         B: después Z");self.dual(a,b,l,r,lambda u:Rx(u*pi/2)@Rz(pi/2),lambda u:Rz(u*pi/2)@Rx(pi/2),d*.45);self.cap("A: y → −x          B: y → +z");self.wait(d*.10)
  d=self.beat(3);self.cap("Columnas de R = ejes locales","Expresados en coordenadas globales")
  # Explicit matrix entries; illuminate second column, which is the local y vector.
  mats=VGroup()
  for x,mat,name in [(-2.08,Rx(pi/2)@Rz(pi/2),"A"),(2.08,Rz(pi/2)@Rx(pi/2),"B")]:
   mats.add(tx(name,3.18,35,W).shift(x*RIGHT))
   for rr in range(3):
    for cc in range(3):
     val=int(round(mat[rr,cc]))
     m=Text(str(val).replace("-","−"),font="DejaVu Sans Mono",font_size=34,color=A if cc==1 else W).move_to([x+(cc-1)*.62,2.55-rr*.48,0]);mats.add(m)
   for sign in (-1,1):
    xx=x+sign*1.13
    mats.add(VMobject(color=W,stroke_width=2).set_points_as_corners([[xx-sign*.15,2.82,0],[xx,2.82,0],[xx,1.35,0],[xx-sign*.15,1.35,0]]))
  self.add_fixed_in_frame_mobjects(mats);self.wait(d);self.remove_fixed_in_frame_mobjects(mats);self.remove(mats)
  d=self.beat(4);self.cap("A = Rx Rz          B = Rz Rx","El factor derecho actúa primero.");self.hold(d)
  d=self.beat(5);self.cap("R transpuesta · R = I","det(R) = +1","A ≠ B");self.hold(d)
  d=self.beat(6);self.detail("Música: Ganymede · congusbongus · CC0");self.cap("Objetivo: orientación B","La marca amarilla apunta a +Z.");g=VGroup(self.axes_mark(l,Rz(pi/2)@Rx(pi/2)),self.axes_mark(r,Rz(pi/2)@Rx(pi/2)));self.play(Create(g),run_time=d*.4);self.wait(d*.6)
class EP155(Timed):
 def construct(self):
  self.start("¡Los ángulos cambian!","¿Por qué la pinza sigue inmóvil?")
  c=np.array([0,-.3,0]);g=body(Ry(pi/2),c);self.add(axes(c),g);self.detail("ψ = yaw     θ = pitch     φ = roll")
  def sweep(pitch,start,end,d):
   t=ValueTracker(start)
   bases=VGroup(Line([-3,-2.35,0],[0,-2.35,0],color=M,stroke_width=2),Line([.1,-2.35,0],[3.1,-2.35,0],color=M,stroke_width=2))
   bars=VGroup(*[Rectangle(width=.02,height=.14,stroke_width=0,fill_color=cl,fill_opacity=1) for cl in (C,A)])
   self.add_fixed_in_frame_mobjects(bases,bars)
   for bar,x in zip(bars,[-3,.1]):bar.add_updater(lambda m,x=x:(m.stretch_to_fit_width(max(.02,t.get_value()/20)),m.move_to([x+max(.02,t.get_value()/20)/2,-2.35,0])))
   g.add_updater(lambda m:m.become(body(Rz(t.get_value()*DEGREES)@Ry(pitch)@Rx(t.get_value()*DEGREES),c)))
   self.play(t.animate.set_value(end),run_time=d,rate_func=linear);g.clear_updaters()
   for bar in bars:bar.clear_updaters()
   self.remove_fixed_in_frame_mobjects(bases,bars);self.remove(bases,bars)
  self.cap("Yaw y Roll: 0° → 60°","Pitch = 90°");sweep(pi/2,0,60,self.beat(0))
  d=self.beat(1);self.cap("Tres rotaciones intrínsecas","Ejes sucesivos: Z, Y, X");self.rotate(g,c,lambda u:Ry((1-u)*pi/2),d*.2);R=np.eye(3);self.rotate(g,c,lambda u:Rz(u*pi/3),d*.25);self.rotate(g,c,lambda u:Rz(pi/3)@Ry(u*pi/5),d*.25);self.rotate(g,c,lambda u:Rz(pi/3)@Ry(pi/5)@Rx(u*pi/4),d*.3)
  d=self.beat(2);self.cap("R = Rz(ψ) Ry(θ) Rx(φ)","Yaw, pitch, roll");self.hold(d)
  d=self.beat(3);self.cap("Pitch = 90°","Yaw y Roll aumentan juntos.");R0=Rz(pi/3)@Ry(pi/5)@Rx(pi/4);self.rotate(g,c,lambda u:Rz((1-u)*pi/3)@Ry(pi/5+(pi/2-pi/5)*u)@Rx((1-u)*pi/4),d*.35);sweep(pi/2,0,60,d*.65)
  d=self.beat(4);self.cap("(ψ, θ, φ) = (0°, 90°, 0°)","(ψ, θ, φ) = (60°, 90°, 60°)","La misma matriz R");self.wait(d)
  d=self.beat(5);self.cap("Ahora Pitch = 0°","Yaw y Roll aumentan juntos.");self.rotate(g,c,lambda u:Ry((1-u)*pi/2),d*.35);sweep(0,0,60,d*.65)
  d=self.beat(6);self.detail("Música: Day Dreams · HoliznaCC0 · CC0");self.cap("Bloqueo de cardán","Singularidad de coordenadas Euler","No es avería mecánica.");self.hold(d)
class EP156(Timed):
 def construct(self):
  self.start("Cuatro números para girar","Cuaterniones unitarios")
  c=np.array([0,-.3,0]);g=body(np.eye(3),c);self.add(axes(c),g)
  d=self.beat(0);self.cap("Misma orientación, otro lenguaje");self.rotate(g,c,lambda u:Rx(u*pi/2)@Rz(u*pi/2),d*.65);self.rotate(g,c,lambda u:Rx((1-u)*pi/2)@Rz((1-u)*pi/2),d*.35)
  d=self.beat(1);self.detail("n unitario · α ángulo de giro");self.cap("q = (cos(α/2), n sen(α/2))","||q|| = 1");self.rotate(g,c,lambda u:Rx(u*pi/2),d*.7);self.hold(d*.3)
  d=self.beat(2);self.cap("v' = parte vectorial de q(0,v)q*","q* es el conjugado");self.rotate(g,c,lambda u:Rx(pi/2*(1-u)),d*.4);self.rotate(g,c,lambda u:Rx(pi/2*u),d*.6)
  d=self.beat(3);self.cap("qx = (√2/2, √2/2, 0, 0)","qz = (√2/2, 0, 0, √2/2)");self.rotate(g,c,lambda u:Rx((1-u)*pi/2),d*.4);self.rotate(g,c,lambda u:Rz(u*pi/2),d*.4);self.wait(d*.2)
  d=self.beat(4);self.cap("Primero Z, después X","qxqz = (0,5; 0,5; −0,5; 0,5)");self.rotate(g,c,lambda u:Rx(u*pi/2)@Rz(pi/2),d*.6);self.hold(d*.4)
  d=self.beat(5);self.cap("Primero X, después Z","qzqx = (0,5; 0,5; 0,5; 0,5)");self.rotate(g,c,lambda u:Rx((1-u)*pi/2)@Rz(pi/2),d*.18);self.rotate(g,c,lambda u:Rz((1-u)*pi/2),d*.18);self.rotate(g,c,lambda u:Rx(u*pi/2),d*.32);self.rotate(g,c,lambda u:Rz(u*pi/2)@Rx(pi/2),d*.32)
  d=self.beat(6);self.detail("Música: Midnight Drive · congusbongus · CC0");self.cap("q y −q: misma orientación","Sin singularidad Euler","No elimina singularidades físicas");self.hold(d)
