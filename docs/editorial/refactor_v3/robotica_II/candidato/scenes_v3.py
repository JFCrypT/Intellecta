"""Candidate scenes. Manim 0.19, active world axes throughout."""
from manim import *
import numpy as np
from math import sin,cos,pi
config.frame_width=9
config.frame_height=16
import os
config.pixel_width=int(os.getenv("ROBOTICA_WIDTH","1080"))
config.pixel_height=int(os.getenv("ROBOTICA_HEIGHT","1920"))
config.frame_rate=int(os.getenv("ROBOTICA_FPS","30"))
config.background_color="#071A28"
C="#35E4DE";A="#FFC66D";W="#F5F8FA";M="#A7BEC9";P="#F398D7"
def Rx(t):
 c,s=cos(t),sin(t);return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def Ry(t):
 c,s=cos(t),sin(t);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def Rz(t):
 c,s=cos(t),sin(t);return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def tx(s,y,size=44,color=W):
 t=Text(s,font="Inter",font_size=size,color=color,weight="BOLD" if size>=55 else "NORMAL")
 if t.width>7.7:t.scale(7.7/t.width)
 return t.move_to([0,y,0])
def block(center,width,height,depth,color):
 # Six flat polygon faces, true 3D coordinates; no high-resolution tessellation.
 x,y,z=width/2,height/2,depth/2
 pts=np.array([[-x,-y,-z],[x,-y,-z],[x,y,-z],[-x,y,-z],[-x,-y,z],[x,-y,z],[x,y,z],[-x,y,z]])+np.array(center)
 fs=[(0,1,2,3),(4,5,6,7),(0,1,5,4),(2,3,7,6),(1,2,6,5),(0,3,7,4)]
 shades=[.62,.95,.74,.90,.82,.68]
 return VGroup(*[Polygon(*pts[list(f)],fill_color=interpolate_color(ManimColor("#071A28"),ManimColor(color),k),fill_opacity=1,stroke_color="#0B3542",stroke_width=1.1) for f,k in zip(fs,shades)])
def gripper():
 g=VGroup(block([0,0,0],.8,.9,.5,C),block([-.42,.64,0],.21,.9,.31,A),block([.42,.64,0],.21,.9,.31,A),block([.42,.98,.19],.20,.20,.17,P))
 g.add(Line(ORIGIN,1.55*UP,color=A,stroke_width=5),Line(ORIGIN,RIGHT*.85,color=C,stroke_width=3),Line(ORIGIN,OUT*.85,color=P,stroke_width=3))
 return g
TEMPLATE=None
def body(R,center):
 global TEMPLATE
 if TEMPLATE is None:TEMPLATE=gripper()
 g=TEMPLATE.copy()
 for m in g.family_members_with_points():
  m.points=1.42*m.points@R.T+center
 return g
def axes(center):
 return VGroup(*[Line(center-1.6*e,center+1.6*e,color=c,stroke_width=2,stroke_opacity=.5) for e,c in zip([RIGHT,UP,OUT],[C,A,P])])
class Base(ThreeDScene):
 def start(self,title,sub):
  self.set_camera_orientation(phi=65*DEGREES,theta=-75*DEGREES,zoom=1.0)
  self.head=VGroup(tx("INTELLECTA  ·  ROBÓTICA II",7.1,29,C),tx(title,5.95,59),tx(sub,5.05,34,M))
  self.add_fixed_in_frame_mobjects(self.head)
 def line(self,text,y=-4.7,color=W):
  t=tx(text,y,41,color);self.add_fixed_in_frame_mobjects(t);return t
 def swap_caption(self,t,s,color=W):
  n=tx(s,t.get_center()[1],41,color);self.add_fixed_in_frame_mobjects(n);self.remove(n);self.play(ReplacementTransform(t,n),run_time=.5);self.add_fixed_in_frame_mobjects(n);return n
 def spin(self,old,center,func,duration):
  original=gripper()
  self.play(UpdateFromAlphaFunc(old,lambda g,a:g.become(body(func(a),center))),run_time=duration,rate_func=linear)
class EP154(Base):
 def construct(self):
  self.start("Dos giros, dos resultados","¿Por qué el orden cambia la orientación?")
  l=np.array([-2.15,-.4,0]);r=np.array([2.15,-.4,0])
  self.add(axes(l),axes(r));a=body(np.eye(3),l);b=body(np.eye(3),r);self.add(a,b)
  t=self.line("A: Z → X         B: X → Z")
  self.line("x = cian      y = ámbar      z = rosa",3.95,M)
  self.play(UpdateFromAlphaFunc(a,lambda g,t:g.become(body(Rz(t*pi/2),l))),UpdateFromAlphaFunc(b,lambda g,t:g.become(body(Rx(t*pi/2),r))),run_time=4)
  self.play(UpdateFromAlphaFunc(a,lambda g,t:g.become(body(Rx(t*pi/2)@Rz(pi/2),l))),UpdateFromAlphaFunc(b,lambda g,t:g.become(body(Rz(t*pi/2)@Rx(pi/2),r))),run_time=4)
  t=self.swap_caption(t,"A: y → −x        B: y → z",C);self.wait(3)
  m=self.line("A = Rx Rz      B = Rz Rx",-5.5,A);self.wait(3)
  self.remove(m);t=self.swap_caption(t,"El factor derecho actúa primero.");self.wait(3)
  self.begin_ambient_camera_rotation(rate=.055);self.wait(5);self.stop_ambient_camera_rotation()
  self.line("A ≠ B: ambas son rotaciones válidas",-5.5,A);self.wait(4)
  # Target axes at the same centers, for exact orientation alignment.
  def goal(c):
   R=Rz(pi/2)@Rx(pi/2)
   return VGroup(*[DashedLine(c,c+2.1*R[:,i],color="#BDF7A9",stroke_width=4,dash_length=.18) for i in range(3)])
  targets=VGroup(goal(l),goal(r));self.play(Create(targets),run_time=2)
  t=self.swap_caption(t,"Objetivo: orientación B",C)
  self.wait(4)
  self.line("La marca amarilla debe apuntar a +Z",-6.4,M);self.wait(4)
class EP155(Base):
 def construct(self):
  self.start("¡Los ángulos cambian!","¿Por qué la pinza sigue inmóvil?")
  o=np.array([0,-.25,0]);self.add(axes(o));g=body(Ry(pi/2),o);self.add(g)
  t=ValueTracker(0)
  read=tx("Yaw y Roll: 0° → 60°",-4.4,42,C)
  # Both bars share exactly the same value; keep their fixed-frame mobjects
  # unchanged while resizing geometry (no regenerated Text glyphs).
  bases=VGroup(Line([-3,-3.37,0],[0,-3.37,0],color=M,stroke_width=2),Line([.1,-3.37,0],[3.1,-3.37,0],color=M,stroke_width=2))
  self.add_fixed_in_frame_mobjects(bases)
  bars=VGroup(Rectangle(width=.02,height=.13,stroke_width=0,fill_color=C,fill_opacity=1).move_to([-2.99,-3.37,0]),Rectangle(width=.02,height=.13,stroke_width=0,fill_color=A,fill_opacity=1).move_to([.11,-3.37,0]))
  self.add_fixed_in_frame_mobjects(bars)
  for bar,x in zip(bars,[-3,.1]):
   bar.add_updater(lambda m,x=x:(m.stretch_to_fit_width(max(.02,t.get_value()/20)),m.move_to([x+max(.02,t.get_value()/20)/2,-3.37,0])))
  self.add_fixed_in_frame_mobjects(read)
  g.add_updater(lambda m:m.become(body(Rz(t.get_value()*DEGREES)@Ry(pi/2)@Rx(t.get_value()*DEGREES),o)))
  lab=self.line("Pitch = 90°",-5.25,A)
  self.line("ψ = yaw    θ = pitch    φ = roll",3.95,M)
  self.play(t.animate.set_value(60),run_time=8,rate_func=linear);self.wait(3);g.clear_updaters()
  eq=self.line("R = Rz(ψ) Ry(θ) Rx(φ)",-6.1,W);self.wait(5)
  self.play(t.animate.set_value(0),run_time=2)
  self.play(UpdateFromAlphaFunc(g,lambda m,a:m.become(body(Ry((1-a)*pi/2),o))),run_time=3)
  lab=self.swap_caption(lab,"Pitch = 0°",A)
  g.add_updater(lambda m:m.become(body(Rz(t.get_value()*DEGREES)@Rx(t.get_value()*DEGREES),o)))
  self.play(t.animate.set_value(60),run_time=8,rate_func=linear);g.clear_updaters();self.wait(3)
  self.remove(eq,lab,read,bars,bases);self.line("Singularidad de coordenadas Euler",-4.8,C);self.line("No es una avería mecánica",-5.7,A);self.wait(6)
class EP156(Base):
 def construct(self):
  self.start("Cuatro números para girar","Cuaterniones unitarios")
  o=np.array([0,-.25,0]);self.add(axes(o));g=body(np.eye(3),o);self.add(g)
  t=self.line("q = (cos(α/2), n sen(α/2))",-4.5,C)
  self.line("n unitario  ·  α ángulo de giro",3.95,M)
  self.spin(g,o,lambda u:Rx(u*pi/2),5)
  m=self.line("v' = parte vectorial de q(0,v)q*",-5.4,A);self.wait(6)
  self.remove(m);self.spin(g,o,lambda u:Rx((1-u)*pi/2),2)
  self.spin(g,o,lambda u:Rz(u*pi/2),4);self.spin(g,o,lambda u:Rx(u*pi/2)@Rz(pi/2),4)
  t=self.swap_caption(t,"qxqz = (0,5; 0,5; −0,5; 0,5)",C);self.wait(4)
  self.spin(g,o,lambda u:Rx((1-u)*pi/2)@Rz(pi/2),2);self.spin(g,o,lambda u:Rz((1-u)*pi/2),2)
  self.spin(g,o,lambda u:Rx(u*pi/2),4);self.spin(g,o,lambda u:Rz(u*pi/2)@Rx(pi/2),4)
  t=self.swap_caption(t,"qzqx = (0,5; 0,5; 0,5; 0,5)",A);self.wait(4)
  self.line("q y −q representan la misma rotación",-5.5,C);self.wait(7)
