from manim import *
import numpy as np
import math
from pathlib import Path
import json

config.background_color="#020611"
config.frame_width=9;config.frame_height=16
INK="#F5F8FF"; OCEAN="#1476D1"; CYAN="#52E9FF"; AMBER="#FFAA74"; CORAL="#FF775C"; DARK="#030817"; DIM="#8BA7CD"

def text(s,y,size=52,c=INK,w=8.04):
    q=Text(s,font="DejaVu Sans",weight=BOLD,font_size=size,color=c)
    if q.width>w:q.scale_to_fit_width(w)
    return q.move_to([0,y,0])

def softspot(p,r,c):
    return VGroup(*[Sphere(radius=r*k,resolution=(6,12),fill_color=c,checkerboard_colors=[c,c],fill_opacity=o,stroke_width=0).move_to(p)
                     for k,o in [(2.15,.07),(1.5,.16),(1.0,1)]])
def planet(r,kind,p):
    # Hand-colored native spherical mesh. Continental patterns are illustrative, not maps.
    s=Sphere(radius=r,resolution=(22,42),fill_opacity=1,stroke_width=0)
    for v in s.submobjects:
        x,y,z=v.get_center()/r
        lon=math.atan2(y,x);lat=math.asin(np.clip(z,-1,1))
        if kind=="earth":
            def ellipse(l0,b0,sx,sy):
                dx=(lon-l0+math.pi)%(2*math.pi)-math.pi
                return (dx/sx)**2+((lat-b0)/sy)**2
            n=.20*math.sin(11*lon+7*lat)+.13*math.cos(17*lat-5*lon)
            land=min(ellipse(-1.72,.62,.74,.62),ellipse(-1.25,-.36,.39,.77),
                     ellipse(.37,.11,.56,.74),ellipse(.79,.63,1.23,.42),ellipse(2.36,-.4,.36,.31))+n<1
            pol=abs(lat)>1.18+.12*math.sin(7*lon)
            f=.5+.5*math.sin(5*lon-8*lat)*math.cos(10*lat+6*lon)
            color=interpolate_color(ManimColor("#205C88" if land else "#06498D"),ManimColor("#37B6B0" if land else "#248DF0"),f)
            if pol:color=ManimColor("#B8DBEA")
        else:
            f=.5+.5*math.sin(6*lon+3*lat)*math.cos(9*lat+2*lon)
            color=interpolate_color(ManimColor("#8B382C"),ManimColor("#F58D61"),f)
            if abs(lat)>1.32:color=ManimColor("#E8C0B0")
        v.set_fill(color,opacity=1)
    s.shift(p)
    return s

def xyzring(r,center,col,opacity=.45,sw=2):
    # Ring plane normal along local +x, used as pulse wavefront diagram.
    return VMobject(stroke_color=col,stroke_opacity=opacity,stroke_width=sw).set_points_smoothly(
      [center+np.array([0,r*math.cos(t),r*math.sin(t)]) for t in np.linspace(0,TAU,65)])
def dish(p):
    # Parabolic dish opening in +x direction, surface parameterization.
    bowl=Surface(lambda u,v:p+np.array([.54*u*u,.64*u*math.cos(v),.64*u*math.sin(v)]),
      u_range=[0,1],v_range=[0,TAU],resolution=(7,26),fill_color="#C7D5EA",
      checkerboard_colors=["#C7D5EA","#B7CBE1"],fill_opacity=1,stroke_color="#587690",stroke_width=.3)
    rim=xyzring(.65,p+np.array([.54,0,0]),CYAN,1,3)
    mast=Line(p+np.array([-.61,0,0]),p,color="#B8D5E6",stroke_width=9)
    rod=Line(p,p+np.array([.92,0,0]),color=INK,stroke_width=3)
    feed=Sphere(radius=.09,resolution=(6,10),fill_color=CYAN,checkerboard_colors=[CYAN,CYAN],fill_opacity=1,stroke_width=0).move_to(p+np.array([.92,0,0]))
    return VGroup(bowl,rim,mast,rod,feed)

def streak(a,b,color,opacity=1):
    # Multi-width glow around path: stylized beam code-native vector curves.
    return VGroup(*[Line(a,b,color=color,stroke_width=sw,stroke_opacity=op*opacity) for sw,op in [(24,.045),(15,.10),(8,.22),(3.2,.95)]])

class MarteCinematic(ThreeDScene):
    def fix(self,*m):
       self.add_fixed_in_frame_mobjects(*m)
       # Cairo caches the pixel matrix at the initial camera frame center.
       # Constant screen-anchor compensation keeps overlays safe through translation.
       for q in m:q.shift(np.array([-1.21,0.,0.]))
       return m[0]if len(m)==1 else m
    def reveal(self,m,rt=.24):
       self.fix(m);m.set_opacity(0)
       self.play(m.animate.set_opacity(1),run_time=rt);return m
    def drop(self,m):
       m.clear_updaters();self.remove(m);self.remove_fixed_in_frame_mobjects(m)
    def construct(self):
       rng=np.random.default_rng(501)
       # Deep-space stars, intentionally faint. Different layers for visual depth.
       star_coords=rng.uniform([-6,-10,-2.8],[6,10,2.8],size=(82,3))
       stars=VGroup(*[Dot(np.array([x,y,0]),radius=rng.uniform(.009,.029),color=INK).set_opacity(rng.uniform(.12,.46))for x,y,z in star_coords])
       self.fix(stars)
       logo=self.fix(text("INTELLECTA   /   ES001",7.45,27,DIM))
       caveat=self.fix(text("MODELO ESQUEMÁTICO • TIEMPO COMPRIMIDO",-7.33,23,DIM))
       E=np.array([-3.7,0,0]);M=np.array([4.3,0,.64]);re=2.22;rm=1.47
       earth=planet(re,"earth",E);mars=planet(rm,"mars",M)
       # A soft outer atmosphere, thin and translucent, not actual physical boundary.
       halo=Sphere(radius=re*1.035,resolution=(16,32),fill_color=CYAN,checkerboard_colors=[CYAN,CYAN],fill_opacity=.055,stroke_width=0).move_to(E)
       # Facing antennas. Dish is on near equator of Earth, and a simple beacon on Mars.
       A=E+np.array([re+.10,0,0]);B=M+np.array([-rm-.10,0,0])
       ant=dish(A);feed=A+np.array([.92,0,0])
       beacon=Sphere(radius=.10,resolution=(6,10),fill_color=CORAL,checkerboard_colors=[CORAL,CORAL],fill_opacity=1,stroke_width=0).move_to(B)
       self.add(earth,halo,mars,ant,beacon)
       self.set_camera_orientation(phi=68*DEGREES,theta=-93*DEGREES,zoom=2.08,frame_center=A+np.array([.17,0,.0]))
       opening=self.fix(text("TOCÁS ENVIAR.",5.84,68,INK))
       sub=self.fix(text("¿Cuánto tardará en volver?",4.87,34,CYAN))
       # Pulse emitted by antenna. First instant already shows the giant horizon.
       glowing=softspot(feed,.115,CYAN); self.add(glowing)
       rings=VGroup(*[xyzring(.15+i*.14,feed+np.array([i*.16,0,0]),CYAN,.78/(i+1),3.2)for i in range(3)])
       self.add(rings)
       self.move_camera(phi=60*DEGREES,theta=-77*DEGREES,frame_center=A+np.array([.05,0,.08]),zoom=1.86,
          run_time=1.00,added_anims=[rings.animate.scale(2.1).set_opacity(0),glowing.animate.scale(1.26)],rate_func=smooth)
       self.remove(rings);self.drop(opening);self.drop(sub)
       # Continuous outward pulse flight, tracking camera zooming out through arc.
       t=ValueTracker(0)
       route=lambda z:feed+(B-feed)*z + np.array([0,-.34*math.sin(PI*z),.10*math.sin(PI*z)])
       glowing.add_updater(lambda g:g.move_to(route(t.get_value())))
       trail=always_redraw(lambda:streak(route(max(0,t.get_value()-.25)),route(t.get_value()),CYAN))
       path=Line(feed,B,color=CYAN,stroke_opacity=.24,stroke_width=2)
       self.add(path,trail)
       self.move_camera(phi=55*DEGREES,theta=-81*DEGREES,frame_center=(E+M)*.5,zoom=.79,
          run_time=1.30,added_anims=[t.animate.set_value(.48)],rate_func=smooth)
       self.move_camera(phi=64*DEGREES,theta=-99*DEGREES,frame_center=M+np.array([-.15,0,.0]),zoom=1.67,
          run_time=1.12,added_anims=[t.animate.set_value(1.0)],rate_func=smooth)
       glowing.clear_updaters();self.remove(trail,glowing,path)
       # Receiver impact and 18 min first payoff. Wave rings expand visibly.
       impact=VGroup(*[xyzring(.18+i*.11,B,CORAL,.85/(i+1),4.0)for i in range(3)])
       self.add(impact);self.play(impact.animate.scale(5.8).set_opacity(0),run_time=.3)
       self.remove(impact)
       first=self.reveal(text("18 MIN",5.25,100,AMBER),.20)
       one=self.reveal(text("solo para llegar",4.20,38,INK),.20)
       # A real reverse flight. Move camera backward, accelerate, then return to Earth.
       self.drop(first);self.drop(one)
       tt=ValueTracker(0);rev=lambda z:B+(feed-B)*z+np.array([0,.48*math.sin(PI*z),-.13*math.sin(PI*z)])
       q=softspot(B,.16,CORAL);q.add_updater(lambda o:o.move_to(rev(tt.get_value())))
       trace=always_redraw(lambda:streak(rev(max(0,tt.get_value()-.27)),rev(tt.get_value()),CORAL))
       self.add(trace,q)
       self.move_camera(phi=60*DEGREES,theta=-104*DEGREES,frame_center=(E+M)*.5,zoom=.77,
            run_time=1.20,added_anims=[tt.animate.set_value(.48)],rate_func=smooth)
       self.move_camera(phi=68*DEGREES,theta=-86*DEGREES,frame_center=A+np.array([-.24,0,.05]),zoom=1.78,
            run_time=1.05,added_anims=[tt.animate.set_value(1)],rate_func=smooth)
       q.clear_updaters();self.remove(trace,q)
       r=VGroup(*[xyzring(.15+i*.15,feed,CYAN,.75/(i+1),4)for i in range(3)])
       self.add(r);self.play(r.animate.scale(5).set_opacity(0),run_time=.3);self.remove(r)
       # Punchline above cinematic two worlds. Keep words in safe area.
       link=streak(feed,B,AMBER,.37);self.add(link)
       self.move_camera(phi=66*DEGREES,theta=-91*DEGREES,frame_center=(E+M)*.5,zoom=.79,
         run_time=.75,rate_func=rush_from)
       punch=text("36 MIN",4.82,149,INK);self.fix(punch);punch.scale(.48).set_opacity(0)
       self.play(punch.animate.scale(1/.48).set_opacity(1),run_time=.30,rate_func=rush_from)
       tag=self.reveal(text("POR UNA IDA Y VUELTA",3.36,39,AMBER),.24)
       end=self.reveal(text("¿TCP/IP en Marte?",-3.55,58,CYAN),.30)
       foot=self.reveal(text("Ejemplo ideal: 18 min por tramo",-5.12,32,DIM),.25)
       self.move_camera(phi=62*DEGREES,theta=-81*DEGREES,frame_center=(E+M)*.5,zoom=.83,run_time=.78,rate_func=smooth)
       self.wait(.20)
       Path("ES001_hook_duration.json").write_text(json.dumps({"timeline_s":self.time,"outbound_min":18,"rtt_min":36,"illustration":"No a escala, duración de vuelo comprimida, mismo modelo de RTT ideal que episodio."}))
