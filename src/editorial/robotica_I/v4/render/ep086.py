from manim import *
import numpy as np
from math import pi
config.background_color="#071A28"
config.frame_width=9
config.frame_height=16
BG="#071A28"; T="#35E4DE"; A="#FFC66D"; W="#F5F8FA"; M="#9EB2C4"; D="#294455"
L1,L2=.20,.15
P=np.array([.20,.15])
def ik(p,sign=1):
    if sign not in (1,-1): raise ValueError("sign")
    x,y=p
    c=(x*x+y*y-L1**2-L2**2)/(2*L1*L2)
    if abs(c)>1+1e-12: raise ValueError("alcance")
    b=sign*np.arccos(np.clip(c,-1,1))
    a=np.arctan2(y,x)-np.arctan2(L2*np.sin(b),L1+L2*np.cos(b))
    return np.array([a,b])
def fk(q):
    a,b=q
    return np.array([L1*np.cos(a)+L2*np.cos(a+b),L1*np.sin(a)+L2*np.sin(a+b)])
def txt(s,sz=42,col=W,maxw=8.1,font="DejaVu Sans"):
    m=Text(s,font=font,font_size=sz,color=col)
    if m.width>maxw: m.scale_to_fit_width(maxw)
    return m
def line(s,y,sz=40,col=W):
    return txt(s,sz,col).move_to([0,y,0])
def label(s,p,sz=32,col=W):
    return txt(s,sz,col).move_to(p)
def arm(q,o,scale,c=T,op=1.):
    a,b=q; joint=o+scale*np.r_[L1*np.cos(a),L1*np.sin(a),0]; end=o+scale*np.r_[fk(q),0]
    return VGroup(Line(o,joint,color="#03121B",stroke_width=35),Line(joint,end,color="#03121B",stroke_width=31),Line(o,joint,color=c,stroke_width=22),Line(joint,end,color=c,stroke_width=18),
                  Dot(o,radius=.13,color=W),Circle(radius=.16,color=c,fill_color=BG,fill_opacity=1).move_to(joint),
                  Dot(end,radius=.14,color=W)).set_opacity(op)
def axes(o,s,xlim=(-.34,.37),ylim=(-.35,.37)):
    return VGroup(Line(o+s*np.array([xlim[0],0,0]),o+s*np.array([xlim[1],0,0]),stroke_width=2,color=D),
                  Line(o+s*np.array([0,ylim[0],0]),o+s*np.array([0,ylim[1],0]),stroke_width=2,color=D),
                  label("x",o+s*np.array([xlim[1],0,0])+RIGHT*.12,26,M),
                  label("y",o+s*np.array([0,ylim[1],0])+UP*.12,26,M))
class EP086V4(Scene):
    def construct(self):
        head=VGroup(line("INTELLECTA / ROBÓTICA MATEMÁTICA",7.45,26,T),line("EP086 · CINEMÁTICA INVERSA",7.0,31,M),
                    Line([-4.04,6.65,0],[4.04,6.65,0],color=D,stroke_width=2))
        foot=line("CONOCIMIENTO EN MOVIMIENTO", -7.43,22,M)
        self.add(head,foot)
        def change(g):
            print(f"MARK|{self.time:.6f}",flush=True)
            if hasattr(self,"content"):
                self.remove(*[m for m in list(self.mobjects) if m is not head and m is not foot]); self.play(FadeIn(g,shift=UP*.13),run_time=.45)
            else: self.add(g)
            self.content=g
        # 0–8.0: first frame is the actual target and both feasible configurations.
        o=np.array([-2.85,-1.45,0]);s=13.8; end=o+s*np.r_[P,0]
        ax=axes(o,s,(-.03,.36),(-.05,.24))
        qplus=ik(P,1);qminus=ik(P,-1)
        qplusg=arm(qplus,o,s,T);qminusg=arm(qminus,o,s,A)
        target=Circle(radius=.25,color=W,stroke_width=4).move_to(end)
        proj=VGroup(DashedLine(end,[end[0],o[1],0],color=M),DashedLine(end,[o[0],end[1],0],color=M))
        g=VGroup(line("¿Dos posturas, la misma punta?",5.90,53,W),line("¿Qué ángulos necesita el robot?",5.12,34,M),
                 line("P = (0,20; 0,15) m",4.27,42,T),line("f(q) = P   ·   L₁ = 0,20 m   ·   L₂ = 0,15 m",3.47,27,M),ax,proj,qplusg,qminusg,target,
                 label("P",end+RIGHT*.42,36,W),line("Solución 1:  q₁ = 0°    q₂ = +90°", -4.06,37,T),
                 line("Solución 2:  q₁ = 73,74°   q₂ = −90°", -4.85,37,A),
                 line("Mismo punto. Dos posturas del brazo.",-6.02,30,W))
        change(g)
        self.wait(.30)
        # Trace actual arms as they rotate to the exact solutions.
        t=ValueTracker(0)
        dynp=always_redraw(lambda:arm((1-t.get_value())*np.array([-.5,1.05])+t.get_value()*qplus,o,s,T))
        dynm=always_redraw(lambda:arm((1-t.get_value())*np.array([1.7,-1.05])+t.get_value()*qminus,o,s,A))
        self.remove(qplusg,qminusg);self.add(dynp,dynm,target)
        self.play(t.animate.set_value(1),run_time=3.3,rate_func=smooth)
        self.remove(dynp,dynm);self.add(qplusg,qminusg,target)
        self.play(Indicate(target,color=W),run_time=.8)
        self.wait(3.6)
        self.remove(qplusg,qminusg,target)
        # 8–17: reachability: sweep radius and actual IK.
        o=np.array([0,.22,0]);s=10.25
        ring=Annulus(inner_radius=.05*s,outer_radius=.35*s,color=T,fill_color=T,fill_opacity=.17,stroke_width=3).move_to(o)
        r=ValueTracker(.25); theta=.6435011088
        pos=lambda:np.array([r.get_value()*np.cos(theta),r.get_value()*np.sin(theta)])
        def moving():
            p=pos(); dot=Dot(o+s*np.r_[p,0],color=W,radius=.14)
            rad=Line(o,o+s*np.r_[p,0],color=M,stroke_width=3)
            if .05-1e-10<=r.get_value()<=.35+1e-10:
                return VGroup(rad,arm(ik(p,1),o,s,T),dot)
            return VGroup(rad,Cross(dot,stroke_color=A,stroke_width=6),dot.set_color(A))
        dyn=always_redraw(moving)
        status=always_redraw(lambda:line("ALCANZABLE" if .05-1e-10<=r.get_value()<=.35+1e-10 else "SIN SOLUCIÓN IDEAL",-4.58,40,T if .05-1e-10<=r.get_value()<=.35+1e-10 else A))
        g=VGroup(line("¿Puede llegar a cualquier punto?",5.91,49),line("Giro libre ideal · zona interior no alcanzable",5.12,30,M),axes(o,s),ring,
                 line("|L₁ − L₂| ≤ r ≤ L₁ + L₂",-5.36,42,W),line("0,05 m ≤ r ≤ 0,35 m",-6.18,42,A))
        change(g);self.add(dyn,status)
        self.play(r.animate.set_value(.39),run_time=2.4,rate_func=linear)
        self.wait(.65)
        self.play(r.animate.set_value(.035),run_time=2.8,rate_func=linear)
        self.wait(.65)
        self.play(r.animate.set_value(.25),run_time=1.6)
        self.remove(dyn,status)
        # 17–24: cosine law triangle.
        o=np.array([-2.55,-1.05,0]);s=14.3; elbow=o+s*np.r_[L1,0,0]; end=o+s*np.r_[P,0]
        diag=Line(o,end,color=W,stroke_width=5)
        g=VGroup(line("Primero: calculá q₂",5.9,55),line("Ley de cosenos · triángulo de posiciones",5.05,33,M),axes(o,s,(-.03,.31),(-.045,.24)),
                 arm(qplus,o,s,T),diag,label("L₁ = 0,20 m",(o+elbow)/2+DOWN*.42,28,T),
                 label("L₂ = 0,15 m",(elbow+end)/2+RIGHT*.91,28,T),label("r = 0,25 m",(o+end)/2+UP*.83+LEFT*.28,29,W),
                 label("q₂",elbow+RIGHT*.52+UP*.35,34,A),Arc(radius=.55,start_angle=0,angle=PI/2,arc_center=elbow,color=A,stroke_width=5),
                 line("r² = x² + y²",-2.93,40,W))
        change(g)
        f1=line("c₂ = (x² + y² − L₁² − L₂²) / (2L₁L₂)",-4.0,42,W)
        f2=line("q₂ = ±arccos(c₂),   |c₂| ≤ 1",-4.92,43,T)
        f3=line("Ejemplo: c₂ = 0 → q₂ = ±90°",-6.08,45,A)
        self.play(Write(f1),run_time=1.8);self.play(FadeIn(f2,shift=UP*.2),run_time=1.0);self.play(FadeIn(f3),run_time=.7);g.add(f1,f2,f3);self.wait(3.5)
        # 24–32: graphical angular subtraction.
        o=np.array([-2.4,-1.25,0]);s=14.0; end=o+s*np.r_[P,0]
        b=qminus[1];a=qminus[0]; e=o+s*np.r_[L1*np.cos(a),L1*np.sin(a),0]
        diag=Line(o,end,color=W,stroke_width=4)
        g=VGroup(line("Después: calculá q₁",5.9,52),line("Con el segundo ángulo, calculá el primero",5.08,33,M),
                 axes(o,s,(-.03,.33),(-.05,.24)),arm(qminus,o,s,A),diag,
                 Arc(radius=.72,start_angle=0,angle=theta,arc_center=o,color=T,stroke_width=5),
                 Arc(radius=1.05,start_angle=0,angle=a,arc_center=o,color=A,stroke_width=5),
                 Arc(radius=1.35,start_angle=a,angle=theta-a,arc_center=o,color=W,stroke_width=5),
                 label("α",o+np.array([.90,.25,0]),31,T),label("q₁",o+np.array([.30,.98,0]),34,A),label("β",o+np.array([1.2,1.25,0]),30,W),
                 line("q₁ = α − β",-2.95,49,A))
        change(g)
        f1=line("α = atan2(y, x)",-3.83,41,T)
        f2=line("β = atan2(L₂ sin q₂, L₁ + L₂ cos q₂)",-4.78,41,W)
        f3=line("Usá la misma rama de q₂.",-6.03,38,M)
        self.play(Write(f1),run_time=1.2);self.play(Write(f2),run_time=2);self.play(FadeIn(f3),run_time=.5);g.add(f1,f2,f3);self.wait(3.8)
        # 32–40: actual moving example and both branches tracing same endpoints.
        o=np.array([-2.8,-1.1,0]);s=13.2
        u=ValueTracker(0)
        pfn=lambda: .25*np.array([np.cos(theta+.24*np.sin(2*PI*u.get_value())),np.sin(theta+.24*np.sin(2*PI*u.get_value()))])
        arms=always_redraw(lambda:VGroup(arm(ik(pfn(),1),o,s,T),arm(ik(pfn(),-1),o,s,A),Circle(radius=.24,color=W).move_to(o+s*np.r_[pfn(),0])))
        pth=TracedPath(lambda:o+s*np.r_[pfn(),0],stroke_width=4,stroke_color=W)
        g=VGroup(line("Dos ramas. Una misma trayectoria.",5.85,47),line("En el interior del alcance ideal",5.06,33,M),
                 axes(o,s,(-.03,.34),(-.04,.27)),line("Al volver a P:",-3.35,30,M),line("Rama +: (0°, 90°)",-4.10,42,T),
                 line("Rama −: (73,74°, −90°)",-4.94,42,A),line("Al regresar a P, ambas coinciden.",-6.06,35,W))
        change(g);self.add(pth,arms)
        self.play(u.animate.set_value(1),run_time=5.2,rate_func=linear)
        self.wait(1.8);self.remove(pth,arms)
        # 40–52: preserved exact prior code and numerical FK.
        g=VGroup(line("Verificá ambas ramas con Python",5.90,45),line("Con L₁ = 0,20 y L₂ = 0,15 · fk del EP085",5.13,30,M))
        code=[
            "def ik(p, sign=1):",
            "    if sign not in (1,-1):",
            "        raise ValueError('sign')",
            "    x,y=p",
            "    c=(x*x+y*y-L1**2-L2**2)",
            "    c=c/(2*L1*L2)",
            "    if abs(c)>1+1e-12:",
            "        raise ValueError('alcance')",
            "    b=sign*np.arccos(np.clip(c,-1,1))",
            "    a=np.arctan2(y,x)-np.arctan2(",
            "        L2*np.sin(b),L1+L2*np.cos(b))",
            "    return np.array([a,b])",
            "",
            "print(fk(ik([.20,.15],1)))",
            "print(fk(ik([.20,.15],-1)))"
        ]
        rows=VGroup()
        for i,x in enumerate(code):
            if not x: continue
            ind=len(x)-len(x.lstrip()); m=txt(x.lstrip(),33,T if i in [0,11,13,14] else W,font="DejaVu Sans Mono",maxw=7.7-ind*.095)
            m.move_to([-3.86+ind*.095+m.width/2,3.55-i*.46,0]); rows.add(m)
        box=RoundedRectangle(width=8.15,height=rows.height+.35,corner_radius=.12,stroke_color=D,fill_color=BG,fill_opacity=1).move_to([0,rows.get_center()[1],0])
        g.add(box);change(g)
        self.play(LaggedStart(*[FadeIn(x,shift=RIGHT*.1) for x in rows],lag_ratio=.12),run_time=4.5);g.add(rows)
        out=line("Ambas: [0.20  0.15] m",-4.9,42,A)
        answer=line("Mismo punto; distintas coordenadas articulares.",-6.03,31,W)
        self.play(FadeIn(out,shift=UP*.2),run_time=.7);self.play(FadeIn(answer),run_time=.5);g.add(out,answer);self.wait(5);print(f"MARK|{self.time:.6f}",flush=True)
