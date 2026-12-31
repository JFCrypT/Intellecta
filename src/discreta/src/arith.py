from .style import *
import math
def line_labels(vals,y=0,w=6.8,colors=None,fs=25):
    k=len(vals);colors=colors or {};xs=np.linspace(-w/2,w/2,k)
    return VGroup(*[pill(v,x,y,w=min(1.4,w/max(k,1)*.95),h=.65,c=colors.get(i,CYAN),size=fs)for i,(v,x)in enumerate(zip(vals,xs))])
def steps(s,rows,subtitle=None):
    # Display an evolving computation: move an accumulator down the actual successive expressions.
    # Each line contains a checked mathematical state, not decorative text.
    n=len(rows);y0=2.7;dy=min(1.10,5.6/max(n,1));previous=None
    for j,row in enumerate(rows):
        o=pill(row,0,y0-j*dy,w=7.2,h=.78,c=CYAN if j<n-1 else AMBER,size=30)
        if previous:
            s.play(GrowArrow(Arrow(previous.get_bottom(),o.get_top(),buff=.04,color=EDGE,stroke_width=3,tip_length=.12)),FadeIn(o,shift=DOWN*.15),run_time=.45)
        else:s.play(FadeIn(o,shift=DOWN*.16),run_time=.55)
        previous=o
    if subtitle:s.play(FadeIn(label(subtitle,0,-3.55,25,AMBER)),run_time=.35)
    s.wait(.4)
def euclid_rect(s,a,b):
    assert a>=b>0
    oa,ob=a,b;scale=min(6.4/a,4.0/b);x=-a*scale/2;y=-b*scale/2+.25
    width,height=a,b;frame=Rectangle(width=a*scale,height=b*scale,color=WHITE,stroke_width=3).move_to([0,.25,0])
    title=label(f'{a} × {b}',0,3.15,32,CYAN);s.play(Create(frame),FadeIn(title),run_time=.55)
    remainder=None;counts=[];i=0
    while width and height:
        major=max(width,height);minor=min(width,height);q,r=divmod(major,minor);counts.append((major,minor,q,r))
        s.play(Transform(title,label(f'{major} = {q}·{minor} + {r}',0,3.15,32,CYAN)),run_time=.35)
        if remainder:s.play(FadeOut(remainder),run_time=.15)
        for j in range(q):
            xx=x+minor*scale/2 if width<height else x+(j+.5)*minor*scale
            yy=y+minor*scale/2 if width>=height else y+(j+.5)*minor*scale
            sq=Square(side_length=minor*scale,fill_color=CYAN if i%2==0 else AMBER,fill_opacity=.23,stroke_color=CYAN if i%2==0 else AMBER,stroke_width=3).move_to([xx,yy,0])
            t=label(minor,xx,yy,24 if minor<20 else 34,WHITE,max(.35,minor*scale*.7))
            s.play(DrawBorderThenFill(sq),FadeIn(t),run_time=.55)
        if width>=height:x+=q*minor*scale;width=r
        else:y+=q*minor*scale;height=r
        if r:
            remainder=Rectangle(width=width*scale,height=height*scale,fill_color=ROSE,fill_opacity=.20,stroke_color=ROSE,stroke_width=4).move_to([x+width*scale/2,y+height*scale/2,0]);s.play(FadeIn(remainder),run_time=.4)
        result=label(f'Resto: {r}',0,-2.64,29,AMBER);s.play(FadeIn(result),run_time=.30);s.wait(.30);s.remove(result);i+=1
    s.add(label('MCD = lado del último cuadrado = '+str(counts[-1][1]),0,-3.45,28,AMBER));s.wait(.65)
def divisors_array(s,n,d):
    assert n%d==0
    q=n//d;sz=min(.55,6.6/d,4.2/q);g=VGroup()
    for i in range(q):
        for j in range(d):
            g.add(Square(side_length=sz-.04,fill_color=CYAN if i%2==0 else AMBER,fill_opacity=.6,stroke_width=0).move_to([(j-(d-1)/2)*sz,((q-1)/2-i)*sz+.3,0]))
    s.play(LaggedStart(*[FadeIn(x,scale=.7) for x in g],lag_ratio=.04),run_time=1.7)
    s.play(FadeIn(label(f'{n} = {q} grupos de {d}',0,-3.25,31,AMBER)),run_time=.4);s.wait(.35)
def factor_tree(s):
    positions={'84':(0,2.8),'2a':(-2.1,1.2),'42':(1.2,1.2),'2b':(-.2,-.35),'21':(2.45,-.35),'3':(1.45,-1.95),'7':(3.15,-1.95)}
    vals={k:k.rstrip('ab')for k in positions};nodes={k:pill(vals[k],*positions[k],w=.94,h=.67,c=AMBER if k in ('2a','2b','3','7') else CYAN,size=30)for k in positions}
    s.play(FadeIn(nodes['84']),run_time=.45)
    for u,v in [('84','2a'),('84','42'),('42','2b'),('42','21'),('21','3'),('21','7')]:
        s.play(Create(Line(nodes[u].get_bottom(),nodes[v].get_top(),color=EDGE,stroke_width=3)),FadeIn(nodes[v]),run_time=.42)
    s.play(FadeIn(label('84 = 2² · 3 · 7',0,-3.35,32,AMBER)),run_time=.4);s.wait(.4)
def prime_tiles(s):
    # 35 = 6²−1²; exact difference of squares displayed as real tiles.
    sq=Square(side_length=4.0,fill_color=CYAN,fill_opacity=0,stroke_color=CYAN,stroke_width=3).shift(UP*.5)
    cells=VGroup(*[Square(side_length=.65,stroke_color=EDGE,stroke_width=1,fill_color=CYAN,fill_opacity=.38).move_to([-.0+(i-2.5)*2/3,.5+(j-2.5)*2/3,0])for i in range(6)for j in range(6)])
    removed=cells[-1];s.play(Create(sq),LaggedStart(*[Create(c)for c in cells],lag_ratio=.03),run_time=1.5);s.play(removed.animate.set_fill(ROSE,opacity=.7),run_time=.5);s.play(FadeOut(removed),run_time=.45)
    s.play(FadeIn(label('36−1=35=(6−1)(6+1)=5·7',0,-3.0,30,AMBER)),run_time=.4);s.wait(.4)
def exponent_table(s,mod):
    data=[['primo','2','3','5','7'],['84','2','1','0','1'],['60','2','1','1','0']]
    r=[min(2,2),min(1,1),min(0,1),min(1,0)] if mod=='min' else [max(2,2),max(1,1),max(0,1),max(1,0)]
    mat=grid_labels(data,center=(0,1.0),cell_w=1.40,cell_h=.80);s.play(LaggedStart(*[FadeIn(o)for o in mat],lag_ratio=.06),run_time=1.1)
    result=VGroup(label(mod.upper(),-2.8,-1.1,28,AMBER),*[pill(str(v),-1.4+i*1.4,-1.1,w=1.3,c=AMBER)for i,v in enumerate(r)])
    for i in range(4):
        s.play(Indicate(mat[5+i+1],color=CYAN),Indicate(mat[10+i+1],color=AMBER),FadeIn(result[i+1]),run_time=.42)
    s.add(result[0]);s.play(FadeIn(label('MCD=2²·3=12' if mod=='min' else'MCM=2²·3·5·7=420',0,-3.35,30,AMBER)),run_time=.4);s.wait(.35)
def clock(s,n,start=0,moves=0,caption=None):
    # Exact circle of residues; source angle π/2, clockwise increase. Marker progresses by unit arcs.
    r=2.75 if n>12 else 2.2;center=np.array([0,.35,0]);p=lambda k:center+r*np.array([np.cos(PI/2-TAU*k/n),np.sin(PI/2-TAU*k/n),0])
    circ=Circle(radius=r,stroke_width=3,color=EDGE).move_to(center);s.play(Create(circ),run_time=.55)
    nodes=VGroup(*[label(k,*p(k)[:2],size=20 if n>12 else 30,c=WHITE,w=.44 if n>12 else .55) for k in range(n)])
    s.play(LaggedStart(*[FadeIn(o)for o in nodes],lag_ratio=.07),run_time=.8)
    tr=ValueTracker(start)
    pointer=always_redraw(lambda:VGroup(Arrow(center,p(tr.get_value()),buff=.30,stroke_width=5,color=AMBER,tip_length=.18),Dot(p(tr.get_value()),radius=.09,color=AMBER)))
    s.add(pointer)
    if moves:s.play(tr.animate.set_value(start+moves),run_time=min(3.6,.45*abs(moves)+.5),rate_func=linear)
    s.play(FadeIn(label(caption or f'{start}+({moves}) ≡ {(start+moves)%n} (mod {n})',0,-3.25,29,AMBER)),run_time=.35);s.wait(.4)
def residue_table(s,n,op,highlight=None):
    data=[['+'if op=='add'else'×']+[str(i)for i in range(n)]]+[[str(i)]+[str((i+j if op=='add'else i*j)%n)for j in range(n)]for i in range(n)]
    cell=min(.91,6.8/(n+1));mat=grid_labels(data,center=(0,.25),cell_w=cell,cell_h=.63,highlight=set(highlight or []))
    s.play(LaggedStart(*[FadeIn(x)for x in mat],lag_ratio=.025),run_time=1.6)
    if highlight:
        for i,j in highlight:s.play(Indicate(mat[i*(n+1)+j],color=AMBER,scale_factor=1.10),run_time=.4)
    s.wait(.5)
def number_line_intersection(s):
    # CRT: residues mod3, mod5 from 0 through 14 and common x=8.
    v=list(range(15));xs=np.linspace(-3.5,3.5,15)
    line=Line([xs[0],-.1,0],[xs[-1],-.1,0],color=EDGE,stroke_width=3);s.play(Create(line),run_time=.6)
    s.add(VGroup(*[label(i,x,-.55,18,WHITE,.44)for i,x in zip(v,xs)]))
    s.add(label('x ≡ 2 (mod 3)',0,2.5,28,CYAN));s.add(label('x ≡ 3 (mod 5)',0,1.1,28,AMBER))
    for i,x in zip(v,xs):
        if i%3==2:s.play(GrowFromCenter(Dot([x,1.95,0],radius=.11,color=CYAN)),run_time=.17)
        if i%5==3:s.play(GrowFromCenter(Dot([x,.65,0],radius=.11,color=AMBER)),run_time=.17)
    x=xs[8];s.play(Create(Line([x,2.14,0],[x,-.15,0],color=AMBER,stroke_width=4)),FadeIn(pill('x=8 (mod 15)',0,-2.45,w=5.8,c=AMBER)),run_time=.7);s.wait(.4)
