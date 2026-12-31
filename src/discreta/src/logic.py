from src.style import *
from src.arith import steps
from itertools import product
BITS=list(product((0,1),repeat=3))
def f(a,b,c):return int(c or (a and b))
def table(s,fn=f,n=3):
    rows=[list('ABC'[:n])+['f']]+[[str(x)for x in a]+[str(fn(*a))]for a in product((0,1),repeat=n)]
    g=grid_labels(rows,(0,.25),1.35,.66)
    for i in range(len(rows)):s.play(FadeIn(VGroup(*g[i*(n+1):(i+1)*(n+1)])),run_time=.20)
    for i,row in enumerate(rows[1:],1):
        if row[-1]=='1':s.play(Indicate(g[i*(n+1)+n],color=AMBER),run_time=.14)
    s.add(label(f'{2**n} filas · {sum(r[-1]=="1"for r in rows[1:])} resultados verdaderos',0,-3.25,26,AMBER));s.wait(.4)
def cube(s,fn=f):
    theta=ValueTracker(.60);progress=ValueTracker(-.1)
    def p(a,b,c):
        X=2.7*(a-.5);Y=2.7*(b-.5);Z=2.7*(c-.5);t=theta.get_value()
        return np.array([X*np.cos(t)-Y*np.sin(t),.46*(X*np.sin(t)+Y*np.cos(t))+.90*Z,0])
    def draw():
        g=VGroup()
        for u in BITS:
            for v in BITS:
                if u<v and sum(x!=y for x,y in zip(u,v))==1:g.add(Line(p(*u),p(*v),color=EDGE,stroke_width=2))
        for i,u in enumerate(BITS):
            q=p(*u);col=AMBER if i<=progress.get_value() and fn(*u) else CYAN if i<=progress.get_value() else MUTED
            g.add(Dot(q,radius=.11,color=col),label(''.join(map(str,u)),q[0]+(.30 if q[0]>=0 else -.30),q[1]+.21,24,col))
        return g
    g=always_redraw(draw);s.add(g);s.play(progress.animate.set_value(7),theta.animate.set_value(1.05),run_time=3.3,rate_func=linear);s.play(theta.animate.set_value(.48),run_time=1.25)
    s.add(label('Ámbar = f(A,B,C)=1',0,-3.15,26,AMBER));s.wait(.4)
def venn(s,mode):
    ca=Circle(radius=1.8,color=CYAN,stroke_width=4).shift(LEFT*.92);cb=Circle(radius=1.8,color=CYAN,stroke_width=4).shift(RIGHT*.92)
    u=Rectangle(width=7,height=5.1,color=EDGE,stroke_width=2)
    if mode=='or':paint=Union(ca,cb,fill_color=AMBER,fill_opacity=.48,stroke_width=0)
    elif mode=='and':paint=Intersection(ca,cb,fill_color=AMBER,fill_opacity=.48,stroke_width=0)
    elif mode=='xor':paint=VGroup(Difference(ca,cb,fill_color=AMBER,fill_opacity=.48,stroke_width=0),Difference(cb,ca,fill_color=AMBER,fill_opacity=.48,stroke_width=0))
    else:paint=Difference(u,Union(ca,cb),fill_color=AMBER,fill_opacity=.48,stroke_width=0)
    s.add(u,label('U',-3.2,2.2,24,MUTED));s.play(Create(ca),Create(cb),run_time=.6);s.add(label('A',-2.1,1.62,30,CYAN),label('B',2.1,1.62,30,CYAN));s.play(FadeIn(paint),run_time=.65);s.bring_to_front(ca,cb)
    s.add(label({'or':'A∪B','and':'A∩B','xor':'(A∖B)∪(B∖A)','nor':'U∖(A∪B)'}[mode],0,-3.2,32,AMBER));s.wait(.4)
def logic_truth(s):
    rows=[['A','B','AND','OR','XOR']]+[[str(a),str(b),str(a&b),str(a|b),str(a^b)]for a,b in product((0,1),repeat=2)]
    g=grid_labels(rows,(0,.35),1.40,.82)
    for i in range(5):s.play(FadeIn(VGroup(*g[5*i:5*i+5])),run_time=.35)
    s.play(Indicate(g[-2],color=AMBER),Indicate(g[-1],color=ROSE),run_time=.6);s.add(label('1+1=1 en Boole; 1⊕1=0',0,-3.0,28,AMBER));s.wait(.4)
def kmap(s):
    cols=[(0,0),(0,1),(1,1),(1,0)]
    rows=[['A\\BC']+[''.join(map(str,b))for b in cols]]+[[str(a)]+[str(f(a,*b))for b in cols]for a in (0,1)]
    g=grid_labels(rows,(0,.85),1.37,1.15);s.play(LaggedStart(*[FadeIn(z)for z in g],lag_ratio=.06),run_time=1.15)
    # Adjacent columns BC=01 and 11 (C=1), both rows
    pos1=g[7].get_center();pos2=g[13].get_center();rect=SurroundingRectangle(VGroup(g[7],g[8],g[12],g[13]),buff=.04,color=AMBER,stroke_width=4,corner_radius=.12)
    s.play(Create(rect),FadeIn(label('Grupo de 4 → C',0,-1.45,28,AMBER)),run_time=.6)
    rect2=SurroundingRectangle(VGroup(g[13],g[14]),buff=.02,color=CYAN,stroke_width=4,corner_radius=.12)
    s.play(Create(rect2),FadeIn(label('Grupo de 2 → AB',0,-2.15,28,CYAN)),run_time=.6)
    s.add(label('f=C+AB',0,-3.2,37,WHITE));s.wait(.4)
def gate(s,kind='NAND'):
    a=pill('A',-2.75,1.55,w=1.20,h=.70,c=CYAN,size=33);b=pill('B',-2.75,-.15,w=1.20,h=.7,c=CYAN,size=33);box=pill(kind,0,.7,w=2.55,h=1.65,c=AMBER,size=38);y=pill('Y',2.75,.7,w=1.2,h=.75,c=CYAN,size=33)
    s.add(a,b,box,y);s.add(Line(a.get_right(),[-1.28,1.12,0],color=EDGE),Line(b.get_right(),[-1.28,.20,0],color=EDGE),Arrow(box.get_right(),y.get_left(),buff=.05,color=EDGE))
    for u,v in product((0,1),repeat=2):
        q=1-(u&v)if kind=='NAND' else 1-(u|v)
        v1=label(u,-2.75,1.55,35,WHITE);v2=label(v,-2.75,-.15,35,WHITE);v3=label(q,2.75,.7,35,AMBER)
        s.play(Transform(a[1],v1),Transform(b[1],v2),Transform(y[1],v3),run_time=.45);s.wait(.15)
    s.add(label('Bloque funcional (no símbolo ANSI)',0,-2.9,24,MUTED));s.wait(.4)
