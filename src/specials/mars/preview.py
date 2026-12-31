"""Intellecta — silent, schematic Manim 3D storyboard; not for publication."""
from manim import *
import numpy as np
config.frame_width=9
config.frame_height=16
config.pixel_width=540
config.pixel_height=960
config.frame_rate=15
config.background_color='#06121F'
C='#14E1D0'; M='#F47F59'; G='#FFD16B'; W='#F5F2E9'; MUT='#B1C4D1'; B='#2A87E7'; R='#F36782'
def text(s,sz=34,c=W,w=7.7):
    m=Text(s,font="Inter",font_size=sz,color=c)
    if m.width>w:m.scale_to_fit_width(w)
    return m
def l(s,x,y,sz=34,c=W,w=7.7):return text(s,sz,c,w).move_to([x,y,0])
def sphere(p,r,c,grid=None):
    o=Sphere(center=p,radius=r,resolution=(11,20),checkerboard_colors=[c,c],fill_opacity=1,stroke_width=.15,stroke_color=grid or c)
    return o
def globe(p,r,c):
    # Spherical surface + curved geographic-grid lines and schematic land features.
    base=sphere(p,r,c)
    rr=r*1.006
    lat=lambda a,b: np.array(p)+rr*np.array([np.cos(a)*np.cos(b),np.cos(a)*np.sin(b),np.sin(a)])
    gc='#3ABCC7' if c==B else '#B8513F'
    grids=VGroup()
    for a in (-PI/3,-PI/6,0,PI/6,PI/3):
        grids.add(ParametricFunction(lambda b,a=a:lat(a,b),t_range=[0,TAU],color=gc,stroke_opacity=.40,stroke_width=1.3))
    for b in np.arange(0,TAU,PI/4):
        grids.add(ParametricFunction(lambda a,b=b:lat(a,b),t_range=[-PI/2,PI/2],color=gc,stroke_opacity=.43,stroke_width=1.3))
    return VGroup(base,grids)
def orbit(r,center=ORIGIN,tilt=0,color='#23445C'):
    o=Circle(radius=r,color=color,stroke_width=2).rotate(tilt,axis=RIGHT).move_to(center)
    return o
def line(p,q,c=C,sw=3):return Line(p,q,color=c,stroke_width=sw)
def packet(p,c=C,r=.13):return sphere(p,r,c)
def ship(p):
    body=Cube(side_length=.36,fill_color='#C4DBED',fill_opacity=1,stroke_width=.8)
    a=Cube(side_length=1,fill_color='#235A9B',fill_opacity=.95,stroke_width=.8).stretch(.63,0).stretch(.025,1).stretch(.27,2).shift(RIGHT*.54)
    b=a.copy().shift(LEFT*1.08)
    dish=Sphere(radius=.2,resolution=(6,9),fill_color=W,checkerboard_colors=[W,W],stroke_width=.2).stretch(.35,1).shift(OUT*.27)
    return VGroup(body,a,b,dish).move_to(p)
class MarsPreview(ThreeDScene):
    def setup(self):
        super().setup()
        self.set_camera_orientation(phi=65*DEGREES,theta=-90*DEGREES,zoom=1.03)
        self.rng=np.random.default_rng(26)
    def overlay(self,n,title,sub,footer):
        stars=VGroup(*[Dot(point=[self.rng.uniform(-4.4,4.4),self.rng.uniform(-6.5,6.5),0],radius=self.rng.uniform(.008,.025),color='#54758B').set_opacity(.65) for _ in range(56)])
        self.add_fixed_in_frame_mobjects(stars)
        h=VGroup(l("INTELLECTA", -2.8,7.25,26,C,2.1), l(f'ESPECIAL · {n}/6',2.8,7.25,23,MUT,2.7),Line([-3.9,6.9,0],[3.9,6.9,0],color='#22445A'),l(title,0,6.15,42,W),l(sub,0,5.35,28,MUT),l(footer,0,-6.8,25,C),l("ESQUEMA · DISTANCIAS Y TIEMPO NO A ESCALA",0,-7.45,18,MUT))
        self.add_fixed_in_frame_mobjects(h)
    def fixed(self,*objs):
        self.add_fixed_in_frame_mobjects(*objs)
    def clean(self):
        self.remove_fixed_in_frame_mobjects(*self.mobjects)
        self.clear()
    def fly(self,p,q,c=C,dur=1.25):
        trail=line(p,q,c,3).set_opacity(.5)
        orb=packet(p,c)
        self.play(Create(trail),FadeIn(orb),run_time=.22)
        self.play(orb.animate.move_to(q),run_time=dur,rate_func=linear)
        self.play(FadeOut(orb),run_time=.2)
        return trail
    def construct(self):
        # 1: dramatic opening, the positions are schematic but geometry is actual 3D.
        self.overlay(1,"¿CASI 45 MINUTOS POR UN ACK?","TCP/IP entre la Tierra y Marte","¿Por qué el Internet terrestre no basta?")
        earth=np.array([-2.05,-.35,1.10]); mars=np.array([2.05,1.0,-1.42])
        e=globe(earth,1.34,B); m=globe(mars,.98,M)
        self.add(e,m)
        self.fixed(l("TIERRA",-2.15,3.07,28,B),l("MARTE",2.05,-2.82,28,M))
        self.begin_ambient_camera_rotation(rate=.22)
        self.fly(earth,mars,C,1.8)
        self.stop_ambient_camera_rotation()
        self.fixed(l("¿RESPUESTA INMEDIATA?",0,-4.45,38,G))
        self.wait(.9); self.clean()
        # 2: heliocentric relative position, circular orbits explicitly approximate.
        self.set_camera_orientation(phi=49*DEGREES,theta=-90*DEGREES,zoom=.95)
        self.overlay(2,"LA LUZ TIENE UN LÍMITE","La distancia cambia con la posición orbital.","NASA: ≈ 3–22,4 min de ida")
        o=VGroup(orbit(2.0),orbit(3.2))
        sun=sphere(ORIGIN,.81,G)
        ep=np.array([2.,0.,0.]); mp=np.array([3.2,0.,0.])
        ee=sphere(ep,.38,B); mm=sphere(mp,.26,M)
        def mp_at(a): return np.array([3.2*np.cos(a),3.2*np.sin(a),0.])
        t=ValueTracker(0.)
        mm.add_updater(lambda x:x.move_to(mp_at(t.get_value())))
        link=always_redraw(lambda:line(ep,mp_at(t.get_value()),C,3).set_opacity(.65))
        self.add(o,sun,ee,mm,link)
        self.begin_ambient_camera_rotation(rate=.22)
        self.play(t.animate.set_value(PI*.77),run_time=3.4,rate_func=linear)
        self.stop_ambient_camera_rotation(); mm.clear_updaters()
        self.fixed(l("t = d / c",0,-3.7,47,G),l("c ≈ 299 792 km/s",0,-4.43,26,W))
        self.wait(.8);self.clean()
        # 3: TCP handshake; exact event labels under ideal propagation example.
        self.set_camera_orientation(phi=76*DEGREES,theta=-90*DEGREES,zoom=1)
        self.overlay(3,"EL SALUDO DE TCP","Ejemplo: 18 min de propagación por tramo.","RTT ≈ 36 min · sin pérdidas ni procesamiento")
        ep=np.array([-2.2,0,2.15]);mp=np.array([2.2,.4,2.15])
        e=sphere(ep,.59,B);m=sphere(mp,.45,M)
        self.add(e,m)
        self.fixed(l("TIERRA",-2.2,3.25,26,B),l("MARTE",2.2,3.25,26,M))
        def leg(k,a,b,c,lab):
            z=1.1-k*1.68; x=np.array([a,0,z]);y=np.array([b,.18,z-.5]); p=packet(x,c,.12)
            self.add(p);self.play(Create(line(x,y,c,3)),p.animate.move_to(y),run_time=1.35,rate_func=linear)
            self.fixed(l(lab,0,z+.38,28,c,7.6))
        leg(0,-2.1,2.1,C,"SYN · 0 → 18 min")
        leg(1,2.1,-2.1,G,"SYN-ACK · 18 → 36 min")
        leg(2,-2.1,2.1,C,"ACK · 36 → 54 min")
        self.fixed(l("La Tierra recibe SYN-ACK a los 36 min.",0,-4.25,27,W),l("El ACK final llega a Marte a los 54 min.",0,-5.02,26,G))
        self.wait(.85);self.clean()
        # 4: conjunction geometry. The link is disrupted by solar plasma, not total certainty.
        self.set_camera_orientation(phi=73*DEGREES,theta=-90*DEGREES,zoom=1)
        self.overlay(4,"Y A VECES SE CORTA","Conjunción solar: interferencia del plasma.","No hay que asumir conectividad extremo a extremo.")
        epos=np.array([-3.,-.1,0]);mpos=np.array([3.,.1,0]);spos=np.array([0,0,0])
        e=sphere(epos,.62,B);ma=sphere(mpos,.44,M);su=sphere(spos,1.0,G)
        # three true 3D concentric rings, stylized coronal region, no inaccurate scale.
        halos=VGroup(*[Circle(radius=r,color=G,stroke_width=2).set_opacity(.32).rotate(PI/2,axis=RIGHT) for r in (1.25,1.53,1.84)])
        self.add(e,ma,su,halos)
        self.fixed(l("TIERRA",-3.,1.35,23,B),l("SOL",0,2.20,28,G),l("MARTE",3.,1.35,23,M))
        p=packet(epos,C); self.add(p); self.play(p.animate.move_to([-1.5,-.06,0]),run_time=1.1)
        self.play(FadeOut(p),Create(line(epos,[-1.5,0,0],R,4)),run_time=.35)
        self.fixed(l("ENLACE DEGRADADO",0,-2.75,38,R),l("Reintentos y esperas; puede haber interrupción.",0,-3.55,25,W))
        self.wait(1); self.clean()
        # 5: high BDP example: rows of packets in flight; actual bit calculation.
        self.set_camera_orientation(phi=69*DEGREES,theta=-90*DEGREES,zoom=1)
        self.overlay(5,"MÁS ANCHO DE BANDA ≠ MENOS RETARDO","Ejemplo ideal: 1 Mbit/s y 36 min de RTT.","Más datos en vuelo; el feedback sigue llegando tarde.")
        es=np.array([-2.9,0,1.15]);ms=np.array([2.9,.4,1.15])
        self.add(sphere(es,.54,B),sphere(ms,.4,M))
        stream=VGroup(*[packet(np.array([-2.1+i*.43,(i%3)*.24,1.15-(i%2)*.37]),C,.116)for i in range(10)])
        self.play(LaggedStart(*[FadeIn(p) for p in stream],lag_ratio=.16),run_time=1.7)
        self.play(stream.animate.shift(RIGHT*.7),run_time=.9)
        self.fixed(l("BDP = R × RTT",0,-1.2,41,G),l("1 000 000 bit/s × 2 160 s",0,-2.1,29,W),l("2,16 Gbit = 270 MB",0,-3.15,45,C),l("Ejemplo teórico; no es la tasa real Tierra–Marte.",0,-4.10,23,MUT))
        self.wait(1);self.clean()
        # 6: true 3D Mars orbit, rover and relay; discrete contacts / storage.
        self.set_camera_orientation(phi=60*DEGREES,theta=-90*DEGREES,zoom=1)
        self.overlay(6,"LA SOLUCIÓN: DTN","Bundle Protocol (BPv7) · almacenar y reenviar.","TCP/IP puede usarse en tramos; DTN tolera cortes.")
        mc=np.array([-1.8,0,-.15]);ec=np.array([2.85,0,1.4])
        mar=globe(mc,1.15,M);ear=globe(ec,.78,B)
        orb=orbit(1.75,mc,tilt=50*DEGREES,color='#547A8F')
        rp=mc+np.array([0.,-.10,1.03]);rover=Cube(side_length=.25,fill_color=W,fill_opacity=1,stroke_width=.6).move_to(rp)
        # relay in inclined orbit (all three coordinates vary along the path)
        track=lambda a: mc+np.array([1.75*np.cos(a),1.75*np.sin(a)*np.cos(50*DEGREES),1.75*np.sin(a)*np.sin(50*DEGREES)])
        a=ValueTracker(1.6);sat=ship(track(a.get_value()));sat.add_updater(lambda x:x.move_to(track(a.get_value())))
        self.add(mar,ear,orb,rover,sat)
        self.fixed(l("MARTE",-2.3,2.85,26,M),l("TIERRA",2.85,2.8,26,B)); self.fixed(l("ROVER → ORBITADOR",0,-2.9,30,C))
        self.fly(rp,track(a.get_value()),C,.7)
        box=packet(track(a.get_value()),G,.16);box.add_updater(lambda x:x.move_to(track(a.get_value())+np.array([0.,0.,.24])))
        self.add(box); hold=l("BUNDLE GUARDADO",0,-3.9,39,G);self.fixed(hold)
        self.begin_ambient_camera_rotation(rate=.19); self.play(a.animate.set_value(.23),run_time=2.7,rate_func=linear); self.stop_ambient_camera_rotation()
        box.clear_updaters();sat.clear_updaters();self.remove(hold)
        out=l("CONTACTO DISPONIBLE → REENVIAR",0,-3.9,30,C);self.fixed(out)
        self.fly(track(a.get_value()),ec,C,1.5)
        self.fixed(l("Sin ruta continua simultánea.",0,-4.78,26,W))
        self.wait(1.4)
