from manim import *
from pathlib import Path
import numpy as np, math,json
from es001_hook_source import INK,OCEAN,CYAN,AMBER,CORAL,DARK,DIM,text,xyzring,streak,dish
config.background_color="#020611";config.frame_width=9;config.frame_height=16
G="#75F2AF";BLUE="#368CF2"
def ptxt(s,y,size=52,c=INK,w=8.04):return text(s,y,size,c,w)
def sph(r,c,p=(0,0,0),resolution=(10,20),opacity=1):
    return Sphere(radius=r,resolution=resolution,fill_color=c,checkerboard_colors=[c,c],fill_opacity=opacity,stroke_width=0).move_to(p)
def planet(r,kind,p,res=(15,30)):
    # The same procedural faceted palette as the approved cinematic opener.
    s=Sphere(radius=r,resolution=res,fill_opacity=1,stroke_width=0)
    for v in s.submobjects:
        x,y,z=v.get_center()/r;lon=math.atan2(y,x);lat=math.asin(np.clip(z,-1,1))
        if kind=="earth":
            def ellipse(l0,b0,sx,sy):
                dx=(lon-l0+math.pi)%(2*math.pi)-math.pi
                return (dx/sx)**2+((lat-b0)/sy)**2
            n=.20*math.sin(11*lon+7*lat)+.13*math.cos(17*lat-5*lon)
            land=min(ellipse(-1.72,.62,.74,.62),ellipse(-1.25,-.36,.39,.77),ellipse(.37,.11,.56,.74),ellipse(.79,.63,1.23,.42),ellipse(2.36,-.4,.36,.31))+n<1
            f=.5+.5*math.sin(5*lon-8*lat)*math.cos(10*lat+6*lon)
            color=interpolate_color(ManimColor("#205C88" if land else "#06498D"),ManimColor("#37B6B0" if land else "#248DF0"),f)
            if abs(lat)>1.18+.12*math.sin(7*lon):color=ManimColor("#B8DBEA")
        else:
            f=.5+.5*math.sin(6*lon+3*lat)*math.cos(9*lat+2*lon)
            if kind=="sun":color=interpolate_color(ManimColor("#EF7B14"),ManimColor("#FFE788"),f)
            else:color=interpolate_color(ManimColor("#8B382C"),ManimColor("#F58D61"),f)
            if kind=="mars" and abs(lat)>1.32:color=ManimColor("#E8C0B0")
        v.set_fill(color,opacity=1)
    s.shift(np.array(p));return s
def pulse(p,c,r=.14):
    return VGroup(sph(r*1.75,c,p,(5,10),.12),sph(r*1.31,c,p,(5,10),.28),sph(r,c,p,(6,10),1))
def curve(fun,c=CYAN,opacity=.45,sw=2,n=100):
    return VMobject(stroke_color=c,stroke_opacity=opacity,stroke_width=sw).set_points_smoothly([fun(t)for t in np.linspace(0,TAU,n)])
def block(side,c,p,opacity=1):
    return Cube(side_length=side,fill_color=c,fill_opacity=opacity,stroke_color="#D2EDFA",stroke_width=.7).move_to(p)
def relay(p):
    body=Prism(dimensions=[.48,.38,.40],fill_color="#D8E4ED",fill_opacity=1,stroke_color="#A4BDD5",stroke_width=1)
    panels=VGroup(*[Prism(dimensions=[.76,.41,.05],fill_color="#2256A2",fill_opacity=1,stroke_color=CYAN,stroke_width=1.5).shift(RIGHT*h*.68)for h in [-1,1]])
    bars=VGroup(*[Line([sgn*.40,t,.03],[sgn*.98,t,.03],color="#4E90DA",stroke_width=1)for sgn in [-1,1] for t in [-.12,0,.12]])
    mast=Line([0,0,.18],[0,0,.53],color=INK,stroke_width=4);d=sph(.16,AMBER,[0,0,.55],(5,10))
    return VGroup(body,panels,bars,mast,d).move_to(p)
def rover(p):
    body=Prism(dimensions=[.44,.33,.2],fill_color="#C6B9A2",fill_opacity=1,stroke_color=INK,stroke_width=1)
    wheels=VGroup(*[sph(.09,"#23364D",[x,y,-.13],(4,8))for x in [-.17,0,.17]for y in [-.21,.21]])
    mast=Line([0,0,.08],[0,0,.43],color=INK,stroke_width=5)
    receive=sph(.085,AMBER,[0,0,.44],(4,8))
    return VGroup(body,wheels,mast,receive).move_to(p)

class MarteFullExtension(ThreeDScene):
    def setup(self):
        super().setup();self.persistent=[];self.fixed=[];self.bound=[]
    def fix(self,*m):
        self.add_fixed_in_frame_mobjects(*m);self.fixed.extend(m)
        return m[0]if len(m)==1 else m
    def drop(self,m):
        m.clear_updaters();self.remove(m);self.remove_fixed_in_frame_mobjects(m)
    def appear(self,m,rt=.23):
        self.fix(m);m.set_opacity(0);self.play(m.animate.set_opacity(1),run_time=rt);return m
    def swap(self,a,b,rt=.20):
        # Event transition: remove old glyphs before revealing new ones.
        # Never superimpose two textual states.
        self.drop(a);self.fix(b);b.set_opacity(0);self.play(b.animate.set_opacity(1),run_time=rt);return b
    def swap_pair(self,a,b,c,d,rt=.40):
        self.drop(a);self.drop(b);self.fix(c,d);c.set_opacity(0);d.set_opacity(0)
        self.play(c.animate.set_opacity(1),d.animate.set_opacity(1),run_time=rt)
        return c,d
    def start(self):
        rng=np.random.default_rng(501)
        stars=VGroup(*[Dot([rng.uniform(-4.5,4.5),rng.uniform(-8,8),0],radius=rng.uniform(.009,.029),color=INK).set_opacity(rng.uniform(.12,.46))for _ in range(82)])
        logo=ptxt("INTELLECTA   /   ES001",7.45,27,DIM)
        foot=ptxt("MODELO ESQUEMÁTICO • TIEMPO COMPRIMIDO",-7.33,23,DIM)
        self.add_fixed_in_frame_mobjects(stars,logo,foot);self.persistent=[stars,logo,foot]
    def cut(self,phi=60,theta=-90,zoom=1):
        self.bound.append(round(self.time,6))
        for m in list(self.mobjects):
            if m not in self.persistent:
                m.clear_updaters();self.remove(m)
        self.remove_fixed_in_frame_mobjects(*self.fixed);self.fixed=[]
        self.set_camera_orientation(phi=phi*DEGREES,theta=theta*DEGREES,zoom=zoom,frame_center=ORIGIN)
    def travel(self,a,b,c,rt,phi=None,theta=None,zoom=None):
        tr=ValueTracker(0)
        f=lambda t:a+(b-a)*t
        q=pulse(a,c,.145);q.add_updater(lambda m:m.move_to(f(tr.get_value())))
        tail=always_redraw(lambda:streak(f(max(0,tr.get_value()-.28)),f(tr.get_value()),c,.9))
        self.add(tail,q)
        self.move_camera(phi=None if phi is None else phi*DEGREES,theta=None if theta is None else theta*DEGREES,
            zoom=zoom,run_time=rt,added_anims=[tr.animate.set_value(1)],rate_func=linear)
        q.clear_updaters();self.remove(tail,q)
        return q
    def impact(self,where,c,scale=3,dur=.22):
        # Spherical flash not a literal wavefront visualization.
        q=VGroup(*[sph(.12*f,c,where,(5,10),.07+.12/f)for f in [1,1.6,2.2]])
        self.add(q);self.play(q.animate.scale(scale).set_opacity(0),run_time=dur);self.remove(q)
    def construct(self):
        self.start()
        # S2: scalar law is anchored to moving geometry, not a static slide.
        self.cut(37,-91,1.03)
        head=self.fix(ptxt("EL LÍMITE ES LA LUZ",5.94,57,INK))
        self.fix(ptxt("299.792 km/s en el vacío",4.98,39,CYAN))
        er=1.52;mr=3.24;inc=.18
        oe=lambda t:np.array([er*np.cos(t),er*np.sin(t),0.])
        om=lambda t:np.array([mr*np.cos(t),mr*np.sin(t)*np.cos(inc),mr*np.sin(t)*np.sin(inc)])
        sun=planet(.66,"sun",ORIGIN,(12,24));e=planet(.47,"earth",oe(.14),(13,26));m=planet(.38,"mars",om(.14),(13,26))
        self.add(sun,e,m,curve(oe,BLUE,.75,2.6),curve(om,CORAL,.75,2.6))
        theta=ValueTracker(.14);m.add_updater(lambda o:o.move_to(om(theta.get_value())))
        dline=always_redraw(lambda:streak(e.get_center(),m.get_center(),CYAN,.65))
        self.add(dline)
        self.fix(ptxt("t = d/c",-3.97,75,INK));info=self.fix(ptxt("MÍNIMO ≈ 3 MIN",-5.00,49,CYAN))
        self.move_camera(phi=30*DEGREES,theta=-74*DEGREES,zoom=1.04,run_time=3.1,added_anims=[theta.animate.set_value(1.9)],rate_func=linear)
        info=self.swap(info,ptxt("MÁXIMO ≈ 22,4 MIN",-5.00,49,AMBER),.25)
        self.move_camera(phi=47*DEGREES,theta=-99*DEGREES,zoom=1.02,run_time=2.0,added_anims=[theta.animate.set_value(PI+.14)],rate_func=linear)
        self.appear(ptxt("Rango aproximado publicado por NASA",-6.05,29,DIM),.25)
        self.move_camera(phi=49*DEGREES,theta=-105*DEGREES,run_time=.65,rate_func=smooth)
        m.clear_updaters();dline.clear_updaters()
        # S3: same space-scale aesthetic, three meaningful TCP messages.
        self.cut(65,-91,1.04)
        self.fix(ptxt("36 MIN NO ES EL FINAL",5.94,53,INK))
        E=np.array([-2.60,.42,-.43]);M=np.array([2.55,-.15,.52])
        re=1.14;rm=.91
        e=planet(re,"earth",E);m=planet(rm,"mars",M)
        self.add(e,m)
        u=(M-E)/np.linalg.norm(M-E);a=E+re*u;b=M-rm*u
        self.add(streak(a,b,"#557394",.25))
        self.fix(ptxt("TIERRA  ↔  MARTE",-2.12,33,DIM))
        lab=self.fix(ptxt("SYN",4.7,73,CYAN));result=self.fix(ptxt("0 MIN",-3.75,82,INK))
        self.travel(a,b,CYAN,1.47,phi=56,theta=-78,zoom=1.02);self.impact(b,CORAL,dur=.20)
        result=self.swap(result,ptxt("18 MIN",-3.75,87,AMBER))
        lab=self.swap(lab,ptxt("SYN-ACK",4.7,70,AMBER))
        self.travel(b,a,CORAL,1.54,phi=63,theta=-101,zoom=1.05);self.impact(a,CYAN,dur=.20)
        result=self.swap(result,ptxt("36 MIN",-3.75,87,INK))
        state=self.appear(ptxt("TIERRA ESTABLECIDA",-5.03,38,G),.26)
        lab=self.swap(lab,ptxt("ACK",4.7,73,CYAN))
        self.travel(a,b,CYAN,1.60,phi=60,theta=-83,zoom=1.02);self.impact(b,AMBER,dur=.20)
        result=self.swap(result,ptxt("54 MIN",-3.75,100,AMBER))
        state=self.swap(state,ptxt("MARTE ESTABLECIDO",-5.03,38,G),.23)
        self.appear(ptxt("Ambos lados: conexión establecida",-6.10,31,DIM),.24)
        self.move_camera(phi=64*DEGREES,theta=-90*DEGREES,run_time=.75,rate_func=smooth)
        # S4: controlled experiment, 3D beams and different packet trains.
        self.cut(38,-90,1.10)
        self.fix(ptxt("MÁS TASA ≠ MÁS VELOCIDAD",5.88,53,INK))
        self.fix(ptxt("misma distancia y propagación",4.89,35,DIM))
        lanes=[(-1.26,CYAN,10,.135),(1.26,AMBER,4,.34)]
        t=ValueTracker(0);arr=[]
        for y,col,n,space in lanes:
            a=np.array([-3.1,y,0.]);b=np.array([3.1,y,0.])
            self.add(streak(a,b,col,.38))
            for d in [-.24,.24]:self.add(Line(a+[0,d,0],b+[0,d,0],color=col,stroke_width=2,stroke_opacity=.28))
            self.add(block(.5,col,a),block(.5,col,b))
            for k in range(n):
                p=block(.20,col,a,0)
                def upd(o,k=k,a=a,b=b,space=space):
                    phase=t.get_value()-k*space
                    o.move_to(a+(b-a)*np.clip(phase,0,1));o.set_opacity(1 if 0<=phase<=1 else 0)
                self.add(p);p.add_updater(upd);arr.append(p)
        self.fix(ptxt("NARANJA: TASA BAJA",3.36,32,AMBER),ptxt("CIAN: TASA ALTA",-2.83,32,CYAN))
        self.move_camera(phi=30*DEGREES,theta=-81*DEGREES,zoom=1.12,run_time=2.8,added_anims=[t.animate.set_value(1)],rate_func=linear)
        self.appear(ptxt("18 MIN",-4.18,86,INK),.3)
        self.appear(ptxt("LOS PRIMEROS LLEGAN JUNTOS",-5.20,35,G),.25)
        # Display endpoint impacts simultaneously in controlled model.
        for y,col,n,space in lanes:self.add(pulse(np.array([3.1,y,0]),G,.24))
        self.move_camera(phi=43*DEGREES,theta=-99*DEGREES,zoom=1.08,run_time=2.2,added_anims=[t.animate.set_value(2.25)],rate_func=linear)
        for a in arr:a.clear_updaters()
        # S5: physically volumetric BDP. Every logical block equals ten MB.
        self.cut(60,-60,1.13)
        self.fix(ptxt("¿CUÁNTO HAY EN VUELO?",5.96,56,INK),ptxt("1 Mbit/s  ×  RTT 36 min",4.97,37,CYAN))
        s=ValueTracker(0);cubes=[]
        for k in range(27):
            x=k%3;y=(k//3)%3;z=k//9
            pos=np.array([(x-1)*1.03,(y-1)*1.03,(z-1)*1.03])
            c=interpolate_color(ManimColor("#1367D9"),ManimColor(CYAN),.28+.64*(z/2))
            cube=block(.81,c,pos,0)
            cube.add_updater(lambda o,k=k:o.set_opacity(1 if s.get_value()>=k+1 else 0));self.add(cube);cubes.append(cube)
        digits=VGroup(*[ptxt(f"{10*i} MB",-3.90,99,AMBER).set_opacity(1 if i==0 else 0)for i in range(28)])
        self.fix(digits)
        def count(g):
            n=min(27,int(s.get_value()+1e-7))
            for i,q in enumerate(g):q.set_opacity(1 if i==n else 0)
        digits.add_updater(count)
        self.move_camera(phi=51*DEGREES,theta=-110*DEGREES,zoom=1.16,run_time=3.6,added_anims=[s.animate.set_value(27)],rate_func=linear)
        digits.clear_updaters()
        for q in cubes:q.clear_updaters()
        self.appear(ptxt("1.000.000 bit/s × 2.160 s ÷ 8",-5.0,37,INK),.28)
        self.appear(ptxt("270 MB SIN CONFIRMAR, IDEALMENTE",-5.92,33,CYAN),.25)
        self.move_camera(phi=70*DEGREES,theta=-127*DEGREES,zoom=1.14,run_time=1.45,rate_func=smooth)
        # S6: a distinct cosmic cut. Signal may degrade in the plasma near the Sun.
        self.cut(44,-93,1.18)
        self.fix(ptxt("¿Y SI SE CORTA?",5.89,62,INK),ptxt("conjunción solar",4.91,37,AMBER))
        E=np.array([-3.2,1.49,0.]);M=np.array([3.2,1.49,.12])
        sun=planet(1.17,"sun",ORIGIN,(16,32));earth=planet(.48,"earth",E,(12,24));mars=planet(.41,"mars",M,(12,24))
        self.add(sun,earth,mars)
        # Corona visual rings, not physical field-line map.
        corona=VGroup(*[curve(lambda t,r=r,p=p:r*np.array([np.cos(t),np.sin(t)*np.cos(p),np.sin(t)*np.sin(p)]),AMBER,.34,3.1)for r,p in [(1.35,.15),(1.6,.60),(1.91,-.4),(2.10,.92)]])
        self.add(corona)
        a=E+RIGHT*.48;b=M-RIGHT*.41;mid=a+(b-a)*.42
        line=Line(a,b,color=CYAN,stroke_width=3,stroke_opacity=.42);self.add(line)
        signal=pulse(a,CYAN,.16)
        self.add(signal)
        self.move_camera(phi=36*DEGREES,theta=-79*DEGREES,zoom=1.46,run_time=2.03,added_anims=[signal.animate.move_to(mid)],rate_func=smooth)
        rng=np.random.default_rng(27)
        scatter=VGroup(*[sph(.05,AMBER,mid,(4,8))for _ in range(12)])
        self.add(scatter)
        self.play(FadeOut(signal),line.animate.set_stroke(color=CORAL,opacity=.20),*[p.animate.shift(rng.uniform(-.55,.55,3)).set_opacity(0)for p in scatter],run_time=.43)
        self.remove(scatter)
        self.appear(ptxt("SEÑAL DEGRADADA",-3.83,71,CORAL),.3)
        self.appear(ptxt("El plasma puede interferir.",-5.0,43,INK),.25)
        self.appear(ptxt("La interrupción no es inevitable.",-6.0,31,DIM),.22)
        self.move_camera(phi=57*DEGREES,theta=-103*DEGREES,zoom=1.28,run_time=1.8,rate_func=smooth)
        # S7: store/carry/forward, real 3D relay with an inclined orbit; not a way around solar conjunction.
        self.cut(44,-93,1.07)
        self.fix(ptxt("¿CÓMO ENVIAR SI HAY CORTES?",5.95,53,INK))
        self.fix(ptxt("DTN  /  otro corte: contacto orbital",4.92,37,CYAN))
        ctr=np.array([.70,0.,0.]);ter=np.array([-3.45,0.,0.]);R=1.45;rr=2.32;inc=PI/4
        orb=lambda t:ctr+rr*np.array([np.cos(t),np.sin(t)*np.cos(inc),np.sin(t)*np.sin(inc)])
        rvpos=ctr+RIGHT*(R+.13);mars=planet(R,"mars",ctr,(18,36));earth=planet(.52,"earth",ter,(13,26))
        r=rover(rvpos);sat=relay(orb(0));path=curve(orb,BLUE,.7,3)
        self.add(mars,earth,r,sat,path)
        phase=self.fix(ptxt("RECIBE",-4.08,78,CYAN));sub=self.fix(ptxt("Bundle del rover",-5.04,37,INK))
        self.travel(rvpos,orb(0),AMBER,.92,phi=40,theta=-83,zoom=1.09);self.impact(orb(0),AMBER,dur=.20)
        phase,sub=self.swap_pair(phase,sub,ptxt("GUARDA Y TRANSPORTA",-4.08,69,AMBER),ptxt("Sin contacto disponible",-5.04,37,INK),.44)
        theta=ValueTracker(0);sat.add_updater(lambda o:o.move_to(orb(theta.get_value())))
        bundle=block(.245,AMBER,orb(0)+OUT*.45);bundle.add_updater(lambda o:o.move_to(orb(theta.get_value())+OUT*.45));self.add(bundle)
        self.move_camera(phi=52*DEGREES,theta=-74*DEGREES,zoom=1.12,run_time=3.95,added_anims=[theta.animate.set_value(PI)],rate_func=linear)
        sat.clear_updaters();bundle.clear_updaters();self.remove(bundle)
        phase,sub=self.swap_pair(phase,sub,ptxt("REENVÍA",-4.08,84,G),ptxt("Cuando aparece contacto",-5.04,37,INK),.41)
        self.add(streak(orb(PI),ter,CYAN,.40))
        earth_end=ter+RIGHT*.52
        self.travel(orb(PI),earth_end,CYAN,1.57,phi=61,theta=-98,zoom=1.07);self.impact(earth_end,G,dur=.24)
        self.appear(ptxt("BPv7 • Bundle Protocol",-6.0,33,DIM),.23)
        self.move_camera(phi=53*DEGREES,theta=-88*DEGREES,run_time=.5,rate_func=smooth)
        # S8: cinematic return to same worlds, a clear answer to the opening.
        self.cut(66,-94,1.05)
        self.fix(ptxt("TCP/IP NO ES IMPOSIBLE",5.93,53,INK))
        self.fix(ptxt("DTN cambia el diseño de la red.",4.93,34,CYAN))
        E=np.array([-2.5,.25,-.25]);M=np.array([2.5,.0,.30]);e=planet(1.16,"earth",E);m=planet(.96,"mars",M)
        self.add(e,m);u=(M-E)/np.linalg.norm(M-E);a=E+u*1.16;b=M-u*.96
        self.add(streak(a,b,CYAN,.47))
        self.travel(a,b,CYAN,1.22,phi=59,theta=-79,zoom=1.09)
        self.appear(ptxt("BPv7 puede usar TCPCLv4",-3.34,42,INK),.26)
        self.appear(ptxt("LA LUZ SIGUE TARDANDO.",-4.52,53,AMBER),.30)
        self.appear(ptxt("DTN no garantiza entrega ni quita el retardo.",-5.80,29,DIM),.25)
        self.move_camera(phi=62*DEGREES,theta=-93*DEGREES,zoom=1.03,run_time=2.65,rate_func=smooth)
        self.wait(.30)
        self.bound.append(round(self.time,6));Path("extension_boundaries.json").write_text(json.dumps(self.bound))
