from common import *
BLUE="#74A9D7";SI="#167C89";INS="#DFE4D4";METAL="#82A5C1";GATE="#C28C45";RESIST="#8880CC"; SUB="#23505E"
def rect(w,h,x,y,col=C,fill=D,op=1,sw=2):
 return Rectangle(width=w,height=h,color=col,fill_color=fill,fill_opacity=op,stroke_width=sw).move_to([x,y,0])
def prism(dx,dy,dz,x,y,z,color,opacity=1):
 return Prism(dimensions=[dx,dy,dz],fill_color=color,fill_opacity=opacity,stroke_color=color,stroke_width=.8).move_to([x,y,z])
class FixedBase(ThreeDScene):
 ep="";sub=""
 def start(self):
  self.set_camera_orientation(phi=58*DEGREES,theta=-55*DEGREES,zoom=.94)
  self.h=VGroup(line("INTELLECTA / SEMICONDUCTORES",7.45,26,C),line(self.ep+" · "+self.sub,7.0,30,M),Line([-4.05,6.65,0],[4.05,6.65,0],color=D,stroke_width=2))
  self.f=line("CONOCIMIENTO EN MOVIMIENTO",-7.43,22,M);self.fixed(self.h,self.f);self.boundaries=[]
 def fixed(self,*m):
  for x in m:self.add_fixed_in_frame_mobjects(x)
 def cut(self,*m):
  self.boundaries.append(round(self.time,4))
  for o in [a for a in list(self.mobjects) if a is not self.h and a is not self.f]:
   self.remove_fixed_in_frame_mobjects(o);self.remove(o)
  self.fixed(*m)
 def show(self,*m,run=.5):
  self.fixed(*m);self.play(*[FadeIn(x) for x in m],run_time=run)
 def close(self):
  self.boundaries.append(round(self.time,4));Path(f'{self.ep}_boundaries.json').write_text(json.dumps(self.boundaries))
