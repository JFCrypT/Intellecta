from manim import *
import numpy as np,json
from pathlib import Path
config.background_color="#071A28";config.frame_width=9;config.frame_height=16
BG="#071A28";C="#35E4DE";A="#FFC66D";W="#F5F8FA";M="#9EB2C4";D="#294455";G="#85DE91";E="#FF7D89"
def txt(s,size=38,col=W,maxw=8.1):
 m=Text(s,font="DejaVu Sans",font_size=size,color=col)
 if m.width>maxw:m.scale_to_fit_width(maxw)
 return m
def Lb(s,x,y,size=38,col=W,maxw=8.1):return txt(s,size,col,maxw).move_to([x,y,0])
def line(s,y,size=38,col=W,maxw=8.1):return Lb(s,0,y,size,col,maxw)
def title(s,t):return VGroup(line(s,5.90,49),line(t,5.01,33,M))
def box(s,t,x,y,w=7.45,h=1.3,col=C):
 r=RoundedRectangle(width=w,height=h,corner_radius=.15,stroke_color=col,stroke_width=2,fill_color=D,fill_opacity=.42).move_to([x,y,0])
 return VGroup(r,Lb(s,x,y+.23,31,col,w-.3),Lb(t,x,y-.25,30,W,w-.3))
def graph(xr,yr,cx=0,cy=.7,w=6.9,h=4.6,xt=None,yt=None,xlabel='t (s)',ylabel=''):
 x0=cx-w/2;y0=cy-h/2;p=lambda x,y:np.array([x0+w*(x-xr[0])/(xr[1]-xr[0]),y0+h*(y-yr[0])/(yr[1]-yr[0]),0])
 g=VGroup(Line(p(xr[0],yr[0]),p(xr[1],yr[0]),color=M,stroke_width=2),Line(p(xr[0],yr[0]),p(xr[0],yr[1]),color=M,stroke_width=2))
 if xt is None:xt=np.linspace(*xr,5)
 if yt is None:yt=np.linspace(*yr,5)
 for x in xt:g.add(DashedLine(p(x,yr[0]),p(x,yr[1]),color=D,stroke_width=1.3),Lb(f'{x:g}',p(x,yr[0])[0],y0-.25,23,M))
 for y in yt:
  if y!=yr[0]:g.add(Line(p(xr[0],y),p(xr[1],y),color=D,stroke_width=1.3),Lb(f'{y:g}',x0-.30,p(xr[0],y)[1],23,M))
 if ylabel:g.add(Lb(ylabel,x0+.45,y0+h+.34,26,M))
 if xlabel:g.add(Lb(xlabel,x0+w-.4,y0-.62,25,M))
 return g,p
def curve(x,y,p,col=C,sw=4):return VMobject(color=col,stroke_width=sw).set_points_as_corners([p(a,b) for a,b in zip(x,y)])
class Base(Scene):
 ep="";section="INGENIERÍA Y SISTEMAS";sub=""
 def start(self):
  self.h=VGroup(line("INTELLECTA / "+self.section,7.45,26,C),line(self.ep+" · "+self.sub,7.0,30,M),Line([-4.05,6.65,0],[4.05,6.65,0],color=D,stroke_width=2))
  self.f=line("CONOCIMIENTO EN MOVIMIENTO",-7.43,22,M);self.add(self.h,self.f);self.boundaries=[]
 def cut(self,*m):
  self.boundaries.append(round(self.time,4));self.remove(*[a for a in list(self.mobjects) if a is not self.h and a is not self.f])
  if len(self.boundaries)==1:self.add(*m)
  else:self.play(FadeIn(VGroup(*m),shift=UP*.10),run_time=.35)
 def close(self):
  self.boundaries.append(round(self.time,4));Path(f'{self.ep}_boundaries.json').write_text(json.dumps(self.boundaries))
