"""Intellecta Señales y osciloscopio · v3 silenciosa, revisión integral."""
from manim import *
import numpy as np
from math import gcd
config.frame_width=9;config.frame_height=16;config.pixel_width=540;config.pixel_height=960;config.frame_rate=24
BG="#071A28";CYAN="#35E4DE";AMBER="#FFC66D";WHITE="#F5F8FA";MUTED="#98B4C4";GRID="#25424F";PINK="#F398D7";DARK="#0C2635"
config.background_color=BG

def tx(s,size=34,col=WHITE,w=7.6,bold=False,font="DejaVu Sans"):
    t=Text(s,font=font,font_size=size,color=col,weight="BOLD" if bold else "NORMAL")
    if t.width>w:t.scale(w/t.width)
    return t
def at(s,y,size=34,col=WHITE,bold=False,w=7.6): return tx(s,size,col,w,bold).move_to([0,y,0])
def stack(lines,y=-3.65,buff=.18):
    out=VGroup(*[tx(s,fs,c,w=7.1,bold=b) for s,fs,c,b in lines])
    out.arrange(DOWN,buff=buff).move_to([0,y,0]);return out
def headline(a,b,sub=None):
    g=VGroup(at(a,6.15,52,WHITE,True),at(b,5.28,59,WHITE,True))
    if sub:g.add(at(sub,4.50,29,MUTED))
    return g
def brand(ep):
    return VGroup(tx("I N T E L L E C T A",24,CYAN,bold=True).move_to([-2.65,7.18,0]),
                  tx(ep+" / SEÑALES",20,MUTED,3.6).move_to([2.35,7.18,0]))
def osc(xr,yr,xlen=6.65,ylen=4.6,center=(0,.40),xl="",yl="",xt=(),yt=()):
    ax=Axes(x_range=xr,y_range=yr,x_length=xlen,y_length=ylen,tips=False,
        axis_config={"color":MUTED,"stroke_width":2,"include_numbers":False,"include_ticks":False}).move_to([*center,0])
    xmin,xmax,xd=xr;ymin,ymax,yd=yr; gr=VGroup()
    for x in np.arange(xmin,xmax+xd*.1,xd):
        gr.add(Line(ax.c2p(x,ymin),ax.c2p(x,ymax),color=GRID,stroke_width=1,stroke_opacity=.6))
    for y in np.arange(ymin,ymax+yd*.1,yd):
        gr.add(Line(ax.c2p(xmin,y),ax.c2p(xmax,y),color=GRID,stroke_width=1,stroke_opacity=.6))
    gr.add(ax)
    for x,s in xt:gr.add(tx(s,21,MUTED,1.3).next_to(ax.c2p(x,ymin),DOWN,.10))
    for y,s in yt:gr.add(tx(s,21,MUTED,1.3).next_to(ax.c2p(xmin,y),LEFT,.10))
    if xl:gr.add(tx(xl,23,MUTED,2.4).next_to(ax.c2p((xmin+xmax)/2,ymin),DOWN,.42))
    if yl:gr.add(tx(yl,22,MUTED,2.5).next_to(ax.c2p(xmin,ymax),UP,.10).shift(RIGHT*.5))
    return ax,gr
def xygrid(r=1.25,size=6.0,center=(0,.45),xl="X",yl="Y"):
    ax,g=osc([-r,r,r/2],[-r,r,r/2],size,size,center,xt=(),yt=())
    g.add(tx(xl,25,MUTED,1.4).next_to(ax.c2p(r,0),RIGHT,.09),tx(yl,25,MUTED,1.5).next_to(ax.c2p(0,r),UP,.09))
    return ax,g
def curve(ax,x,y,c=CYAN,w=4):
    pts=np.array([ax.c2p(a,b) for a,b in zip(x,y)])
    return VMobject(stroke_color=c,stroke_width=w).set_points_as_corners(pts)
def point(ax,x,y,c=AMBER,r=.10):return Dot(ax.c2p(x,y),radius=r,color=c)
def vec(ax,z,c=CYAN,w=6):
    return Arrow(ax.c2p(0,0),ax.c2p(z.real,z.imag),buff=0,color=c,stroke_width=w,max_tip_length_to_length_ratio=.16)
def lissajous(t,fx,fy,A=1.,B=1.,phi=0.):
    return A*np.cos(2*np.pi*fx*t),B*np.cos(2*np.pi*fy*t+phi)
def phasor(t,frequency=50,A=1.,phi=0.):return A*np.exp(1j*(2*np.pi*frequency*t+phi))
def beat_signal(t):return np.cos(2*np.pi*440*t)+np.cos(2*np.pi*444*t)
def beat_product(t):return 2*np.cos(np.pi*4*t)*np.cos(2*np.pi*442*t)
def sensor_values():
    fs=8000;t=np.arange(fs)/fs;T=20+10*t;f=400+20*(T-20);theta=2*np.pi*np.cumsum(f)/fs;y=.2*np.sin(theta)
    return fs,t,T,f,theta,y
def _code(lines,highlight_rows=(),center=(0,.65),size=28):
    code=VGroup(*[tx(s,size,CYAN if i in highlight_rows else WHITE,7.0,False,"DejaVu Sans Mono") for i,s in enumerate(lines)])
    code.arrange(DOWN,aligned_edge=LEFT,buff=.24).move_to([*center,0])
    box=RoundedRectangle(width=7.4,height=code.height+.6,corner_radius=.15,stroke_color=GRID,stroke_width=2,fill_color=DARK,fill_opacity=1).move_to(code)
    return box,code
def highlight(box,code,i,j):
    yy=(code[i].get_top()[1]+code[j].get_bottom()[1])/2
    return RoundedRectangle(width=7.17,height=code[i].get_top()[1]-code[j].get_bottom()[1]+.2,corner_radius=.10,color=AMBER,stroke_width=3).move_to([box.get_center()[0],yy,0])
class Base(Scene):
    def mark(self,s):print(f"MARK|{s}|{self.time:.6f}",flush=True)
    def swap(self,old,new,run=.5):
        self.play(*[FadeOut(x) for x in old],*[FadeIn(x) for x in new],run_time=run)

class EP091V3(Base):
    def construct(self):
        self.add(brand("EP091"));self.mark("01_HOOK")
        h=headline("¿Un giro dibuja","una onda?","De los complejos a la señal")
        # Large rotating vector above a synchronized real projection.
        ax,g=xygrid(1.23,4.35,(0,1.45),"Re","Im")
        ts=np.linspace(0,2*np.pi,200);cp=curve(ax,np.cos(ts),np.sin(ts),GRID,3)
        ac,wg=osc([0,40,10],[-1.22,1.22,1],6.4,2.55,(0,-2.40),"t (ms)","x/A",[(i,str(i)) for i in (0,10,20,30,40)],[(-1,"−1"),(1,"1")])
        tt=ValueTracker(1.5)
        arm=always_redraw(lambda:vec(ax,phasor(tt.get_value()/1000),CYAN,7))
        tr=always_redraw(lambda:curve(ac,np.linspace(0,max(.001,tt.get_value()),180),np.real(phasor(np.linspace(0,max(.001,tt.get_value()),180)/1000)),AMBER,4))
        dot=always_redraw(lambda:point(ac,tt.get_value(),float(np.real(phasor(tt.get_value()/1000))),AMBER,.075))
        tail=at("Una vuelta en 20 ms.",-5.18,39,AMBER,True)
        self.add(h,g,cp,wg,arm,tr,dot,tail);self.play(tt.animate.set_value(20),run_time=3.3,rate_func=linear)
        ans=at("La parte real es el coseno.",-5.18,39,AMBER,True)
        self.play(ReplacementTransform(tail,ans),run_time=.5);self.wait(2.2)
        self.mark("02_RECTANGULAR_POLAR")
        plane,pg=xygrid(5.7,6.5,(0,.55),"Re","Im")
        h2=headline("Un número,","dos componentes","Representación rectangular y polar")
        self.swap([h,g,cp,wg,arm,tr,dot,ans],[h2,pg])
        z0=plane.c2p(0,0);za=plane.c2p(3,0);zb=plane.c2p(3,4)
        v1=Arrow(z0,za,buff=0,stroke_width=6,color=AMBER);v2=Arrow(za,zb,buff=0,stroke_width=6,color=PINK)
        za_lab=tx("3",35,AMBER,bold=True).next_to(v1,DOWN,.12);zb_lab=tx("4",35,PINK,bold=True).next_to(v2,RIGHT,.12)
        jv=vec(plane,3+4j,CYAN,7);zlab=tx("3 + j4",36,CYAN,bold=True).next_to(zb,UP,.12)
        a1=at("z = a + jb;  j² = −1",-3.38,38,WHITE,True)
        self.play(GrowArrow(v1),FadeIn(za_lab),GrowArrow(v2),FadeIn(zb_lab),run_time=.9)
        self.play(GrowArrow(jv),FadeIn(zlab),FadeIn(a1),run_time=.7)
        self.wait(.8)
        phi=np.angle(3+4j); arc=Arc(radius=.58,start_angle=0,angle=phi,arc_center=z0,color=WHITE,stroke_width=3)
        polar=VGroup(at("z = r exp(jφ)",-4.15,39,CYAN,True),at("r = √(a² + b²) = 5",-4.92,35,AMBER,True),
                     at("φ = atan2(4, 3) = 53,13°",-5.65,32,WHITE,True),at("Fase definida si z ≠ 0.",-6.25,24,MUTED))
        self.play(Create(arc),FadeIn(tx("φ",26,WHITE).move_to(z0+[.8,.35,0])),FadeIn(polar),run_time=.6)
        self.wait(5.4)
        self.mark("03_EULER")
        self.clear();self.add(brand("EP091"))
        h3=headline("Euler conecta","giro y trigonometría","Circunferencia unitaria")
        pa,pgg=xygrid(1.25,5.85,(0,.55),"Re","Im")
        pc=curve(pa,np.cos(ts),np.sin(ts),CYAN,4);th=ValueTracker(0)
        uu=always_redraw(lambda:vec(pa,np.exp(1j*th.get_value()),CYAN,7))
        def pro():
            z=np.exp(1j*th.get_value());p=pa.c2p(z.real,z.imag)
            return VGroup(DashedLine(p,pa.c2p(z.real,0),color=AMBER,dash_length=.13),DashedLine(p,pa.c2p(0,z.imag),color=PINK,dash_length=.13))
        pp=always_redraw(pro)
        eq=at("exp(jθ) = cos θ + j sen θ",-3.56,42,WHITE,True)
        real=at("Parte real = cos θ",-4.45,34,AMBER,True);imag=at("Parte imaginaria = sen θ",-5.20,34,PINK,True)
        result=at("θ = 90°  →  j   (Re = 0)",-5.98,31,CYAN,True)
        self.add(h3,pgg,pc,uu,pp,eq);self.play(th.animate.set_value(PI/2),FadeIn(real),FadeIn(imag),run_time=2.4,rate_func=linear)
        self.play(FadeIn(result),run_time=.45);self.wait(5.1)
        self.mark("04_SINUSOIDE")
        self.clear();self.add(brand("EP091"));h4=headline("¿Y si gira","50 veces por segundo?","Trazá la componente real")
        ac,wg=osc([0,40,10],[-1.22,1.22,1],6.8,4.4,(0,.30),"t (ms)","x/A",[(i,str(i)) for i in (0,10,20,30,40)],[(-1,"−1"),(1,"1")])
        t4=ValueTracker(.2)
        line=always_redraw(lambda:curve(ac,np.linspace(0,max(.001,t4.get_value()),280),np.real(phasor(np.linspace(0,max(.001,t4.get_value()),280)/1000)),CYAN,4.5))
        self.add(h4,wg,line,at("x(t) = A cos(ωt + φ)",-3.42,40,WHITE,True))
        self.play(t4.animate.set_value(40),run_time=3.2,rate_func=linear)
        bar=VGroup(DashedLine(ac.c2p(0,1),ac.c2p(0,-1),color=AMBER,dash_length=.13),
            DashedLine(ac.c2p(20,1),ac.c2p(20,-1),color=AMBER,dash_length=.13),
            DoubleArrow(ac.c2p(0,1.10),ac.c2p(20,1.10),buff=0,color=AMBER,stroke_width=3,max_tip_length_to_length_ratio=.10))
        labels=VGroup(at("f = 50 Hz   ·   T = 1/f = 20 ms",-4.35,36,AMBER,True),
                      at("ω = 2πf = 100π rad/s",-5.16,35,CYAN,True),at("Dos períodos en 40 ms (A=1, φ=0).",-5.95,26,MUTED))
        self.play(Create(bar),FadeIn(labels),run_time=.6);self.wait(5.4)
        self.mark("05_FASORES")
        self.clear();self.add(brand("EP091"));h5=headline("Sumar dos ondas","sin seguir cada giro","Fasores con la misma frecuencia")
        pa,pg=xygrid(5.7,6.4,(0,.58),"Re","Im")
        z=ValueTracker(0)
        u=3+0j;v=4j;end=u+v
        rot=lambda w:w*np.exp(1j*z.get_value())
        va=always_redraw(lambda:Arrow(pa.c2p(0,0),pa.c2p(rot(u).real,rot(u).imag),buff=0,color=AMBER,stroke_width=6))
        vb=always_redraw(lambda:Arrow(pa.c2p(rot(u).real,rot(u).imag),pa.c2p(rot(end).real,rot(end).imag),buff=0,color=PINK,stroke_width=6))
        vc=always_redraw(lambda:vec(pa,rot(end),CYAN,7))
        self.add(h5,pg,va,vb,vc)
        self.play(z.animate.set_value(2*PI),run_time=2.0,rate_func=linear)
        label=tx("3∠0° + 4∠90°",35,WHITE,bold=True).move_to([0,-2.94,0])
        out=VGroup(at("X̃ = A exp(jφ)",-3.62,39,CYAN,True),
                   at("3 + j4 = 5∠53,13°",-4.40,42,AMBER,True),
                   at("x(t) = Re{X̃ exp(jωt)}",-5.19,34,WHITE,True),
                   at("Amplitudes pico (no RMS). Frecuencia común.",-6.03,25,MUTED))
        self.play(FadeIn(label),FadeIn(out),run_time=.65);self.wait(6.3)
        self.mark("FIN")

class EP092V3(Base):
    def construct(self):
        self.add(brand("EP092"));self.mark("01_HOOK_XY")
        h=headline("¿Dos ondas dibujan","esta figura?","100 Hz en X · 150 Hz en Y")
        pa,pg=xygrid(1.2,6.15,(0,.65),"X","Y")
        t=ValueTracker(.001)
        tr=always_redraw(lambda:curve(pa,*lissajous(np.linspace(0,max(1e-7,t.get_value()),300),100,150),CYAN,5))
        dot=always_redraw(lambda:point(pa,*lissajous(t.get_value(),100,150),AMBER,.11))
        footer=VGroup(at("No hay un eje de tiempo.",-3.62,42,AMBER,True),at("Cada canal controla una coordenada.",-4.55,33,MUTED))
        self.add(h,pg,tr,dot,footer);self.play(t.animate.set_value(.02),run_time=3.5,rate_func=linear)
        self.wait(1.8)
        self.mark("02_MODO_XY")
        title=headline("Dos tensiones,","un punto móvil","Dos canales frente a t (ms) · modo XY")
        # Same XY output, synchronized independent voltage traces.
        g2,gr1=osc([0,20,10],[-1.15,1.15,1],6.5,1.55,(0,2.82),"","X (V)",[],[])
        g3,gr2=osc([0,20,10],[-1.15,1.15,1],6.5,1.55,(0,.78),"","Y (V)",[(k,str(k)) for k in (0,20)],[])
        a4,gr4=xygrid(1.18,2.9,(0,-2.11),"X","Y")
        self.swap([h,pg,tr,dot,footer],[title,gr1,gr2,gr4])
        sample=ValueTracker(0.0002)
        xw=always_redraw(lambda:curve(g2,np.linspace(0,max(.01,sample.get_value()*1000),200),lissajous(np.linspace(0,max(.00001,sample.get_value()),200),100,150)[0],CYAN,3.7))
        yw=always_redraw(lambda:curve(g3,np.linspace(0,max(.01,sample.get_value()*1000),200),lissajous(np.linspace(0,max(.00001,sample.get_value()),200),100,150)[1],AMBER,3.7))
        xyw=always_redraw(lambda:curve(a4,*lissajous(np.linspace(0,max(.00001,sample.get_value()),240),100,150),PINK,3.6))
        p=always_redraw(lambda:point(a4,*lissajous(sample.get_value(),100,150),AMBER,.075))
        self.add(xw,yw,xyw,p,at("x = A cos(2π fₓ t)",-4.05,36,CYAN,True),
            at("y = B cos(2π fᵧ t + φ)",-4.88,36,AMBER,True),
            at("t parametriza (x(t), y(t)); no es un eje.",-5.78,27,MUTED))
        self.play(sample.animate.set_value(.02),run_time=3.3,rate_func=linear);self.wait(3.4)
        self.mark("03_FASE")
        self.clear();self.add(brand("EP092"));h3=headline("¿Qué cambia si","desfasás las ondas?","Misma frecuencia, amplitud y escala")
        a3,p3=xygrid(1.2,6.0,(0,.6),"X","Y")
        ph=ValueTracker(0);theta=np.linspace(0,2*np.pi,210)
        motion=always_redraw(lambda:curve(a3,np.cos(theta),np.cos(theta+ph.get_value()),CYAN,5))
        note=at("φ = 0°   ·   Recta", -3.55,43,WHITE,True)
        self.add(h3,p3,motion,note)
        self.wait(.9)
        note2=at("φ = 90°   ·   Círculo",-3.55,43,AMBER,True)
        self.play(FadeOut(note),run_time=.18);self.play(ph.animate.set_value(PI/2),run_time=1.85);self.play(FadeIn(note2),run_time=.30)
        self.wait(.8)
        note3=at("φ = 180°   ·   Recta inversa",-3.55,39,WHITE,True)
        self.play(FadeOut(note2),run_time=.18);self.play(ph.animate.set_value(PI),run_time=1.85);self.play(FadeIn(note3),run_time=.30)
        self.play(FadeIn(at("Igual amplitud y escala para círculo ideal (±90°).",-4.48,28,MUTED)),run_time=.4);self.wait(2.1)
        self.mark("04_ELIPSE")
        self.clear();self.add(brand("EP092"));h4=headline("Medí la fase","con esta elipse","Traza centrada y fₓ = fᵧ")
        pa,pg=xygrid(2.5,6.1,(0,.60),"X (V)","Y (V)")
        tt=np.linspace(0,2*np.pi,240);e=curve(pa,2*np.cos(tt),2*np.cos(tt+PI/6),CYAN,4.5)
        self.add(h4,pg)
        self.play(Create(e),run_time=1.3)
        p1,p2=point(pa,0,1,AMBER,.095),point(pa,0,-1,AMBER,.095)
        m1=tx("y₀ = 1 V",29,AMBER,bold=True).next_to(p1,RIGHT,.16);m2=tx("−1 V",29,AMBER,bold=True).next_to(p2,LEFT,.16)
        br=DashedLine(pa.c2p(-2.15,2),pa.c2p(2.15,2),color=PINK,dash_length=.12)
        b=tx("B = 2 V",30,PINK,bold=True).next_to(br,UP,.13)
        self.play(GrowFromCenter(p1),GrowFromCenter(p2),FadeIn(m1,m2),Create(br),FadeIn(b),run_time=.75)
        ratio=VGroup(at("|sen φ| = |y₀| / B = 1/2",-3.67,41,WHITE,True),
                     at("Fase principal: 30°",-4.57,41,AMBER,True),
                     at("El cociente solo no fija signo ni cuadrante.",-5.42,27,MUTED))
        self.play(FadeIn(ratio),run_time=.55);self.wait(5.0)
        self.mark("05_RAZONES")
        self.clear();self.add(brand("EP092"));h5=headline("¿Y si cambian","las frecuencias?","Razones racionales positivas fₓ:fᵧ")
        self.add(h5); graphs=VGroup()
        # Each curve uses the exact approved ratio with zero phase, equal amplitude and axes.
        for i,(p,q) in enumerate([(1,2),(2,3),(3,4)]):
            ax,gr=xygrid(1.2,2.4,(-1.5,2.22-i*2.34),"X","Y")
            tt=np.linspace(0,2*PI,250);f=curve(ax,np.cos(p*tt),np.cos(q*tt),CYAN,3.8)
            txt=tx(f"{p}:{q}",46,AMBER,bold=True).move_to([1.70,2.22-i*2.34,0])
            self.add(gr);self.play(Create(f),FadeIn(txt),run_time=.65);graphs.add(gr,f,txt)
        eq=VGroup(at("fₓ/fᵧ = p/q   ·   T₀ = p/fₓ = q/fᵧ",-4.15,35,WHITE,True),
                  at("p y q: enteros coprimos.",-4.91,28,MUTED),
                  at("100/150 = 2/3  →  T₀ = 20 ms",-5.68,38,AMBER,True))
        self.play(FadeIn(eq),run_time=.6);self.wait(4.6)
        self.mark("06_PYTHON")
        self.clear();self.add(brand("EP092"));h6=headline("Probalo","en Python","Dos canales · misma escala")
        lines=['import numpy as np','import matplotlib.pyplot as plt','t = np.linspace(0, .02, 2000)','x = np.cos(2*np.pi*100*t)','y = np.cos(2*np.pi*150*t)','plt.plot(x, y)','plt.axis("equal")','plt.show()']
        box,code=_code(lines,(2,3,4,6),center=(0,1.66),size=29)
        pa,pg=xygrid(1.18,2.50,(0,-2.30),"X","Y")
        self.add(h6,box,code,pg);self.play(Create(curve(pa,*lissajous(np.linspace(0,.02,500),100,150),CYAN,3.9)),run_time=1.4)
        hl=highlight(box,code,6,6);self.play(Create(hl),FadeIn(at("aspect igual evita deformar la figura.",-4.10,35,AMBER,True)),run_time=.6)
        self.play(FadeIn(at("Verificá 2:3; cambiá la fase y las frecuencias.",-5.02,27,MUTED)),run_time=.4);self.wait(5.0)
        self.mark("FIN")

class EP093V3(Base):
    def construct(self):
        self.add(brand("EP093"));self.mark("01_HOOK_PULSACIONES")
        h=headline("¿Dos tonos crean","cuatro pulsaciones?","440 Hz + 444 Hz · misma amplitud")
        ax,g=osc([0,1,.25],[-2.15,2.15,1],6.9,5.3,(0,.45),"t (s)","Amplitud",[(v,f"{v:g}") for v in (0,.25,.5,.75,1)],[(-2,"−2"),(0,"0"),(2,"2")])
        # Trace actual 4,801 samples of the approved sum, without audible audio.
        t=np.linspace(0,1,4801);start=480;initial=curve(ax,t[:start+1],beat_signal(t[:start+1]),CYAN,1.2);signal=curve(ax,t[start:],beat_signal(t[start:]),CYAN,1.2)
        self.add(h,g,initial,at("x(t)=cos(2π f₁ t)+cos(2π f₂ t)",-3.55,35,WHITE,True))
        self.play(Create(signal),run_time=3.5,rate_func=linear)
        env=2*np.abs(np.cos(PI*4*t))
        upper=curve(ax,t[::12],env[::12],AMBER,3.5);lower=curve(ax,t[::12],-env[::12],AMBER,3.5)
        self.play(Create(upper),Create(lower),FadeIn(at("4 pulsaciones por segundo",-4.63,42,AMBER,True)),run_time=.65)
        self.wait(2.0)
        self.mark("02_PRODUCTO")
        self.clear();self.add(brand("EP093"));h2=headline("¿De dónde sale","la envolvente?","Suma trigonométrica de fases iniciales cero")
        ax,g=osc([0,1,.25],[-2.15,2.15,1],6.9,4.75,(0,.53),"t (s)","Amplitud",[(v,f"{v:g}") for v in (0,.25,.5,.75,1)],[(-2,"−2"),(2,"2")])
        self.add(h2,g,curve(ax,t,beat_product(t),CYAN,1.1))
        env=2*np.abs(np.cos(PI*4*t));up=curve(ax,t[::12],env[::12],AMBER,3.7);dn=curve(ax,t[::12],-env[::12],AMBER,3.7)
        self.play(Create(up),Create(dn),run_time=1.0)
        peak=VGroup(*[point(ax,v,2,PINK,.095) for v in (0,.25,.5,.75,1)])
        self.play(FadeIn(peak),run_time=.4)
        formula=VGroup(at("x(t) = 2 cos(π Δf t) cos(2π f̄ t)",-3.38,36,WHITE,True),
                       at("Δf = |444 − 440| = 4 Hz",-4.18,38,AMBER,True),
                       at("f̄ = (440+444)/2 = 442 Hz",-4.96,34,CYAN,True),
                       at("Envolvente en módulo = 2|cos(π Δf t)|",-5.72,29,MUTED))
        self.play(FadeIn(formula[0]),run_time=.55);self.wait(1.1)
        self.play(FadeIn(formula[1]),FadeIn(formula[2]),FadeIn(formula[3]),run_time=.65);self.wait(4.4)
        self.mark("03_MAPEO")
        self.clear();self.add(brand("EP093"));h3=headline("¿Y si el sonido","representa datos?","Sonificación de un sensor simulado")
        pa,pg=osc([20,30,2],[380,620,40],6.45,4.9,(0,.54),"T (°C)","f (Hz)",[(v,str(v)) for v in (20,25,30)],[(v,str(v)) for v in (400,500,600)])
        T=ValueTracker(20.001)
        tc=always_redraw(lambda:Line(pa.c2p(20,400),pa.c2p(T.get_value(),400+20*(T.get_value()-20)),stroke_width=6,color=CYAN))
        td=always_redraw(lambda:point(pa,T.get_value(),400+20*(T.get_value()-20),AMBER,.11))
        self.add(h3,pg,tc,td)
        self.play(T.animate.set_value(30),run_time=2.5,rate_func=linear)
        maptext=VGroup(at("f(T) = 400 + 20(T − 20)",-3.60,40,WHITE,True),
                       at("20 °C → 400 Hz    30 °C → 600 Hz",-4.48,36,AMBER,True),
                       at("Una asignación elegida, no una medida acústica.",-5.40,27,MUTED))
        self.play(FadeIn(maptext),run_time=.55);self.wait(4.2)
        self.mark("04_FASE_ACUMULADA")
        self.clear();self.add(brand("EP093"));h4=headline("Frecuencia variable","requiere acumular fase","Ventanas de 12 ms · muestras calculadas")
        fs,t,T,f,theta,y=sensor_values()
        # Two 12 ms windows from the actual 8000 samples. The right window is not synthetic extrapolation.
        n=96;wins=[(0,n),(fs-n,fs)]
        groups=[]
        for i,(a,b) in enumerate(wins):
            ax,gr=osc([0,12,4],[-.23,.23,.2],6.5,1.90,(0,2.34-i*2.45),"","",[(v,str(v)) for v in (0,4,8,12)], [(-.2,"−0,2"),(.2,"0,2")])
            tt=(t[a:b]-t[a])*1000;self.add(gr,tx("Inicio ≈ 400 Hz" if i==0 else "Final ≈ 600 Hz",28,AMBER,bold=True).move_to([0,3.57-i*2.45,0]))
            w=curve(ax,tt,y[a:b],CYAN,3.4)
            groups.append(w)
        self.add(h4)
        self.play(Create(groups[0]),Create(groups[1]),run_time=1.65)
        phase=VGroup(at("θ[n] = θ[n−1] + 2π f[n]/fₛ",-2.98,39,WHITE,True),
                    at("y[n] = 0,2 sen θ[n]",-3.84,38,CYAN,True),
                    at("fₛ = 8000 Hz;  θ[−1] = 0",-4.69,32,AMBER,True),
                    at("No usar 2π f(t)t para frecuencia variable.",-5.51,28,MUTED))
        self.play(FadeIn(phase),run_time=.5);self.wait(4.2)
        self.mark("05_PYTHON")
        self.clear();self.add(brand("EP093"));h5=headline("Reproducilo","en Python","Una secuencia de 8000 muestras")
        lines=["import numpy as np","fs = 8000","t = np.arange(fs) / fs","T = 20 + 10*t   # simulada","f = 400 + 20*(T - 20)","theta = 2*np.pi*np.cumsum(f)/fs","y = .2*np.sin(theta)"]
        box,code=_code(lines,(3,4,5,6),center=(0,.78),size=31)
        self.add(h5,box,code)
        hl=highlight(box,code,5,5)
        self.play(Create(hl),run_time=.55);self.wait(1.0)
        self.play(Transform(hl,highlight(box,code,6,6)),FadeIn(at("8000 muestras en 1 s",-3.06,40,CYAN,True)),run_time=.55)
        footer=VGroup(at("θ[−1] = 0  ·  f máx. = 599,975 Hz",-4.0,34,AMBER,True),
                      at("No se genera audio en esta revisión.",-4.93,29,MUTED))
        self.play(FadeIn(footer),run_time=.5);self.wait(4.8)
        self.mark("06_LIMITES")
        self.clear();self.add(brand("EP093"));hh=headline("No es el sonido","físico del sensor","Es una convención de sonificación")
        self.add(hh)
        stage=[("SENSOR SIMULADO","20 a 30 °C",CYAN),("MAPEO ELEGIDO","400 a 600 Hz",AMBER),("SEÑAL NUMÉRICA","0,2 · sen θ[n]",PINK)]
        blocks=[]
        for i,(title,sub,col) in enumerate(stage):
            y=2.6-i*2.02
            rect=RoundedRectangle(width=6.7,height=1.3,corner_radius=.20,stroke_color=col,stroke_width=2.5,fill_color=DARK,fill_opacity=1).move_to([0,y,0])
            item=VGroup(rect,tx(title,30,col,bold=True).move_to([0,y+.24,0]),tx(sub,35,WHITE,bold=True).move_to([0,y-.27,0]));blocks.append(item)
            if i: self.play(GrowArrow(Arrow(blocks[i-1][0].get_bottom(),rect.get_top(),buff=.04,color=MUTED,stroke_width=4)),FadeIn(item),run_time=.6)
            else:self.play(FadeIn(item),run_time=.45)
        self.play(FadeIn(at("Declarar rango, unidades y ley de mapeo.",-4.10,35,AMBER,True)),
                  FadeIn(at("No confundir con medición acústica real.",-5.0,30,MUTED)),run_time=.6);self.wait(5.1)
        self.mark("FIN")
