from manim import *
from model import *
from itertools import combinations
import numpy as np, math
config.frame_width=9
config.frame_height=16
BG='#041018';CY='#22E7EA';CY2='#63F4F7';A='#FFBC53';WH='#F4FFFF';MU='#A1C0CC';DIM='#266779'

def txt(s,size,color=WH,maxw=8.2):
    t=Text(s,font='DejaVu Sans',font_size=size,color=color,weight='BOLD')
    if t.width>maxw:t.scale_to_fit_width(maxw)
    return t
def lab(s,y,size,color=WH):
    return txt(s,size,color).move_to([0,y,0])

def node(p,c=CY):
    # Native 3D low-poly spheres with depth, actual spatial positions and perspective.
    n=Dot3D(p,radius=.26,color=c,resolution=(6,12))
    n.set_stroke(c,width=.25,opacity=.38)
    return n

class ES002PilotV5(ThreeDScene):
    def construct(self):
        self.camera.background_color=BG
        self.set_camera_orientation(phi=70*DEGREES,theta=-65*DEGREES,zoom=1.08)
        # Real XYZ: staggered rings of 8,7,8 nodes. Pair 4/17 = 14/05 in EX.
        # Rotate each ring so the matching nodes have a clear foreground path.
        pts=[]
        for layer,n,z,r,off in [(0,8,2.65,2.75,-.88),(1,7,0.0,2.95,-.37),(2,8,-2.65,2.75,.35)]:
            for k in range(n):
                theta=TAU*k/n+off
                pts.append(np.array([r*np.cos(theta),r*np.sin(theta),z+.34*np.sin(2*theta)]))
        assert len(pts)==23
        # Place actual matching pair on foreground positions, preserving one-to-one mapping.
        # Node positions and birthdates are independent and illustrative.
        pair=(0,17)
        ds=EX[:]
        old=[i for i,v in enumerate(ds) if v==134]
        other=[x for x in ds if x!=134]
        ds=[134 if i in pair else other.pop(0) for i in range(23)]
        assert len(set(ds))==22 and sum(a==b for a,b in combinations(ds,2))==1
        ns=VGroup(*[node(p) for p in pts])
        # Thin atmospheric orbital rings, actual 3D depth, no textual decoration.
        rings=VGroup(*[Circle(radius=r,color=CY,stroke_width=1.2,stroke_opacity=.12).shift(OUT*z) for r,z in [(2.75,2.65),(2.95,0),(2.75,-2.65)]])
        # opening already contains all people and large question; orbital bodies move on a shared stage.
        intro1=lab('23 PERSONAS',6.55,54,CY2)
        intro2=lab('¿Dos cumplen el mismo día?',5.64,41,WH)
        tag=lab('INTELLECTA   •   ESPECIAL 002',7.52,19,MU)
        self.add_fixed_in_frame_mobjects(tag,intro1,intro2)
        self.add(rings,ns)
        # Movement from spread space into a tighter, living population; actual camera moves.
        initial=[p*1.13 for p in pts]
        for n,p in zip(ns,initial):n.move_to(p)
        self.move_camera(theta=-83*DEGREES,phi=75*DEGREES,zoom=1.16,
                         added_anims=[LaggedStart(*[n.animate.move_to(p) for n,p in zip(ns,pts)],lag_ratio=.025)],
                         run_time=1.35,rate_func=smooth)
        # Searching scanner visits actual nodes/paths, then travels toward matching dates.
        i,j=pair
        visits=[10,3,20,7,i]
        tracer=Dot3D(pts[visits[0]],radius=.13,color=A,resolution=(5,10))
        self.add(tracer)
        path=VMobject(stroke_color=A,stroke_width=3.7,stroke_opacity=.75).set_points_smoothly([pts[k] for k in visits])
        self.add(path); self.play(MoveAlongPath(tracer,path),run_time=1.00,rate_func=linear)
        self.remove(tracer,path)
        # Actual identical birthday pair: gold nodes and a dramatic gold bridge.
        bridge=Line(pts[i],pts[j],color=A,stroke_width=8,stroke_opacity=1)
        bridge_halo=Line(pts[i],pts[j],color=A,stroke_width=20,stroke_opacity=.12)
        secondary=VGroup(*[n for k,n in enumerate(ns) if k not in pair])
        label1=lab('14/05 = 14/05',-5.87,58,A)
        sample=lab('Un caso ilustrativo',-6.91,27,MU)
        self.add_fixed_in_frame_mobjects(label1,sample); label1.set_opacity(0);sample.set_opacity(0)
        self.move_camera(theta=-49*DEGREES,phi=68*DEGREES,zoom=1.24,
            added_anims=[ns[i].animate.scale(1.65).set_color(A),ns[j].animate.scale(1.65).set_color(A),secondary.animate.set_color(DIM).set_opacity(.60),Create(bridge_halo),Create(bridge),label1.animate.set_opacity(1),sample.animate.set_opacity(1)],run_time=1.2,rate_func=smooth)
        self.wait(.35)
        # Controlled change: expand from one illustrated pair into all C(23,2)=253 candidate pairs.
        # Every actual edge appears once; not a statement of independent trials.
        self.remove_fixed_in_frame_mobjects(label1,sample);self.remove(label1,sample)
        self.remove_fixed_in_frame_mobjects(intro2);self.remove(intro2)
        desc=lab('253 PARES POSIBLES',5.64,39,CY2)
        self.add_fixed_in_frame_mobjects(desc);desc.set_opacity(0)
        all_pairs=list(combinations(range(23),2))
        assert len(all_pairs)==253
        web=VGroup(*[Line(pts[k],pts[l],color=CY,stroke_width=1.15,stroke_opacity=.34) for k,l in all_pairs if (k,l)!=(i,j)])
        # reveal gold bridge first, web erupts as orbit sweeps side-on to show 3D depth
        self.move_camera(theta=-16*DEGREES,phi=79*DEGREES,zoom=1.08,
            added_anims=[LaggedStart(*[Create(e) for e in web],lag_ratio=.002),secondary.animate.set_color(CY).set_opacity(1),desc.animate.set_opacity(1)],
            run_time=2.05,rate_func=linear)
        # Pull the eye to answer with restrained title and an actual glowing pair above the statistic.
        p=lab('50,73%',-5.1,82,A)
        ptxt=lab('de que al menos un par coincida',-6.16,28,WH)
        model=lab('365 fechas equiprobables · cumpleaños independientes',-7.08,20,MU)
        self.add_fixed_in_frame_mobjects(p,ptxt,model)
        p.set_opacity(0);ptxt.set_opacity(0);model.set_opacity(0)
        self.move_camera(theta=4*DEGREES,phi=74*DEGREES,zoom=1.0,
            added_anims=[p.animate.set_opacity(1),ptxt.animate.set_opacity(1),model.animate.set_opacity(1),web.animate.set_stroke(opacity=.18)],run_time=.85,rate_func=smooth)
        self.begin_ambient_camera_rotation(rate=.35)
        self.wait(2.15)
        self.stop_ambient_camera_rotation()
