"""EP054 Autovalores/autovectores: Manim visual pilot (silent, vertical)."""
from manim import *
import numpy as np

config.frame_width=9; config.frame_height=16
config.pixel_width=540; config.pixel_height=960; config.frame_rate=24
BG="#071A28"; CY="#35E4DE"; AM="#FFC66D"; WH="#F5F8FA"
PK="#FF82B3"; GRID="#234453"; SOFT="#96B8C8"; config.background_color=BG
A=np.array([[3.,1.],[1.,3.]])
M=np.array([[-2.,0.],[0.,0.]])
R90=np.array([[0.,-1.],[1.,0.]])
v1=np.array([1.,1.]); v2=np.array([-1.,1.]); w=np.array([1.,0.])
I=np.eye(2)

def text(s,size=32,color=WH,bold=False,width=8.15):
    o=Text(s,font="DejaVu Sans",font_size=size,weight="BOLD" if bold else "NORMAL",color=color)
    if o.width>width:o.scale_to_fit_width(width)
    return o
def at(s,x,y,size=32,color=WH,bold=False,width=8.15):
    return text(s,size,color,bold,width).move_to([x,y,0])
def mat(matrix,name,size=30):
    re=[VGroup(*[text(str(int(z)).replace("-","−"),size,WH,True) for z in row]).arrange(RIGHT,buff=.34) for row in matrix]
    vals=VGroup(*re).arrange(DOWN,buff=.13)
    h=vals.height+.16; ww=vals.width+.18
    l=VMobject(color=SOFT,stroke_width=2.4).set_points_as_corners([[-ww/2+.13,h/2,0],[-ww/2,h/2,0],[-ww/2,-h/2,0],[-ww/2+.13,-h/2,0]])
    q=VMobject(color=SOFT,stroke_width=2.4).set_points_as_corners([[ww/2-.13,h/2,0],[ww/2,h/2,0],[ww/2,-h/2,0],[ww/2-.13,-h/2,0]])
    return VGroup(text(name+" =",size,SOFT,True),VGroup(vals,l,q)).arrange(RIGHT,buff=.22)
def plane(lim=4.2,scale=.87,c=np.array([0.,.63,0])):
    def p(v): return c+np.array([scale*v[0],scale*v[1],0.])
    g=VGroup()
    for k in range(-int(lim),int(lim)+1):
        if k:
            g.add(Line(p((k,-lim)),p((k,lim)),color=GRID,stroke_width=1.2),
                  Line(p((-lim,k)),p((lim,k)),color=GRID,stroke_width=1.2))
    g.add(Arrow(p((-lim,0)),p((lim+.05,0)),buff=0,color=SOFT,stroke_width=2,tip_length=.13),
          Arrow(p((0,-lim)),p((0,lim+.05)),buff=0,color=SOFT,stroke_width=2,tip_length=.13))
    g.add(at("x",p((lim,.0))[0]-.08,p((lim,.0))[1]+.24,21,SOFT,True),
          at("y",p((.0,lim))[0]+.18,p((.0,lim))[1]-.06,21,SOFT,True))
    # Equal physical units in x and y, with sparse ticks to keep mobile legibility.
    for k in [-int(lim),-2,2,int(lim)]:
        if abs(k)<=lim and k!=0:
            pp=p((k,0));g.add(at(str(k).replace("-","−"),pp[0],pp[1]-.22,17,SOFT))
    return g,p

def trace(p,points,col=CY,sw=3,opacity=1):
    return VMobject(stroke_color=col,stroke_width=sw,stroke_opacity=opacity).set_points_as_corners([p(q) for q in points])
def arr(p,v,col,opacity=1):
    p0=p((0,0)); p1=p(v)
    if np.linalg.norm(p1-p0)<.08:return Dot(p0,radius=.075,color=col).set_opacity(opacity)
    return Arrow(p0,p1,buff=0,color=col,stroke_width=5.5,tip_length=.21,max_tip_length_to_length_ratio=.35).set_opacity(opacity)
def ownlines(p,lim=4.0):
    return VGroup(Line(p((-lim,-lim)),p((lim,lim)),color=AM,stroke_opacity=.32,stroke_width=2.4),
                  Line(p((lim,-lim)),p((-lim,lim)),color=CY,stroke_opacity=.32,stroke_width=2.4))
def header(title,sub):
    return VGroup(at(title,0,6.1,43,WH,True,width=8.2),at(sub,0,4.77,25,SOFT,True,width=8.2))
def rot(t): return np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])

class EigenPilot(Scene):
    def construct(self):
        brand=at("INTELLECTA  /  EP054",-2.36,7.2,22,CY,True)
        category=at("ÁLGEBRA LINEAL",2.52,7.2,21,SOFT,True)
        self.add(brand,category)
        self.scene_one()
        self.scene_two()
        self.scene_three()
        self.scene_four()

    def scene_one(self):
        h=header("¿Qué direcciones\nsobreviven al deformar?","CÍRCULO UNITARIO  →  ELIPSE")
        # A_s=(1−s)I+sA; all graph points use identical physical equal-scale axes.
        g,p=plane(lim=3.6,scale=1.01)
        u=np.column_stack([np.cos(np.linspace(0,TAU,200)),np.sin(np.linspace(0,TAU,200))])
        s=ValueTracker(0)
        interp=lambda:I+s.get_value()*(A-I)
        original=trace(p,u,WH,2.2,.35)
        guide=trace(p,u@A.T,CY,2.2,.34)
        diagonals=ownlines(p,lim=3.5)
        lines=VGroup()
        # Small grid confined to unit disk, mapped by A_s on every animation frame.
        for constant in np.linspace(-.8,.8,9):
            edge=np.sqrt(1-constant*constant)
            a=np.array([constant,-edge]); b=np.array([constant,edge])
            d=np.array([-edge,constant]); e=np.array([edge,constant])
            lines.add(always_redraw(lambda a=a,b=b: Line(p(interp()@a),p(interp()@b),color=CY,stroke_width=1.25,stroke_opacity=.33)),
                      always_redraw(lambda d=d,e=e: Line(p(interp()@d),p(interp()@e),color=CY,stroke_width=1.25,stroke_opacity=.33)))
        glow=always_redraw(lambda: trace(p,u@interp().T,CY,10,.12))
        contour=always_redraw(lambda: trace(p,u@interp().T,CY,4.0))
        e1=v1/np.linalg.norm(v1); e2=v2/np.linalg.norm(v2)
        vectors=VGroup(*[always_redraw(lambda v=v,col=col:arr(p,interp()@v,col)) for v,col in [(e1,AM),(e2,CY),(w,PK)]])
        m=mat(A,"A").move_to([0,-3.83,0])
        key=at("y = Ax  •  guía tenue: resultado esperado",0,-4.95,26,SOFT)
        sub=at("¿Qué flechas cambian de recta?",0,-5.68,30,WH,True)
        objs=[h,g,diagonals,original,guide,lines,glow,contour,vectors,m,key,sub]
        self.add(*objs)
        self.play(s.animate.set_value(1),run_time=3.65,rate_func=linear)
        payoff=at("Dos flechas conservan su recta.",0,-5.68,30,WH,True)
        phase=ValueTracker(0)
        q=lambda:np.array([np.cos(phase.get_value()),np.sin(phase.get_value())])
        a=always_redraw(lambda:Dot(p(q()),radius=.07,color=WH))
        b=always_redraw(lambda:Dot(p(A@q()),radius=.10,color=AM))
        mapping=always_redraw(lambda:Line(p(q()),p(A@q()),color=WH,stroke_width=1.5,stroke_opacity=.38))
        self.add(a,b,mapping)
        self.remove(sub); self.add(payoff)
        self.play(phase.animate.set_value(PI),run_time=1.65,rate_func=linear)
        self.wait(.3)
        self.remove(*objs,a,b,mapping,payoff)
    
    def scene_two(self):
        h=header("Dos mantienen su recta.\nOtro gira.","MISMA MATRIZ A • VECTORES EXPLÍCITOS")
        g,p=plane(lim=4.2,scale=.87)
        lines=ownlines(p,4.1)
        g1=VGroup(arr(p,v1,AM,.30),arr(p,v2,CY,.30),arr(p,w,PK,.30))
        s=ValueTracker(0)
        interp=lambda:I+s.get_value()*(A-I)
        a=always_redraw(lambda:arr(p,interp()@v1,AM))
        b=always_redraw(lambda:arr(p,interp()@v2,CY))
        c=always_redraw(lambda:arr(p,interp()@w,PK))
        arc=always_redraw(lambda:Arc(radius=.65,start_angle=0,angle=max(.001,np.arctan2(*(interp()@w)[::-1])),arc_center=p((0,0)),color=PK,stroke_width=3))
        labels=VGroup(at("v₁ = (1, 1)",-2.1,-3.72,30,AM,True),at("v₂ = (−1, 1)",2.05,-3.72,30,CY,True),at("w = (1, 0)",0,-4.40,30,PK,True))
        note=at("Aplicamos A a las tres flechas.",0,-5.43,28,WH)
        objs=[h,g,lines,g1,a,b,c,arc,labels,note]
        self.add(*objs)
        self.play(s.animate.set_value(1),run_time=3.2,rate_func=smooth)
        out=VGroup(at("Av₁ = (4, 4) = 4v₁",0,-3.62,31,AM,True),
                   at("Av₂ = (−2, 2) = 2v₂",0,-4.28,31,CY,True),
                   at("Aw = (3, 1)   |   giro ≈ 18,4°",0,-4.94,29,PK,True))
        # Marker labels use fixed positions away from plane boundaries.
        endtags=VGroup(at("λ₁ = 4",2.20,3.5,23,AM,True),at("λ₂ = 2",-2.70,2.35,23,CY,True),at("Aw",3.18,1.48,25,PK,True))
        self.play(FadeOut(labels),FadeOut(note),run_time=.20)
        self.play(FadeIn(out),FadeIn(endtags),run_time=.35)
        # Formula appears after visual evidence; v ≠ 0 (including λ = 0).
        formula=VGroup(at("Av = λv",0,-5.68,44,WH,True),at("v ≠ 0;   w no es autovector",0,-6.39,24,SOFT,True))
        self.play(FadeIn(formula,shift=UP*.12),run_time=.55)
        # Subtle dynamic pulse of the actual endpoint positions while preserving geometry.
        pts=VGroup(Dot(p(A@v1),radius=.08,color=AM),Dot(p(A@v2),radius=.08,color=CY),Dot(p(A@w),radius=.08,color=PK))
        self.play(*[Flash(pt,color=col,line_length=.17,num_lines=8,flash_radius=.21) for pt,col in zip(pts,[AM,CY,PK])],run_time=.7)
        self.wait(2.10)
        self.remove(h,g,lines,g1,a,b,c,arc,out,endtags,formula)
    
    def scene_three(self):
        h=header("¿Y si el autovalor\nes negativo o cero?","OTRA MATRIZ • M = diag(−2, 0)")
        g,p=plane(lim=3,scale=1.06)
        ex=np.array([1.,0.]); ey=np.array([0.,1.])
        ghost=VGroup(arr(p,ex,AM,.35),arr(p,ey,CY,.35))
        s=ValueTracker(0); interp=lambda:I+s.get_value()*(M-I)
        a=always_redraw(lambda:arr(p,interp()@ex,AM))
        b=always_redraw(lambda:arr(p,interp()@ey,CY))
        # State labels shown only after actual result.
        m=mat(M,"M").move_to([0,-3.50,0])
        note1=at("eₓ = (1, 0)     eᵧ = (0, 1)",0,-4.53,30,WH,True)
        note2=at("Seguí las dos flechas.",0,-5.28,30,SOFT)
        objs=[h,g,ghost,a,b,m,note1,note2]
        self.add(*objs)
        self.play(s.animate.set_value(1),run_time=3.35,rate_func=linear)
        out=VGroup(at("Meₓ = −2eₓ   |   λ = −2",0,-4.53,32,AM,True),
                   at("Meᵧ = 0       |   λ = 0",0,-5.15,32,CY,True))
        self.play(FadeOut(note1),FadeOut(note2),run_time=.20)
        self.play(FadeIn(out),run_time=.30)
        dot=Circle(radius=.16,color=CY,stroke_width=3).move_to(p((0,0)))
        txt=at("Uno invierte sentido; el otro se anula.",0,-6.12,27,WH,True)
        self.play(Create(dot),FadeIn(txt),run_time=.6)
        self.play(Flash(p((-2,0)),color=AM,flash_radius=.22,line_length=.15,num_lines=9),run_time=.7)
        self.wait(1.15)
        self.remove(h,g,ghost,a,b,m,out,dot,txt)

    def scene_four(self):
        h=header("¿Y si ninguna recta\nsobrevive?","OTRA MATRIZ • ROTACIÓN 90°")
        g,p=plane(lim=3,scale=1.06)
        theta=ValueTracker(0)
        vs=[np.array([2.,1.]),np.array([-.5,2.]),np.array([-1.5,-.5])]
        cols=[AM,CY,PK]
        ghosts=VGroup(*[arr(p,v,col,.27) for v,col in zip(vs,cols)])
        arrows=VGroup(*[always_redraw(lambda v=v,col=col:arr(p,rot(theta.get_value())@v,col)) for v,col in zip(vs,cols)])
        arct=always_redraw(lambda:Arc(radius=1.10,start_angle=np.arctan2(vs[0][1],vs[0][0]),angle=max(.001,theta.get_value()),arc_center=p((0,0)),color=AM,stroke_width=3.5))
        m=mat(R90,"R").move_to([0,-3.50,0])
        l=at("Todos giran un cuarto de vuelta.",0,-4.75,30,WH,True)
        self.add(h,g,ghosts,arrows,arct,m,l)
        self.play(theta.animate.set_value(PI/2),run_time=3.6,rate_func=smooth)
        conclusion=VGroup(at("R no tiene autovectores reales.",0,-4.75,33,WH,True),at("λ = ±i   |   en números complejos",0,-5.51,29,SOFT,True),at("AUTOVECTOR: Av = λv,   v ≠ 0",0,-6.35,27,AM,True))
        self.play(FadeOut(l),run_time=.20)
        self.play(FadeIn(conclusion),run_time=.35)
        self.play(*[Flash(p(R90@v),color=col,flash_radius=.2,line_length=.13,num_lines=8) for v,col in zip(vs,cols)],run_time=.7)
        self.wait(1.8)
        self.remove(h,g,ghosts,arrows,arct,m,conclusion)

