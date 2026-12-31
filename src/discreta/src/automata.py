from src.languages import *
import math
def state_node(name,x,y=0,accept=False,out=None):
    col=AMBER if accept else CYAN;pos=[x,y,0]
    cir=Circle(radius=.73,color=col,stroke_width=3).move_to(pos)
    g=VGroup(cir,label(name,x,y+.12 if out is not None else y,36,col))
    if accept:g.add(Circle(radius=.63,color=col,stroke_width=2).move_to(pos))
    if out is not None:g.add(label('y='+str(out),x,y-.36,23,WHITE))
    return g
def loop(p,name,side=1):
    x,y=p[:2];q=np.array([x,y+.98,0]);c=Arc(radius=.62,start_angle=-PI/4,angle=3*PI/2,color=EDGE,stroke_width=3).move_to(q)
    # Explicit tip at return point, separate from path used for simulation
    tip=Arrow(c.point_from_proportion(.88),c.get_end(),buff=0,color=EDGE,tip_length=.14,stroke_width=3);return VGroup(c,tip,label(name,x,y+1.9,25,CYAN))
def parity(s,w='1011',machine='dfa'):
    P=np.array([-2.0,.10,0]);I=np.array([2.0,.10,0]);nodes=[state_node('P',-2,.10,accept=machine=='dfa',out=0 if machine=='moore' else None),state_node('I',2,.10,out=1 if machine=='moore' else None)]
    upper=ArcBetweenPoints(P+RIGHT*.7+UP*.1,I+LEFT*.7+UP*.1,angle=-.65,color=EDGE,stroke_width=3)
    lower=ArcBetweenPoints(I+LEFT*.7+DOWN*.1,P+RIGHT*.7+DOWN*.1,angle=-.65,color=EDGE,stroke_width=3)
    ups=Arrow(upper.point_from_proportion(.87),upper.get_end(),buff=0,color=EDGE,tip_length=.15,stroke_width=3);downs=Arrow(lower.point_from_proportion(.87),lower.get_end(),buff=0,color=EDGE,tip_length=.15,stroke_width=3)
    l0=loop(P,'0/0'if machine=='mealy'else'0');l1=loop(I,'0/1'if machine=='mealy'else'0')
    s.add(*nodes,upper,lower,ups,downs,l0,l1,label('1/1'if machine=='mealy'else'1',0,.86,25,CYAN),label('1/0'if machine=='mealy'else'1',0,-.60,25,CYAN))
    s.add(Arrow([-3.7,.1,0],[-2.75,.1,0],buff=0,color=MUTED,tip_length=.15))
    tokens=word(s,w,2.95,CYAN);s.add(tokens)
    d=Dot(P+DOWN*.43,radius=.11,color=AMBER);s.add(d);st=0;outs=[0] if machine=='moore' else []
    note=label('Estado inicial P',0,-2.03,27,AMBER);s.add(note)
    for j,a in enumerate(w):
        s.play(Indicate(tokens[j],color=AMBER),run_time=.23)
        ns=st^int(a);cur=[P,I][st];dest=[P,I][ns]
        if ns!=st: path=upper if st==0 else lower
        else:path=l0[0]if st==0 else l1[0]
        s.play(MoveAlongPath(d,path),run_time=.55,rate_func=linear);d.move_to(dest+DOWN*.43)
        if machine!='dfa':outs.append(ns)
        st=ns;v=f'Leído: {w[:j+1]} · estado '+('P'if st==0 else'I')
        if machine!='dfa':v+=' · salida '+''.join(map(str,outs))
        s.play(Transform(note,label(v,0,-2.03,26,AMBER)),run_time=.25)
    s.add(label(('ACEPTA'if st==0 else 'RECHAZA')if machine=='dfa' else 'Salida: '+''.join(map(str,outs)),0,-3.15,31,AMBER if st==0 else ROSE));s.wait(.4)
NFA={(0,'0'):{0,1},(0,'1'):{0},(1,'0'):set(),(1,'1'):{2},(2,'0'):set(),(2,'1'):set()}
def nextset(active,x):return set().union(*(NFA[q,x]for q in active))
def nfa(s,w='1001'):
    xs=[-2.75,0,2.75];ps=[np.array([x,.1,0])for x in xs]
    s.add(*[state_node('q'+str(i),x,.1,accept=i==2)for i,x in enumerate(xs)])
    s.add(Arrow([-4.05,.1,0],[-3.49,.1,0],buff=0,color=MUTED,tip_length=.15),loop(ps[0],'0,1'))
    for i,name in enumerate(('0','1')):
        s.add(Arrow(ps[i]+RIGHT*.75,ps[i+1]+LEFT*.75,buff=0,color=EDGE,tip_length=.18),label(name,(xs[i]+xs[i+1])/2,.48,25,CYAN))
    tok=word(s,w,2.95,CYAN);s.add(tok);active={0};dots=VGroup(Dot(ps[0]+DOWN*.45,radius=.12,color=AMBER));s.add(dots)
    notice=label('Activos: {q0}',0,-1.75,27,AMBER);s.add(notice)
    for j,x in enumerate(w):
        s.play(Indicate(tok[j],color=AMBER),run_time=.23);movers=VGroup();paths=[]
        for q in sorted(active):
            for r in sorted(NFA[q,x]):
                dot=Dot(ps[q]+DOWN*.45,radius=.10,color=AMBER);movers.add(dot)
                paths.append(Line(ps[q]+DOWN*.45,ps[r]+DOWN*.45)if q!=r else ArcBetweenPoints(ps[q]+LEFT*.25,ps[q]+RIGHT*.25,angle=-PI,color=EDGE))
        s.add(movers);s.play(*[MoveAlongPath(d,p)for d,p in zip(movers,paths)],run_time=.55);active=nextset(active,x)
        s.remove(movers,dots);dots=VGroup(*[Dot(ps[q]+DOWN*.45,radius=.12,color=AMBER)for q in sorted(active)]);s.add(dots)
        s.play(Transform(notice,label('Activos: {'+','.join('q'+str(q)for q in sorted(active))+'}',0,-1.75,27,AMBER)),run_time=.3)
    s.add(label('ACEPTA: q2 activo'if 2 in active else'RECHAZA: q2 no activo',0,-3.15,29,AMBER if 2 in active else ROSE));s.wait(.4)
def subset(s):
    rows=[['Conjunto','0','1'],['{q0}','{q0,q1}','{q0}'],['{q0,q1}','{q0,q1}','{q0,q2}'],['{q0,q2}','{q0,q1}','{q0}']]
    g=grid_labels(rows,(0,.55),2.30,1.08)
    for i in range(4):s.play(FadeIn(VGroup(*g[3*i:3*i+3])),run_time=.35)
    s.play(Indicate(g[9],color=AMBER),run_time=.45);s.add(label('Solo {q0,q2} es estado final',0,-2.75,27,AMBER));s.wait(.4)
def machines_compare(s):
    w='1011';p=0;res=[]
    for x in w:p^=int(x);res.append(str(p))
    rows=[('Entrada',''.join(w)),('Mealy',''.join(res)),('Moore','0'+''.join(res))]
    for i,(name,w)in enumerate(rows):
        y=2.05-i*1.65;g=word(s,w,y,AMBER if i else CYAN,4.7).shift(RIGHT*.68)
        s.add(label(name,-2.85,y,24,MUTED,1.5));s.play(LaggedStart(*[FadeIn(t)for t in g],lag_ratio=.2),run_time=.75)
    s.add(label('Moore incluye salida inicial',0,-3.2,27,AMBER));s.wait(.4)
