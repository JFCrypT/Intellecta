from manim import *
import numpy as np

config.frame_width=9
config.frame_height=16
config.background_color='#071A28'
BG='#071A28'; CYAN='#35E4DE'; AMBER='#FFC66D'; W='#F5F7FA'; MUTED='#A7BAC3'; GRID='#294757'
L1,L2=.20,.15
qd=np.array([.1,.2])
A=np.array([.16,.10]); B=np.array([.22,.08])
def P(q):
    a,b=q
    p1=L1*np.array([np.cos(a),np.sin(a)])
    p2=p1+L2*np.array([np.cos(a+b),np.sin(a+b)])
    return p1,p2
def J(q):
    a,b=q
    return np.array([[-L1*np.sin(a)-L2*np.sin(a+b),-L2*np.sin(a+b)],
                     [L1*np.cos(a)+L2*np.cos(a+b),L2*np.cos(a+b)]])
def fk(q):return P(q)[1]
def ik(p):
    x,y=p; c=(x*x+y*y-L1*L1-L2*L2)/(2*L1*L2)
    b=np.arccos(np.clip(c,-1,1))
    a=np.arctan2(y,x)-np.arctan2(L2*np.sin(b),L1+L2*np.cos(b))
    return np.array([a,b])
def T(s,size=37,c=W,w=8.1, font='DejaVu Sans',weight=NORMAL):
    t=Text(s,font=font,font_size=size,color=c,weight=weight)
    if t.width>w:t.scale(w/t.width)
    return t
def at(s,y,size=37,c=W,w=8.1):return T(s,size,c,w).move_to([0,y,0])
def arrow(a,b,c=CYAN,stroke=7):
    if np.linalg.norm(b-a)<1e-8:return Dot(a,radius=.035,color=c)
    return Arrow(a,b,buff=0,color=c,stroke_width=stroke,tip_length=.24,max_tip_length_to_length_ratio=.35)
def xy(o,s,x,y):return o+s*np.array([x,y,0])
def axes(o,s=14,ymin=-.10,ymax=.30):
    g=VGroup()
    for x in np.arange(0,.36,.05):
        g.add(Line(xy(o,s,x,ymin),xy(o,s,x,ymax),color=GRID,stroke_width=1))
    for y in np.arange(ymin,ymax+.001,.05):
        g.add(Line(xy(o,s,-.05,y),xy(o,s,.39,y),color=GRID,stroke_width=1))
    g.add(arrow(xy(o,s,-.05,0),xy(o,s,.40,0),MUTED,2),
          arrow(xy(o,s,0,ymin),xy(o,s,0,ymax+.02),MUTED,2),
          T('x',23,MUTED).next_to(xy(o,s,.40,0),RIGHT,.05),
          T('y',23,MUTED).next_to(xy(o,s,0,ymax+.02),UP,.05))
    return g
def arm(q,o,s=14,labels=True):
    p,b=P(q); k=o+s*np.r_[p,0]; e=o+s*np.r_[b,0]
    g=VGroup()
    for x,y,c in [(o,k,CYAN),(k,e,AMBER)]:
        g.add(Line(x,y,color=GRID,stroke_width=40),Line(x,y,color=c,stroke_width=24))
    for x in [o,k,e]:
        g.add(Circle(radius=.15,color=W,fill_color=BG,fill_opacity=1,stroke_width=3).move_to(x),Dot(x,radius=.04,color=W))
    if labels:
        for x,y,lab,c in [(o,k,'L₁',CYAN),(k,e,'L₂',AMBER)]:
            n=y-x;n/=np.linalg.norm(n);g.add(T(lab,25,c).move_to((x+y)/2+.30*np.array([-n[1],n[0],0])))
    return g
def tip(q,o,s=14):return o+s*np.r_[fk(q),0]
def v_arrow(q,o,s=14):
    p=tip(q,o,s);v=J(q)@qd
    return arrow(p,p+23*np.r_[v,0],W)
def dotq(q):return f'q₁ = {q[0]*180/PI:.0f}°     q₂ = {q[1]*180/PI:.0f}°'
class JacobianoV4(Scene):
    def section(self,n,name):
        print(f'MARK {n} {self.time:.6f} {name}',flush=True)
        self.clear()
        bar=Line([-4.00,7.15,0],[4.00,7.15,0],color=GRID,stroke_width=2)
        brand=T('I  INTELLECTA',25,CYAN,4,weight=BOLD).move_to([-2.7,7.52,0])
        ep=T(f'EP087  /  {n:02d}',21,MUTED).move_to([2.95,7.52,0])
        footer=at('CONOCIMIENTO EN MOVIMIENTO',-7.50,19,MUTED)
        self.add(bar,brand,ep,footer)
    def lines(self,texts,ys,sizes=None,cols=None):
        return VGroup(*[at(t,y,sz,c) for t,y,sz,c in zip(texts,ys,sizes or [32]*len(texts),cols or [W]*len(texts))])
    def construct(self):
        # 1: phenomena first; instantaneous vector field vs actual animation guide.
        self.section(1,'Gancho y fenómeno')
        self.add(at('¿Puede perder una dirección',6.48,46),at('sin que falle el motor?',5.55,46,CYAN))
        o=np.array([-2.8,-1.1,0]);s=15
        t=ValueTracker(1.2); q=lambda:(0,t.get_value())
        self.add(axes(o,s),always_redraw(lambda:arm(q(),o,s)),always_redraw(lambda:v_arrow(q(),o,s)))
        self.add(always_redraw(lambda:at(dotq(q()),-3.02,34,AMBER)))
        self.add(at('Jacobiano y singularidades · 2R',-4.02,30,MUTED),at('L₁ = 0,20 m  •  L₂ = 0,15 m',-4.66,30))
        self.add(at('Barrido de configuraciones; vector blanco:',-5.38,26,MUTED),at('v para dq/dt = (0,1; 0,2) rad/s',-5.85,26,MUTED))
        self.play(t.animate.set_value(0),run_time=3,rate_func=smooth)
        p=tip((0,0),o,s)
        x=arrow(p,p+.67*RIGHT,AMBER);cross=VGroup(Line(p+.47*RIGHT+.15*UP,p+.77*RIGHT+.15*DOWN,color=AMBER,stroke_width=4),Line(p+.47*RIGHT+.15*DOWN,p+.77*RIGHT+.15*UP,color=AMBER,stroke_width=4))
        self.play(GrowArrow(x),Create(cross),GrowArrow(arrow(p,p+DOWN*.92,CYAN)),FadeIn(at('Solo velocidad transversal instantánea',-6.35,34,CYAN)),run_time=.7)
        self.wait(2.6)
        # 2: differential mapping, exact source matrix and columns
        self.section(2,'Construcción del Jacobiano')
        self.add(at('Velocidad de la punta',6.45,45,CYAN),at('Derivá la cinemática directa',5.6,34),at('q₁ absoluto · q₂ relativo',4.96,26,MUTED))
        o=np.array([-2.8,-.25,0]);s=14
        tt=ValueTracker(.75);q=lambda:(.18,tt.get_value())
        self.add(axes(o,s,-.10,.3))
        self.add(always_redraw(lambda:arm(q(),o,s)),always_redraw(lambda:v_arrow(q(),o,s)))
        self.play(tt.animate.set_value(1.35),run_time=2.2,rate_func=linear)
        self.play(FadeIn(at('dp/dt = J(q) dq/dt',-2.30,40,CYAN)),run_time=.7)
        self.play(FadeIn(at('J(q) = ∂(x,y)/∂(q₁,q₂)',-3.10,32)),run_time=.5)
        m1=T('−L₁s₁ − L₂s₁₂',30,CYAN);m2=T('−L₂s₁₂',30,AMBER)
        m3=T(' L₁c₁ + L₂c₁₂',30,CYAN);m4=T(' L₂c₁₂',30,AMBER)
        cells=VGroup(m1.move_to([-1.80,-4.02,0]),m2.move_to([1.85,-4.02,0]),m3.move_to([-1.80,-4.66,0]),m4.move_to([1.85,-4.66,0]))
        brackets=VGroup(Line([-3.75,-3.7,0],[-3.75,-4.98,0],color=W),Line([-3.75,-3.7,0],[-3.49,-3.7,0],color=W),Line([-3.75,-4.98,0],[-3.49,-4.98,0],color=W),Line([3.75,-3.7,0],[3.75,-4.98,0],color=W),Line([3.75,-3.7,0],[3.49,-3.7,0],color=W),Line([3.75,-4.98,0],[3.49,-4.98,0],color=W))
        matrix=VGroup(cells,brackets)
        self.play(FadeIn(matrix),run_time=.7)
        self.add(at('s₁ = sin q₁    c₁ = cos q₁',-5.50,29),at('s₁₂ = sin(q₁+q₂)    c₁₂ = cos(q₁+q₂)',-6.12,29),at('columna 1: q₁  •  columna 2: q₂',-6.78,27,MUTED))
        self.wait(3.3)
        # 3: exact numerical example
        self.section(3,'Ejemplo numérico')
        self.add(at('Dos articulaciones',6.5,45),at('una velocidad cartesiana',5.55,40,CYAN))
        o=np.array([-2.8,-.5,0]);s=14
        self.add(axes(o,s),arm((0,PI/2),o,s))
        p=tip((0,PI/2),o,s);v=J((0,PI/2))@qd
        vx=p+23*np.array([v[0],0,0]);end=p+23*np.r_[v,0]
        self.play(GrowArrow(arrow(p,vx,CYAN)),GrowArrow(arrow(vx,end,AMBER)),run_time=.9)
        self.play(GrowArrow(arrow(p,end,W)),run_time=.9)
        self.add(T('vₓ',26,CYAN).next_to((p+vx)/2,DOWN,.12),T('vᵧ',26,AMBER).next_to((vx+end)/2,LEFT,.10))
        self.play(FadeIn(at('q₁ = 0°     q₂ = 90°',-2.40,35,AMBER)),run_time=.5)
        self.play(FadeIn(at('dq₁/dt = 0,1   dq₂/dt = 0,2 rad/s',-3.30,33)),run_time=.5)
        self.add(at('J = [−0,15  −0,15;  0,20  0]',-4.20,30,MUTED))
        self.play(FadeIn(at('vₓ = −0,045 m/s',-5.2,41,CYAN)),FadeIn(at('vᵧ = 0,020 m/s',-6.1,41,AMBER)),run_time=.7)
        self.wait(4.0)
        # 4: singularity rehook, actual basis directions, determinant
        self.section(4,'Singularidad y regancho')
        self.add(at('¿Y si se alinean?',6.5,48,CYAN),at('Las dos columnas se vuelven colineales.',5.55,31),at('Elipse de velocidades: ||dq/dt|| ≤ 1 rad/s',4.87,27,MUTED))
        o=np.array([-2.8,-.8,0]);s=14
        theta=ValueTracker(PI/2);q=lambda:(0.,theta.get_value())
        self.add(axes(o,s,-.12,.3),always_redraw(lambda:arm(q(),o,s)))
        def columns():
            p=tip(q(),o,s);j=J(q())
            # half-scale basis arrows, directions exactly J columns.
            return VGroup(arrow(p,p+5.2*np.r_[j[:,0],0],CYAN),arrow(p,p+5.2*np.r_[j[:,1],0],AMBER))
        def velocity_set():
            p=tip(q(),o,s);j=J(q())
            # Boundary of the image of the unit joint-velocity disk.
            ts=np.linspace(0,2*PI,81);pts=[p+5.2*np.r_[j@np.array([np.cos(t),np.sin(t)]),0] for t in ts]
            poly=VMobject(stroke_color=CYAN,stroke_width=3,fill_color=CYAN,fill_opacity=.1)
            return poly.set_points_as_corners(pts)
        self.add(always_redraw(velocity_set),always_redraw(columns))
        def angle_rank_label():
            deg=float(theta.get_value()*180/PI)
            singular=abs(np.sin(theta.get_value()))<1e-10
            if singular:
                angle='= 0°' if abs(deg)<1e-6 else '= 180°'
            elif deg<0.5:
                angle='→ 0° (sin llegar)'
            elif deg>179.5:
                angle='→ 180° (sin llegar)'
            else:
                angle=f'= {deg:.1f}°'
            return at('q₁ = 0°    q₂ '+angle+'    ·    rango '+str(1 if singular else 2),-3.03,29,AMBER)
        self.add(always_redraw(angle_rank_label))
        self.play(theta.animate.set_value(0),run_time=2.8,rate_func=smooth)
        self.play(FadeIn(at('det J = L₁ L₂ sin q₂',-3.85,41)),run_time=.6)
        self.add(at('q₂ = 0 o π (mód. 2π) → rango 1',-4.75,34,CYAN))
        self.add(at('Si q₂ = 0 o π y q₁ = 0: vₓ = 0',-5.60,32,AMBER))
        self.add(at('Solo en singularidad pierde una dirección.',-6.4,29))
        self.wait(1.3)
        self.play(theta.animate.set_value(PI),run_time=3.8,rate_func=smooth)
        self.wait(1.4)
        # 5: trajectory remains exact and branch continuous
        self.section(5,'Trayectoria cartesiana interior')
        self.add(at('¿Cómo evitamos esto?',6.5,45,CYAN),at('Elegí una ruta interior al alcance.',5.55,34))
        o=np.array([-2.8,-1.0,0]);s=14
        self.add(axes(o,s,-.10,.30))
        start=o+s*np.r_[A,0];end=o+s*np.r_[B,0]
        line=Line(start,end,color=W,stroke_width=6)
        self.play(Create(line),FadeIn(T('A',28).next_to(start,UP,.18)),FadeIn(T('B',28).next_to(end,RIGHT,.14)),run_time=.7)
        u=ValueTracker(0);pt=lambda:(1-u.get_value())*A+u.get_value()*B
        self.add(always_redraw(lambda:arm(ik(pt()),o,s)),always_redraw(lambda:Dot(o+s*np.r_[pt(),0],radius=.085,color=W)))
        self.add(at('0,05 m ≤ r ≤ 0,35 m · ideal, sin topes',-3.05,29,MUTED))
        self.play(FadeIn(at('p(s) = (1−s) p_A + s p_B',-3.90,38,CYAN)),run_time=.5)
        self.add(at('0 ≤ s ≤ 1 (adimensional)',-4.70,32))
        self.add(at('A = (0,16; 0,10) m',-5.53,34),at('B = (0,22; 0,08) m',-6.22,34),at('Misma rama: q₂ > 0',-6.87,28,AMBER))
        self.play(u.animate.set_value(1),run_time=4.0,rate_func=linear)
        self.wait(1.0)
        # 6: same code as prior source, sequential highlight + result
        self.section(6,'Validación geométrica')
        self.add(at('Validá la trayectoria',6.4,44,CYAN),at('Recalculá con fk y compará con p.',5.55,32))
        code=["A=np.array([.16,.10])","B=np.array([.22,.08])","P=np.linspace(A,B,100)","Q=np.array([ik(p) for p in P])","R=np.array([fk(q) for q in Q])","err=np.linalg.norm(R-P,axis=1)","print(err.max())"]
        g=VGroup(*[T(z,35,W,7.65,'DejaVu Sans Mono') for z in code]).arrange(DOWN,aligned_edge=LEFT,buff=.24).move_to([0,2.3,0])
        box=RoundedRectangle(width=8.2,height=g.height+.52,corner_radius=.20,fill_color='#102A3B',fill_opacity=1,stroke_color=GRID).move_to(g)
        self.add(box,g)
        highlight=SurroundingRectangle(g[2],color=CYAN,buff=.10,stroke_width=3)
        self.play(Create(highlight),run_time=.4)
        for i in (3,4,5,6):self.play(Transform(highlight,SurroundingRectangle(g[i],color=CYAN,buff=.10,stroke_width=3)),run_time=.45)
        err=np.max(np.linalg.norm(np.array([fk(ik(p)) for p in np.linspace(A,B,100)])-np.linspace(A,B,100),axis=1))
        assert err<1e-15
        self.play(FadeIn(at('Error geométrico máximo',-1.35,35)),FadeIn(at('< 10⁻¹⁵ m',-2.35,62,CYAN)),run_time=.6)
        self.add(at('100 muestras geométricas',-3.35,36),at('No es precisión física.',-4.25,36,AMBER),at('Sin control físico ni dinámica.',-5.05,32,MUTED))
        self.play(FadeIn(at('El Jacobiano revela qué velocidades',-6.05,30)),FadeIn(at('puede alcanzar la punta.',-6.65,32,CYAN)),run_time=.6)
        self.wait(3.2)
        print(f'MARK END {self.time:.6f}',flush=True)
