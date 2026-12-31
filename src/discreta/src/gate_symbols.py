"""Conventional distinctive-shape schematic symbols (MIT 6.111, 6.091).
Manim vector geometry, input terminals, output inversion bubbles, and actual Boolean evaluation.
"""
from src.style import *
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
def gate_live(s,kind):
    sym,ins,out=gate_symbol(kind,0,.45,1.50);s.play(Create(sym),run_time=.6)
    names=['A']if kind=='NOT'else['A','B'];inlabels=[label(names[i],p[0]-.48,p[1]+.45,26,CYAN)for i,p in enumerate(ins)]
    s.add(*inlabels,label('Y',out[0]+.45,out[1]+.45,26,AMBER),label(kind,0,2.2,36,AMBER))
    vals=[label('0',p[0]-.53,p[1],33,WHITE)for p in ins];res=label(gate_value(kind,0,0),out[0]+.53,out[1],33,AMBER)
    s.add(*vals,res);seq=[(0,),(1,)]if kind=='NOT'else list(product((0,1),repeat=2))
    note=label('Entradas → salida',0,-1.9,27,MUTED);s.add(note)
    for inp in seq:
        y=gate_value(kind,*inp);ps=[Dot(p,radius=.10,color=AMBER if a else MUTED)for p,a in zip(ins,inp)];s.add(*ps)
        s.play(*[Transform(v,label(a,p[0]-.53,p[1],33,WHITE))for v,p,a in zip(vals,ins,inp)],*[z.animate.move_to([-.50,p[1],0])for z,p in zip(ps,ins)],run_time=.38)
        s.remove(*ps);z=Dot([.7,.45,0],radius=.10,color=AMBER if y else MUTED);s.add(z)
        s.play(z.animate.move_to(out),Transform(res,label(y,out[0]+.53,out[1],33,AMBER)),Transform(note,label(' '.join(map(str,inp))+' → '+str(y),0,-1.9,30,AMBER)),run_time=.42);s.remove(z)
    s.wait(.45)
def gallery(s,kinds):
    ys=np.linspace(2.45,-2.35,len(kinds));forms={'AND':'Y=AB','OR':'Y=A+B','XOR':'Y=A⊕B','NOT':'Y=¬A','XNOR':'Y=¬(A⊕B)','NAND':'Y=¬(AB)','NOR':'Y=¬(A+B)'}
    for kind,y in zip(kinds,ys):
        sym,ins,out=gate_symbol(kind,-1.0,y,.80)
        labels=VGroup(*[label(ch,p[0]-.23,p[1],20,MUTED,.35)for ch,p in zip('AB',ins)],label('Y',out[0]+.25,out[1],20,AMBER,.35),label(kind,2.2,y+.31,27,CYAN),label(forms[kind],2.2,y-.34,25,WHITE,2.8))
        s.play(Create(sym),FadeIn(labels),run_time=.58)
        for inp in [(0,0),(1,0),(1,1)] if kind!='NOT'else [(0,),(1,)]:
            val=gate_value(kind,*inp);d=Dot(out,radius=.09,color=AMBER if val else MUTED);s.add(d);s.wait(.12);s.remove(d)
    s.wait(.45)
def nand_circuit(s):
    # Explicit 3 two-input NAND gates; C fans out to both pins on lower NAND.
    g1,i1,o1=gate_symbol('NAND',-1.0,1.55,.75)
    g2,i2,o2=gate_symbol('NAND',-1.0,-1.35,.75)
    g3,i3,o3=gate_symbol('NAND',2.10,.10,.75)
    pA=np.array([-3.6,i1[0][1],0]);pB=np.array([-3.6,i1[1][1],0]);pC=np.array([-3.6,-1.35,0]);j=np.array([-2.65,-1.35,0])
    def wire(*pts):return VMobject(stroke_color=CYAN,stroke_width=3).set_points_as_corners(pts)
    w=VGroup(wire(pA,i1[0]),wire(pB,i1[1]),wire(pC,j),wire(j,[j[0],i2[0][1],0],i2[0]),wire(j,[j[0],i2[1][1],0],i2[1]),Dot(j,color=CYAN,radius=.052),wire(o1,[.52,o1[1],0],[.52,i3[0][1],0],i3[0]),wire(o2,[.52,o2[1],0],[.52,i3[1][1],0],i3[1]))
    s.play(Create(VGroup(g1,g2,g3,w)),run_time=1)
    s.add(label('A',-3.65,pA[1]+.3,22,WHITE),label('B',-3.65,pB[1]-.3,22,WHITE),label('C',-3.65,-1.68,22,WHITE),label('Y',3.54,.43,25,AMBER),label('¬(AB)',.4,2.05,24,AMBER),label('¬C',.4,-1.83,24,AMBER))
    note=label('Y = AB+C',0,-3.15,32,AMBER);s.add(note)
    for a,b,c in [(0,0,0),(1,1,0),(0,1,1),(1,0,0)]:
        q=gate_value('NAND',a,b);r=gate_value('NAND',c,c);z=gate_value('NAND',q,r)
        s.play(Transform(note,label(f'A={a}  B={b}  C={c}  →  Y={z}',0,-3.15,29,AMBER)),run_time=.35)
        ds=[Dot(v,radius=.09,color=AMBER if val else MUTED)for v,val in [(o1,q),(o2,r),(o3,z)]];s.add(*ds);s.wait(.35);s.remove(*ds)
    s.wait(.45)
