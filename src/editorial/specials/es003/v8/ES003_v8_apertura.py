"""Cinematic 3D visual metaphor; same v6 toy probabilities, prompt relabeled following user approval. No audio."""
from manim import *
from toy_llm_v7 import D,TOKENS
from timing_v8 import NarrativeTiming
import numpy as np
config.frame_width=9;config.frame_height=16;config.pixel_width=720;config.pixel_height=1280;config.frame_rate=24
BG='#07131F';CY='#39EFF5';AM='#FFC75B';MI='#65F0B6';WH='#F7FCFF';SO='#A8C5D4';BL='#4389FF';MAG='#F187BF';DARK='#152939'
config.background_color=BG
P=D['probs'];assert abs(P.sum()-1)<1e-12 and np.argmax(P)==4 and np.searchsorted(P.cumsum(),.85)==5

def text(s,size,c=WH,bold=True,x=0,y=0,w=8.4):
 t=Text(s,font='DejaVu Sans',font_size=size,color=c,weight='BOLD' if bold else 'NORMAL')
 if t.width>w:t.scale_to_fit_width(w)
 return t.move_to([x,y,0])
def ring(center,r,col,width=2.2,ang=0,opacity=1):
 return Circle(radius=r,color=col,stroke_width=width,stroke_opacity=opacity).rotate(PI/2,axis=RIGHT).rotate(ang,axis=UP).move_to(center)
def glow_ring(center,r,col):
 return VGroup(*[ring(center,r,col,w,opacity=o) for w,o in [(15,.08),(8,.14),(3.1,.88)]])
def glow_path(path,c):
 return VGroup(*[path.copy().set_stroke(c,w,opacity=o) for w,o in [(22,.06),(12,.13),(5,.5),(1.8,1)]])
def ball(center,r,c):
 # Solid shaded spheres + translucent outer shell; physically a visual packet, not vector dimension.
 return VGroup(Sphere(center=center,radius=r,resolution=(9,16) if r>.5 else (5,9),fill_color=c,checkerboard_colors=[c,c],fill_opacity=.95,stroke_width=.15,stroke_opacity=.18),Circle(radius=r*1.19,color=c,stroke_width=10,stroke_opacity=.12).move_to(center))
def acc_arc(center,start,angle,r,c,sw=11):
 return Arc(radius=r,start_angle=start,angle=angle,color=c,stroke_width=sw,stroke_opacity=.98).move_arc_center_to(center)
class ES003v8Apertura(NarrativeTiming,ThreeDScene):
 def fixed(self,*mobs): self.add_fixed_in_frame_mobjects(*mobs)
 def orient(self,*mobs): self.add_fixed_orientation_mobjects(*mobs)
 def construct(self):
  self.set_camera_orientation(phi=30*DEGREES,theta=-90*DEGREES,zoom=1.00)
  try:self.renderer.camera.light_source.move_to([-5,-3,6])
  except Exception:pass
  rng=np.random.default_rng(20261231)
  # Sparse points in depth + radial backplane strokes, deliberately schematic data-space.
  stars=VGroup(*[Dot(point=[float(rng.uniform(-4.8,4.8)),float(rng.uniform(-8.2,8.2)),float(rng.uniform(-3.9,-1.9))],radius=float(rng.uniform(.010,.024)),color=CY if i%3==0 else BL).set_opacity(float(rng.uniform(.12,.48))) for i in range(46)])
  self.add(stars)
  core=np.array([0.,.60,0.]); left=np.array([-2.60,-3.70,.2]);right=np.array([2.60,-3.70,.2]);
  # Faint perspective scaffold: initial composition has a complete question, including empty destinations.
  grid=VGroup(*[Line([x,-7.3,-2.3],[x,7.3,-2.3],stroke_color=BL,stroke_width=.65,stroke_opacity=.11) for x in np.linspace(-4.2,4.2,7)],*[Line([-4.3,y,-2.3],[4.3,y,-2.3],stroke_color=BL,stroke_width=.65,stroke_opacity=.10) for y in np.linspace(-7,7,9)]);self.add(grid)
  pathL=CubicBezier(core,core+[-1.9,-.2,1.25],left+[.8,1.95,1.75],left);pathR=CubicBezier(core,core+[1.9,-.2,1.25],right+[-.8,1.95,1.75],right)
  dimrails=VGroup(pathL.copy().set_stroke(AM,2,opacity=.19),pathR.copy().set_stroke(MI,2,opacity=.19));self.add(dimrails)
  ghostL=VGroup(Circle(radius=1.0,color=AM,stroke_width=2.4,stroke_opacity=.28).move_to(left),Circle(radius=1.18,color=AM,stroke_width=1.2,stroke_opacity=.21).move_to(left));ghostR=VGroup(Circle(radius=1.0,color=MI,stroke_width=2.4,stroke_opacity=.28).move_to(right),Circle(radius=1.18,color=MI,stroke_width=1.2,stroke_opacity=.21).move_to(right));self.add(ghostL,ghostR)
  q1=text('?',60,AM,True).move_to(left+[0,0,.2]).set_opacity(.40);q2=text('?',60,MI,True).move_to(right+[0,0,.2]).set_opacity(.40);self.orient(q1,q2)
  # Multiple ring planes give unmistakable depth; entrance line angles away from camera.
  tunnel=VGroup(*[glow_ring(np.array([0.,yy,-.38]),r,CY) for yy,r in [(5.85,1.83),(5.10,1.92),(4.35,1.99),(3.57,2.04),(2.78,2.10),(1.99,2.15)]])
  self.add(tunnel)
  # Reactor core, smooth 3D toroidal rings and internal neural-like nodes.
  shell=Sphere(center=core,radius=1.98,resolution=(8,16),fill_color=CY,checkerboard_colors=[CY,CY],fill_opacity=.15,stroke_color=CY,stroke_width=.45,stroke_opacity=.35);inner=ball(core, .45, CY)
  orbits=VGroup()
  for axis,angle,col,r in [(RIGHT,.28,CY,2.09),(UP,1.12,BL,2.23),(np.array([1.,1.,0.]),1.37,CY,2.17)]:
   arc=Circle(radius=r,color=col,stroke_width=3.4,stroke_opacity=.72).rotate(angle,axis=axis).move_to(core);orbits.add(arc)
   arc2=Arc(radius=r,start_angle=.2,angle=1.4,color=WH,stroke_width=5,stroke_opacity=.85).rotate(angle,axis=axis).move_arc_center_to(core);orbits.add(arc2)
  nodes=VGroup();
  for j in range(16):
   ang=j*TAU/16; xyz=core+np.array([1.38*np.cos(ang),.72*np.sin(ang),.95*np.sin(ang*2)]);nodes.add(Dot(xyz,radius=.062,color=CY if j%3 else WH))
  net=VGroup(*[Line(nodes[i].get_center(),nodes[(i+5)%16].get_center(),stroke_width=.8,color=CY).set_opacity(.32) for i in range(16)])
  self.add(shell,inner,orbits,net,nodes)
  # Minimal top title. Physical tokens are the same exact compact toy tokens.
  brand=text('INTELLECTA  /  ES003',22,CY,True,x=-2.42,y=7.38); toy=text('TOY · ESQUEMA 3D',21,SO,True,x=2.63,y=7.38);top=text('¿Por qué responde distinto?',43,WH,True,y=6.57);prompt=text('¿Tomamos café?',54,WH,True,y=5.47)
  self.fixed(brand,toy,top,prompt)
  packets=[];labels=[];paths=[];colors=[BL,MAG,CY,SO]; fragments=['¿','Tomamos','café','?']
  for i in range(4):
   start=np.array([(-1.20+.80*i),5.2-.25*(i%2),-.15]);end=core+np.array([.20*np.cos(i*PI/2),.16,.18*np.sin(i*PI/2)])
   b=ball(start,.29,colors[i]);lab=text(fragments[i],22,WH,True,w=1.05).move_to(start+np.array([0,0,.42]));packets.append(b);labels.append(lab);paths.append((start,end))
  self.add(*packets)
  # Fall through tunnel simultaneously, visual follows same input into common core.
  move=[]
  for b,l,(a,z) in zip(packets,labels,paths): move.append(b.animate.move_to(z))
  self.move_camera(phi=35*DEGREES,theta=-84*DEGREES,zoom=1.00,added_anims=move+[Rotate(orbits,angle=.85,axis=np.array([.17,1,.3]),about_point=core),Rotate(nodes,angle=.42,axis=OUT,about_point=core)],run_time=1.65,rate_func=smooth)
  self.remove(*packets,*labels);shock=Circle(radius=.48,color=CY,stroke_width=6,stroke_opacity=.9).move_to(core);self.add(shock);self.play(Flash(inner[0],color=CY,flash_radius=1.14,num_lines=16),inner.animate.scale(1.55),shock.animate.scale(4.0).set_opacity(0),run_time=.35);self.remove(shock)
  # Two divergent choices driven by one machine. Continuous 3D beams.
  beamL=glow_path(pathL,AM);beamR=glow_path(pathR,MI)
  self.play(Create(beamL),Create(beamR),run_time=.65)
  dL=ball(core,.28,AM);dR=ball(core,.28,MI);self.add(dL,dR)
  self.move_camera(phi=30*DEGREES,theta=-90*DEGREES,zoom=1.0,added_anims=[MoveAlongPath(dL,pathL),MoveAlongPath(dR,pathR),Rotate(orbits,angle=.55,axis=UP,about_point=core)],run_time=.85,rate_func=linear)
  # Endpoints become tangible decision objects. Same source, different rule.
  outL=ball(left,.97,AM);outR=ball(right,.97,MI);self.remove(dL,dR,ghostL,ghostR,q1,q2);self.add(outL,outR)
  labL=text('SÍ',76,BG,True,w=2.1).move_to(left+[0,-.10,1.08]);labR=text('NO',76,BG,True,w=2.1).move_to(right+[0,-.10,1.08]);self.orient(labL,labR)
  lbls=[text('MÁXIMO',32,AM,True,x=-2.63,y=-4.95),text('MUESTREO',32,MI,True,x=2.57,y=-4.95)]
  self.fixed(*lbls);self.play(Flash(outL[0],color=AM,flash_radius=1.18,num_lines=16),Flash(outR[0],color=MI,flash_radius=1.18,num_lines=16),run_time=.40)
  # Shared distribution is one ring around core, with *actual* arc proportions. Face-on plane follows camera at final.
  rest=float(P[:4].sum());a=float(P[4]);b=float(P[5]);colors2=[SO,AM,MI];probs=[rest,a,b]; acc=PI/2;seg=[]
  # circle lies in x-y plane, tilted 30° about x to face camera.
  for q,c in zip(probs,colors2):
   curve=acc_arc(core,acc,-TAU*q,2.37,c,12);curve.rotate(30*DEGREES,axis=RIGHT,about_point=core);seg.append(curve);acc-=TAU*q
  self.play(*[Create(x) for x in seg],Rotate(orbits,angle=.45,axis=OUT,about_point=core),run_time=.65)
  mid=text('MISMA DISTRIBUCIÓN',29,WH,True,y=-2.04).set_stroke(BG,width=4,background=True);self.fixed(mid)
  p1=text(f'{100*a:.1f}%'.replace('.',','),51,AM,True,x=-2.62,y=-5.88);p2=text(f'{100*b:.1f}%'.replace('.',','),51,MI,True,x=2.62,y=-5.88);other=text(f'Otros {100*rest:.0f}%',26,SO,True,y=-2.69).set_stroke(BG,width=3,background=True)
  self.fixed(p1,p2,other);self.play(Flash(seg[1],color=AM,flash_radius=.8,num_lines=10),run_time=.32)
  # Dramatic question closes the *opening*, not entire episode. No additional arbitrary output.
  nxt=text('¿Cómo salió NO\nsi SÍ era más probable?',45,WH,True,y=6.20);self.fixed(nxt);nxt.set_opacity(0)
  self.play(FadeOut(top),FadeOut(prompt),run_time=.18);self.play(nxt.animate.set_opacity(1),run_time=.25)
  self.play(Rotate(orbits,angle=.75,axis=np.array([.2,1,.3]),about_point=core),Rotate(nodes,angle=.82,axis=OUT,about_point=core),run_time=1.05,rate_func=linear)
  self.play(Rotate(orbits,angle=.68,axis=UP,about_point=core),Rotate(nodes,angle=.40,axis=OUT,about_point=core),run_time=1.65,rate_func=linear)
  self.wait(.55)
  # Rewind metaphor: follow exactly the same machine/input, explicitly not autoregressive output feedback yet.
  rewind=text('VOLVAMOS AL MISMO TEXTO',34,WH,True,y=6.20);self.fixed(rewind);rewind.set_opacity(0)
  self.play(FadeOut(nxt),rewind.animate.set_opacity(1),*[FadeOut(q) for q in lbls],FadeOut(p1),FadeOut(p2),run_time=.35)
  a=glow_path(pathL.copy().reverse_direction(),AM);b=glow_path(pathR.copy().reverse_direction(),MI)
  d=ball(left,.22,AM);e=ball(right,.22,MI);self.add(d,e)
  self.move_camera(phi=25*DEGREES,theta=-90*DEGREES,zoom=1.0,added_anims=[MoveAlongPath(d,pathL.copy().reverse_direction()),MoveAlongPath(e,pathR.copy().reverse_direction()),Rotate(orbits,.65,axis=UP,about_point=core)],run_time=1.15,rate_func=smooth);self.remove(d,e)
  self.play(FadeOut(outL),FadeOut(outR),FadeOut(labL),FadeOut(labR),FadeOut(other),FadeOut(mid),*[FadeOut(q) for q in seg],run_time=.50)
  question=text('¿Tomamos café?',48,WH,True,y=5.32);toy2=text('PESOS FICTICIOS · EJEMPLO ÚNICO',28,CY,True,y=-3.93);self.fixed(question,toy2)
  self.play(Rotate(orbits,.8,axis=np.array([.3,1,.2]),about_point=core),Rotate(nodes,.5,axis=OUT,about_point=core),run_time=1.20,rate_func=linear)
