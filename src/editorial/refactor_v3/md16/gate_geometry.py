from logic_common import *
CYAN=C;CARD=D
from itertools import product
GATE_KINDS=('AND','OR','XOR','NOT','NAND','NOR','XNOR')
def gate_value(kind,a,b=None):
    if kind=='NOT':return 1-a
    if kind=='AND':return a&b
    if kind=='OR':return a|b
    if kind=='XOR':return a^b
    if kind=='NAND':return 1-(a&b)
    if kind=='NOR':return 1-(a|b)
    if kind=='XNOR':return 1-(a^b)
    raise ValueError(kind)
def gate_symbol(kind,x=0,y=0,scale=1,color=CYAN,leads=True):
    assert kind in GATE_KINDS
    p=lambda a,b:np.array([x+scale*a,y+scale*b,0])
    body=VMobject(stroke_color=color,stroke_width=3.2,fill_color=CARD,fill_opacity=1)
    extra=VGroup();neg=kind in ('NOT','NAND','NOR','XNOR');orlike=kind in ('OR','NOR','XOR','XNOR')
    if kind=='NOT':
        body.set_points_as_corners([p(-.9,.70),p(.95,0),p(-.9,-.70),p(-.9,.70)])
        pins=[p(-.9,0)]
    elif orlike:
        body.start_new_path(p(-.95,.70))
        body.add_cubic_bezier_curve_to(p(-.10,.76),p(.48,.54),p(.95,0))
        body.add_cubic_bezier_curve_to(p(.48,-.54),p(-.10,-.76),p(-.95,-.70))
        body.add_cubic_bezier_curve_to(p(-.40,-.30),p(-.40,.30),p(-.95,.70))
        # Evaluate port intersections exactly on the concave cubic (upper/lower t=3/4,1/4).
        from math import comb
        def rear(t):return sum(comb(3,i)*(1-t)**(3-i)*t**i*np.array(q)for i,q in enumerate([(-.95,-.70),(-.40,-.30),(-.40,.30),(-.95,.70)]))
        off=-.22 if kind in ('XOR','XNOR')else 0
        pins=[p(rear(t)[0]+off,rear(t)[1]) for t in (.75,.25)]
        if off:
            arc=VMobject(stroke_color=color,stroke_width=3.2);arc.start_new_path(p(-.95+off,-.70));arc.add_cubic_bezier_curve_to(p(-.40+off,-.30),p(-.40+off,.30),p(-.95+off,.70));extra.add(arc)
    else:
        body.start_new_path(p(-.95,.70));body.add_line_to(p(0,.70));body.add_cubic_bezier_curve_to(p(.57,.70),p(.95,.32),p(.95,0));body.add_cubic_bezier_curve_to(p(.95,-.32),p(.57,-.70),p(0,-.70));body.add_line_to(p(-.95,-.70));body.add_line_to(p(-.95,.70));pins=[p(-.95,.35),p(-.95,-.35)]
    outs=p(.95,0)
    if neg:
        bubble=Circle(radius=.13*scale,color=color,stroke_width=3.2,fill_color=BG,fill_opacity=1).move_to(p(1.08,0));extra.add(bubble);outs=p(1.21,0)
    ins=[p(-1.55,(q[1]-y)/scale)for q in pins];out=p(1.65,0)
    wires=VGroup(*[Line(a,b,color=color,stroke_width=3)for a,b in zip(ins,pins)],Line(outs,out,color=color,stroke_width=3)) if leads else VGroup()
    return VGroup(wires,body,extra),ins,out
def wire(*pts,col=C):
 return VMobject(stroke_color=col,stroke_width=3).set_points_as_corners([np.array(q) for q in pts])
def names(sym,ins,out,letters='AB',outname='Y'):
 return VGroup(*[Lb(ch,p[0]-.34,p[1],26,M,maxw=.55)for ch,p in zip(letters,ins)],Lb(outname,out[0]+.33,out[1],26,A,maxw=.65))
def tied(kind,x,y,scale=1,inputname='A'):
 g,ins,out=gate_symbol(kind,x,y,scale)
 j=np.array([ins[0][0]-.50*scale,y,0]);p=j+LEFT*.55*scale
 w=VGroup(wire(p,j),wire(j,[j[0],ins[0][1],0],ins[0]),wire(j,[j[0],ins[1][1],0],ins[1]),Dot(j,radius=.055,color=C))
 return VGroup(g,w,Lb(inputname,p[0]-.24,p[1],26,M)),p,out
