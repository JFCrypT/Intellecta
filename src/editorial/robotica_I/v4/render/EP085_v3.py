"""EP085 v3 · revisión preliminar integral (muda). Cinemática directa ideal 2R."""
from manim import *
import numpy as np
import pathlib
config.frame_width=9; config.frame_height=16
config.pixel_width=1080; config.pixel_height=1920; config.frame_rate=30
config.background_color="#071A28"
BG="#071A28"; CYAN="#35E4DE"; AMBER="#FFC66D"; WHITE="#F5F8FA"
MUTED="#98B4C4"; GRID="#25424F"; PINK="#F398D7"; DARK="#0C2635"; SHADOW="#03121B"
L1,L2=.20,.15
ORIGIN=np.array([-3.10,-2.0,0.]); SCALE=18.4

def xy(x,y): return ORIGIN+SCALE*np.array([x,y,0.])
def fk(q):
    """q in radians; return elbow and endpoint in metres."""
    a,b=q
    elbow=L1*np.array([np.cos(a),np.sin(a)])
    tip=elbow+L2*np.array([np.cos(a+b),np.sin(a+b)])
    return elbow,tip
def fkdeg(a,b): return fk(np.deg2rad([a,b]))
def tx(s,size=35,color=WHITE,w=7.55,bold=False,font="DejaVu Sans"):
    t=Text(s,font=font,font_size=size,color=color,weight="BOLD" if bold else "NORMAL")
    if t.width>w: t.scale(w/t.width)
    return t
def at(s,y,size=35,c=WHITE,bold=False,w=7.55): return tx(s,size,c,w,bold).move_to([0,y,0])
def headline(a,b,sub=None):
    out=VGroup(at(a,6.16,52,WHITE,True),at(b,5.33,60,WHITE,True))
    if sub: out.add(at(sub,4.50,31,MUTED))
    return out
def axis_grid():
    g=VGroup()
    for x in np.arange(0,.36,.05):
        g.add(Line(xy(x,-.035),xy(x,.31),color=GRID,stroke_width=1,stroke_opacity=.48))
    for y in np.arange(0,.31,.05):
        g.add(Line(xy(-.015,y),xy(.37,y),color=GRID,stroke_width=1,stroke_opacity=.48))
    a=Arrow(xy(-.025,0),xy(.38,0),buff=0,color=MUTED,stroke_width=2,max_tip_length_to_length_ratio=.035)
    b=Arrow(xy(0,-.045),xy(0,.34),buff=0,color=MUTED,stroke_width=2,max_tip_length_to_length_ratio=.035)
    g.add(a,b,tx("x",27,MUTED).next_to(a,RIGHT,.06),tx("y",27,MUTED).move_to(xy(-.017,.325)))
    return g
def joint(p,c,r=.20):
    return VGroup(Circle(r+.10,stroke_width=0,fill_color=SHADOW,fill_opacity=1).move_to(p),
                  Circle(r+.025,stroke_width=3,stroke_color=c,fill_color=DARK,fill_opacity=1).move_to(p),Dot(p,radius=r*.48,color=c))
def arm(a,b):
    E,P=fkdeg(a,b); E=xy(*E); P=xy(*P)
    lines=[]
    for x,y,c in [(ORIGIN,E,CYAN),(E,P,AMBER)]:
        lines.extend([Line(x,y,stroke_color=SHADOW,stroke_width=44),Line(x,y,stroke_color=c,stroke_width=29),
                      Line(x,y,stroke_color=WHITE,stroke_width=3,stroke_opacity=.8)])
    for p,c,r in [(ORIGIN,CYAN,.23),(E,WHITE,.21),(P,AMBER,.155)]: lines.append(joint(p,c,r))
    u=(P-E)/np.linalg.norm(P-E); n=np.r_[-u[1],u[0],0]
    for sig in [-1,1]: lines.append(Line(P-u*.12+n*sig*.18,P+u*.12+n*sig*.18,stroke_width=5,color=AMBER))
    return VGroup(*lines)
def arc_angle(p,a,b,color,r,lab):
    if abs(b)<.5: return VGroup()
    m=np.deg2rad(a+b/2); start=np.deg2rad(a); ang=np.deg2rad(b)
    arc=Arc(radius=r,start_angle=start,angle=ang,arc_center=p,stroke_width=3,color=color)
    pos=p+(r+.30)*np.array([np.cos(m),np.sin(m),0])
    if lab=="q₁": pos+=UP*.60
    if lab=="q₂" and abs(b)<35: pos+=UP*(.37 if b>0 else -.37)
    return VGroup(arc,tx(lab,32,color,bold=True).move_to(pos))
def q_arcs(a,b):
    E=xy(*fkdeg(a,b)[0]);return VGroup(arc_angle(ORIGIN,0,a,CYAN,.7,"q₁"),arc_angle(E,a,b,AMBER,.75,"q₂"))
def arm_lengths(a,b):
    E,P=map(lambda z:xy(*z),fkdeg(a,b)); g=VGroup()
    for p,q,s,c,dist in [(ORIGIN,E,"L₁ = 0,20 m",CYAN,-.64),(E,P,"L₂ = 0,15 m",AMBER,1.18)]:
        v=(q-p)/np.linalg.norm(q-p);n=np.r_[-v[1],v[0],0]
        g.add(tx(s,29,c,2.15,True).move_to((p+q)/2+n*dist))
    return g
def target_point(P):
    return VGroup(Circle(.33,color=PINK,stroke_width=3).move_to(P),
      Circle(.48,color=PINK,stroke_width=1.5,stroke_opacity=.55).move_to(P),
      Line(P+LEFT*.15,P+RIGHT*.15,color=PINK,stroke_width=2),
      Line(P+DOWN*.15,P+UP*.15,color=PINK,stroke_width=2))
def eqs():
    return VGroup(at("x = L₁ cos q₁ + L₂ cos(q₁ + q₂)",-3.62,34,CYAN,True,7.0),
                  at("y = L₁ sen q₁ + L₂ sen(q₁ + q₂)",-4.47,34,AMBER,True,7.0))
def projections(a,b):
    E,P=fkdeg(a,b); o=ORIGIN; B=xy(*E); T=xy(*P)
    bx=xy(E[0],0); tx_=xy(P[0],0); by=xy(0,E[1]); ty=xy(0,P[1])
    # Per-segment component projections with slight pixel offset to distinguish them.
    g=VGroup()
    for p,q,c in [(B,bx,CYAN),(T,tx_,AMBER),(B,by,CYAN),(T,ty,AMBER)]:
        g.add(DashedLine(p,q,dash_length=.11,stroke_width=2.2,color=c,stroke_opacity=.78))
    for p,q,c in [(o,bx,CYAN),(bx,tx_,AMBER),(o,by,CYAN),(by,ty,AMBER)]:
        g.add(Line(p,q,stroke_width=7.0,color=c))
    return g
def exact_proj(P):
    return VGroup(DashedLine(P,xy(.20,0),color=PINK,dash_length=.13,stroke_width=2.7),
            DashedLine(P,xy(0,.15),color=PINK,dash_length=.13,stroke_width=2.7),
            tx("20 cm",30,WHITE,bold=True).next_to(xy(.20,0),DOWN,.18),
            tx("15 cm",30,WHITE,bold=True).move_to([-2.50,P[1]+.33,0]))
def brand():
    return VGroup(tx("I N T E L L E C T A",24,CYAN,bold=True).move_to([-2.65,7.18,0]),
                  tx("EP085  /  ROBÓTICA",20,MUTED,3.6).move_to([2.27,7.18,0]))
class EP085V4(Scene):
    def mark(self,label):print(f"MARK|{label}|{self.time:.6f}",flush=True)
    def construct(self):
        self.mark("01_HOOK")
        g=axis_grid(); b=brand()
        title=headline("¿Dónde termina","el brazo?","Brazo plano · dos articulaciones rotacionales")
        a=ValueTracker(45); q=ValueTracker(-70)
        endpoint=lambda:xy(*fkdeg(a.get_value(),q.get_value())[1])
        moving=always_redraw(lambda:arm(a.get_value(),q.get_value()))
        arcs=always_redraw(lambda:q_arcs(a.get_value(),q.get_value()))
        goal=xy(.20,.15); target=target_point(goal); tl=tx("¿aquí?",32,PINK,bold=True).next_to(target,UR,.12)
        path=TracedPath(endpoint,stroke_width=4.5,stroke_color=AMBER,stroke_opacity=.65)
        initial=VGroup(at("Ángulo de base · Ángulo de codo",-3.70,33,MUTED),at("Mirá la punta…",-4.55,45,AMBER,True))
        self.add(g,b,title,target,tl,path,moving,arcs,initial)
        self.play(a.animate.set_value(0),q.animate.set_value(90),run_time=2.65,rate_func=linear)
        pr=exact_proj(goal)
        payoff=VGroup(at("La posición de la punta",-3.70,34,MUTED),at("(20 cm, 15 cm)",-4.60,55,AMBER,True))
        self.play(FadeOut(tl),Create(pr[0]),Create(pr[1]),FadeIn(pr[2]),FadeIn(pr[3]),ReplacementTransform(initial,payoff),run_time=.65)
        self.wait(2.5)
        # 2. Joint-angle convention, two fixed links and relative angle.
        self.mark("02_ANGULOS")
        title2=headline("¿Y si solo giro","la base?","El ángulo del codo queda en 90°.")
        hold=VGroup(at("q₁ cambia",-3.65,42,CYAN,True),at("q₂ = 90°",-4.42,44,AMBER,True))
        self.play(ReplacementTransform(title,title2),FadeOut(pr),FadeOut(path),target.animate.set_opacity(.45),ReplacementTransform(payoff,hold),run_time=.65)
        self.play(a.animate.set_value(30),run_time=2.0)
        self.wait(.4)
        next_title=headline("El segundo giro","es relativo","q₁: eje x   |   q₂: primer eslabón")
        E=xy(*fkdeg(30,90)[0]); ext=DashedLine(E,E+1.48*np.array([np.cos(PI/6),np.sin(PI/6),0]),color=CYAN,stroke_width=3,dash_length=.10)
        lens=always_redraw(lambda:arm_lengths(a.get_value(),q.get_value()))
        angle=VGroup(at("Orientación absoluta del segundo eslabón",-3.65,30,MUTED),
                     at("φ = q₁ + q₂",-4.45,48,AMBER,True),at("30° + 90° = 120°",-5.30,35,WHITE))
        self.play(ReplacementTransform(title2,next_title),FadeOut(hold),FadeOut(target),Create(ext),FadeIn(lens),FadeIn(angle),run_time=.70)
        self.wait(4.1)
        # 3. Component sums: demonstrate separately on a first-quadrant pose.
        self.mark("03_PROYECCIONES")
        title3=headline("La geometría","lo predice","Cinemática directa · Modelo plano ideal 2R")
        self.play(ReplacementTransform(next_title,title3),FadeOut(ext),FadeOut(angle),FadeOut(lens),q.animate.set_value(45),run_time=1.20)
        comps=projections(30,45)
        f=eqs()
        self.play(Create(comps),run_time=1.0)
        self.play(FadeIn(f[0],shift=UP*.12),run_time=.65)
        self.wait(1.7)
        self.play(FadeIn(f[1],shift=UP*.12),run_time=.65)
        map_eq=at("p = f(q)   ·   q = (q₁, q₂)",-5.36,37,WHITE,True)
        self.play(FadeIn(map_eq),run_time=.40)
        self.wait(3.6)
        # 4. Exact worked example, coordinates and end-effector orientation.
        self.mark("04_EJEMPLO")
        title4=headline("Probemos","con 0° y 90°","L₁ = 0,20 m   ·   L₂ = 0,15 m")
        self.play(FadeOut(title3),FadeIn(title4),FadeOut(comps),FadeOut(map_eq),a.animate.set_value(0),q.animate.set_value(90),run_time=1.5)
        self.play(Create(exact:=exact_proj(goal)),run_time=.7)
        fx=at("x = 0,20·1 + 0,15·0 = 0,20 m",-3.62,34,CYAN,True)
        fy=at("y = 0,20·0 + 0,15·1 = 0,15 m",-4.47,34,AMBER,True)
        p=at("p = (0,20; 0,15) m",-5.30,40,WHITE,True)
        orient=at("φ = q₁ + q₂ = 90°",-6.02,30,MUTED)
        self.play(ReplacementTransform(f[0],fx),ReplacementTransform(f[1],fy),run_time=.7)
        self.play(FadeIn(p),FadeIn(orient),run_time=.5)
        self.wait(4.1)
        # 5. Reproduce with the approved Python example (radian input, positions in m).
        self.mark("05_PYTHON")
        title5=headline("Ahora calculalo","en Python","La misma cinemática con NumPy")
        self.play(ReplacementTransform(title4,title5),FadeOut(g,moving,arcs,exact,fx,fy,p,orient),run_time=.6)
        lines=["import numpy as np","L1,L2 = 0.20,0.15","def fk(q):","    a,b = q",
               "    x=L1*np.cos(a)+L2*np.cos(a+b)",
               "    y=L1*np.sin(a)+L2*np.sin(a+b)","    return np.array([x,y])",
               "q=np.deg2rad([0,90])","print(fk(q))"]
        code=VGroup()
        for i,s in enumerate(lines):
            c=CYAN if i in (0,2,7) else AMBER if i in (4,5,8) else WHITE
            indent=len(s)-len(s.lstrip())
            r=tx(s.lstrip(),35,c,w=7.10-.14*indent,font="DejaVu Sans Mono"); code.add(r)
        code.arrange(DOWN,buff=.28,aligned_edge=LEFT)
        for row,s in zip(code,lines):
            row.shift(RIGHT*.12*(len(s)-len(s.lstrip())))
        code.move_to([-.15,.55,0])
        panel=RoundedRectangle(width=7.65,height=code.height+.60,corner_radius=.17,
            stroke_color=GRID,stroke_width=2,fill_color=DARK,fill_opacity=1).move_to(code)
        rad=at("q = (0, π/2) rad",-3.27,43,CYAN,True)
        guidance=at("Convertí los grados antes de seno y coseno.",-4.05,30,MUTED)
        result=at("Salida: [0.2  0.15] m",-5.17,44,AMBER,True)
        self.play(FadeIn(panel),FadeIn(code),run_time=.55)
        def hl(i,j):
            y=(code[i].get_top()[1]+code[j].get_bottom()[1])/2
            return RoundedRectangle(width=7.28,height=code[i].get_top()[1]-code[j].get_bottom()[1]+.20,corner_radius=.10,
                                     color=AMBER,stroke_width=3).move_to([panel.get_center()[0],y,0])
        highlight=hl(4,5)
        self.play(Create(highlight),run_time=.45)
        self.wait(1.4)
        self.play(Transform(highlight,hl(7,7)),FadeIn(rad),FadeIn(guidance),run_time=.65)
        self.wait(1.4)
        self.play(Transform(highlight,hl(8,8)),FadeIn(result),run_time=.6)
        self.wait(3.0)
        # 6. Geometric trajectory vs inverse and dynamics.
        self.mark("06_TRAYECTORIA")
        title6=headline("De los ángulos","a una trayectoria","Cada par q₁, q₂ produce una posición")
        self.play(ReplacementTransform(title5,title6),FadeOut(panel,code,highlight,rad,guidance,result),FadeIn(g,moving,arcs),run_time=.6)
        a.set_value(0);q.set_value(90)
        trace=TracedPath(endpoint,stroke_width=5,stroke_color=PINK,stroke_opacity=.8)
        self.add(trace)
        tf=at("p(t) = f(q(t))",-3.63,41,WHITE,True)
        self.play(FadeIn(tf),a.animate.set_value(40),q.animate.set_value(60),run_time=1.40,rate_func=linear)
        self.play(a.animate.set_value(20),q.animate.set_value(115),run_time=1.30,rate_func=linear)
        self.play(a.animate.set_value(50),q.animate.set_value(20),run_time=1.30,rate_func=linear)
        inv=at("Directa: ángulos → posición",-4.45,32,CYAN,True)
        inv2=at("Inversa: posición → ángulos posibles",-5.22,31,AMBER,True)
        self.play(FadeIn(inv),FadeIn(inv2),run_time=.45)
        self.wait(2.1)
        limits=VGroup(at("Esto es geometría, no dinámica.",-3.64,37,WHITE,True),
                     at("No modela fuerzas ni pares de motores.",-4.46,30,MUTED),
                     at("Tampoco predice precisión ni seguimiento real.",-5.15,30,MUTED))
        self.play(FadeOut(tf,inv,inv2),FadeIn(limits),run_time=.65)
        self.wait(2.1)
        self.mark("FIN")
