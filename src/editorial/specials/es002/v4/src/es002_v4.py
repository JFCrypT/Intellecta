from manim import *
from model import *
from datetime import date,timedelta
import random
config.frame_width=9
config.frame_height=16
BG='#071A28'; CY='#36E4DD'; A='#FFC66D'; WH='#F1FAFF'; MU='#A2C4D5'; R='#FF7A90'; G='#88E8AD'; EDGE='#476679'; CARD='#102E41'
dates=EX[:]
random.Random(420).shuffle(dates)
pair=[i for i,x in enumerate(dates) if x==134]
assert len(pair)==2 and pair[0]!=0 and pair[1]!=0

def tx(s,size=36,color=WH,b=False,maxw=8.05):
    t=Text(str(s),font='DejaVu Sans',font_size=size,color=color,weight='BOLD' if b else 'NORMAL')
    if t.width>maxw: t.scale_to_fit_width(maxw)
    return t

def label(s,y,sz=36,c=WH,b=True):
    return tx(s,sz,c,b).move_to([0,y,0])

def person(c=CY,scale=1):
    head=Circle(.15,stroke_width=0,fill_color=c,fill_opacity=1).shift(UP*.18)
    body=RoundedRectangle(width=.48,height=.29,corner_radius=.10,stroke_width=0,fill_color=c,fill_opacity=1).shift(DOWN*.075)
    return VGroup(head,body).scale(scale)

def card(day):
    d=date(2025,1,1)+timedelta(days=day-1)
    rim=RoundedRectangle(width=1.44,height=1.20,corner_radius=.15,stroke_color=EDGE,stroke_width=2,fill_color=CARD,fill_opacity=1)
    p=person().move_to([0,.24,0])
    s=tx(d.strftime('%d/%m'),31,WH,True,1.26).move_to([0,-.31,0])
    return VGroup(rim,p,s)

def points(center,r,n=23):
    return [np.array(center)+r*np.array([np.sin(TAU*i/n),np.cos(TAU*i/n),0]) for i in range(n)]

def nodes(pts,color=CY,r=.13):
    return VGroup(*[Dot(p,radius=r,color=color) for p in pts])

def edges(pts,ps=None,color=MU,width=1.65,opacity=.5):
    ps=list(combinations(range(len(pts)),2)) if ps is None else ps
    return VGroup(*[Line(pts[i],pts[j],color=color,stroke_width=width,stroke_opacity=opacity).set_fill(opacity=0) for i,j in ps])

from itertools import combinations
class ES002V4(Scene):
    def setup(self):
        self.camera.background_color=BG
        self.header=VGroup(label('INTELLECTA  /  ESPECIAL 002',7.46,20,MU,False),Line([-4,7.05,0],[4,7.05,0],stroke_color=CY,stroke_width=2))
        self.add(self.header)
        self.stage=VGroup()
    def addstage(self,*objs):
        self.stage.add(*objs);self.add(*objs)
    def reset(self,*new):
        self.play(FadeOut(self.stage,shift=DOWN*.20),run_time=.25)
        # grouping removal explicit, as some subobjects are animation additions
        self.remove(*self.stage.submobjects)
        self.stage=VGroup()
        if new:
            self.addstage(*new)
    def title(self,s):
        return label(s,6.28,49,CY)
    def foot(self,s,s2=None):
        if not s2:return label(s,-6.35,31,MU,False)
        return VGroup(tx(s,32,WH,True),tx(s2,25,MU,False)).arrange(DOWN,buff=.20).move_to([0,-6.33,0])
    def construct(self):
        self.challenge()
        self.compare()
        self.derivation()
        self.curve()
        self.pigeon()
    def challenge(self):
        title=self.title('¿HAY DOS CUMPLEAÑOS IGUALES?')
        subtitle=label('23 personas. Encontrá el par.',5.3,34)
        floor=self.foot('Ejemplo de un grupo hipotético.','Comparamos día y mes, no el año.')
        self.addstage(title,subtitle,floor)
        cs=[]
        for i,d in enumerate(dates):
            row=i//5; col=i%5
            x=(col-2)*1.58 if row<4 else (col-1)*1.58
            c=card(d).move_to([x,4.0-row*1.55,0]);cs.append(c)
        self.addstage(*cs)
        # first frame shows the full puzzle; a travelling ripple through all cards draws attention
        self.play(LaggedStart(*[c.animate(rate_func=there_and_back).shift(UP*.12).scale(1.09) for c in cs],lag_ratio=.10),run_time=1.55)
        self.wait(.7)
        a,b=[cs[i] for i in pair]
        # non-selected recede, selected date cards jump forward together
        a2=a.copy().scale(1.24).move_to([-1.24,-3.65,0]);b2=b.copy().scale(1.24).move_to([1.24,-3.65,0])
        for c in [a2,b2]:
            c[0].set_stroke(A,width=5);c[1].set_color(A);c[2].set_color(A)
        self.stage.add(a2,b2)
        self.play(*[c.animate.set_opacity(.32) for i,c in enumerate(cs) if i not in pair],a[0].animate.set_stroke(A,width=4),b[0].animate.set_stroke(A,width=4),TransformFromCopy(a,a2),TransformFromCopy(b,b2),run_time=.9)
        eq=tx('=',58,A,True).move_to([0,-3.65,0])
        answer=label('¡Hay un par!',-4.95,42,A)
        self.stage.add(eq,answer);self.play(FadeIn(eq,scale=1.5),FadeIn(answer,shift=UP*.2),run_time=.35)
        self.play(Indicate(a2[2],color=A,scale_factor=1.13),Indicate(b2[2],color=A,scale_factor=1.13),run_time=.55)
        # payoff before 7 seconds; observation alone stated not proof
        subtitle2=label('¿Qué probabilidad hay de encontrar un par?',5.3,32)
        floor2=self.foot('No se deduce de este ejemplo.','Modelo: 365 fechas equiprobables; cumpleaños independientes.')
        answer2=label('50,73%',-4.95,59,A)
        self.remove(subtitle,answer,floor);self.stage.remove(subtitle,answer,floor);self.addstage(subtitle2,floor2);self.stage.add(answer2)
        self.play(FadeIn(answer2,scale=.8),run_time=.40)
        self.wait(1.1)
    def compare(self):
        self.reset()
        self.addstage(self.title('CAMBIÁ UNA SOLA COSA'),
                      label('La misma cantidad de personas: 23',5.43,34),
                      self.foot('La diferencia no es la cantidad de gente.','Es cuáles pares cuentan como coincidencia.'))
        # controlled comparison: two identical arrangements
        p0=points([-2.17,2.25,0],1.79);p1=points([2.17,2.25,0],1.79)
        left=nodes(p0,r=.095);right=nodes(p1,r=.095)
        left[0].set_color(A).scale(1.42);right[0].set_color(A).scale(1.42)
        name_l=tx('SOLO CON VOS',29,A,True,3.68).move_to([-2.17,4.43,0])
        name_r=tx('CUALQUIER PAR',29,CY,True,3.68).move_to([2.17,4.43,0])
        mid=Line([0,4.55,0],[0,-2.72,0],color=EDGE,stroke_width=2)
        self.addstage(mid,name_l,name_r,left,right)
        ls=edges(p0,[(0,j) for j in range(1,23)],A,1.85,.67)
        rs=[edges(p1,[(i,j) for j in range(i+1,23)],CY,1.25,.33) for i in range(22)]
        cntl=tx('22 pares',44,A,True,3.68).move_to([-2.17,-.30,0])
        cntr=tx('22 pares',44,CY,True,3.68).move_to([2.17,-.30,0])
        self.stage.add(ls,rs[0],cntl,cntr)
        self.play(LaggedStart(*[Create(e) for e in ls],lag_ratio=.065),LaggedStart(*[Create(e) for e in rs[0]],lag_ratio=.065),run_time=1.5)
        self.play(FadeIn(cntl,shift=UP*.2),FadeIn(cntr,shift=UP*.2),run_time=.3)
        # accumulated pair counts, not independent trials; camera and nodes maintain controlled layout
        accum=22
        for i in range(1,22):
            accum+=22-i
            v=tx(f'{accum} pares',44,CY,True,3.68).move_to(cntr)
            newg=rs[i]
            self.stage.add(newg)
            self.play(Create(newg),run_time=.20 if i<5 else .105)
            self.remove(cntr);self.stage.remove(cntr);cntr=v;self.addstage(cntr)
        self.stage.add(cntr)
        pl=tx('5,86%',55,A,True,3.8).move_to([-2.17,-1.45,0]);pr=tx('50,73%',55,G,True,3.8).move_to([2.17,-1.45,0])
        self.stage.add(pl,pr);self.play(FadeIn(pl,scale=.6),FadeIn(pr,scale=1.3),run_time=.7)
        self.addstage(tx('1−(364/365)²²',28,WH,True,3.88).move_to([-2.17,-2.45,0]),tx('23·22/2 = 253',27,WH,True,3.88).move_to([2.17,-2.45,0]))
        self.wait(.5)
        x=label('¿Entonces son 253 intentos independientes?',-3.6,33,WH)
        self.stage.add(x);self.play(FadeIn(x,shift=UP*.3),run_time=.5)
        # rehook: explicit dependency contradiction
        pts=[np.array([-1.75,-4.68,0]),np.array([0,-4.02,0]),np.array([1.75,-4.68,0])]
        ns=VGroup(*[VGroup(Dot(p,radius=.19,color=A),tx(k,24,BG,True).move_to(p)) for p,k in zip(pts,'ABC')])
        es=[Line(pts[i],pts[j],stroke_color=A if k<2 else R,stroke_width=5) for k,(i,j) in enumerate([(0,1),(1,2),(0,2)])]
        self.stage.add(ns,*es)
        answer=label('NO: no son mutuamente independientes',-3.35,28,R)
        self.stage.add(answer)
        self.play(FadeOut(x),FadeIn(answer),FadeIn(ns),Create(es[0]),run_time=.5)
        self.play(Create(es[1]),run_time=.4)
        self.play(Create(es[2]),run_time=.45)
        cap=label('A=B y B=C obligan A=C',-5.38,29,R)
        self.stage.add(cap);self.play(FadeIn(cap,shift=UP*.12),run_time=.3)
        self.wait(1.2)
    def derivation(self):
        self.reset()
        t=self.title('LA TRAMPA: CALCULÁ LO CONTRARIO')
        sub=label('¿Qué chance hay de que TODOS sean distintos?',5.35,34)
        self.addstage(t,sub,self.foot('Cada factor supone que aún no hubo coincidencias.','Así usamos probabilidades condicionales.'))
        # exact 365 squares, 19 rows (last row 5)
        w=.31;cells=[]
        for i in range(365):
            p=np.array([(i%20-9.5)*w,(9-i//20)*w+1.56,0])
            c=Square(w*.88,stroke_color=EDGE,stroke_width=1.2,fill_color=CARD,fill_opacity=1).move_to(p)
            cells.append(c)
        self.addstage(*cells)
        nums=[date(2025,1,1)+timedelta(days=k-1) for k in dates]
        distinct=list(dict.fromkeys(dates))+[133]
        assert len(distinct)==23 and len(set(distinct))==23
        tag=label('Persona 1: 365 de 365 fechas libres',-1.77,32,A)
        self.addstage(tag)
        formula=label('365/365',-2.66,41,WH);self.addstage(formula)
        # shrinking complement displayed simultaneously and animated throughout
        outline=RoundedRectangle(width=7.2,height=.53,corner_radius=.075,stroke_color=WH,stroke_width=2,fill_opacity=0).move_to([0,-4.38,0])
        prob=ValueTracker(1)
        def fillbar():
            q=prob.get_value()
            return VGroup(Rectangle(width=max(.002,7.15*q),height=.48,stroke_width=0,fill_color=CY,fill_opacity=1).move_to([-3.575+3.575*q,-4.38,0]),
                          Rectangle(width=max(.002,7.15*(1-q)),height=.48,stroke_width=0,fill_color=A,fill_opacity=1).move_to([3.575*q,-4.38,0]))
        bar=always_redraw(fillbar)
        self.addstage(bar,outline,label('TODOS DISTINTOS',-3.66,28,CY),label('ALGÚN PAR',-5.04,28,A))
        # each chosen hypothetical distinct date locks precisely one cell
        for i,d in enumerate(distinct):
            n=i+1
            token=person(A,.75).move_to([-.02,4.76,0])
            target=cells[d-1].get_center()
            self.add(token)
            v=label(f'Persona {n}: {365-i} de 365 fechas libres',-1.77,32,A)
            fs={0:'365/365',1:'365/365 · 364/365',2:'365/365 · 364/365 · 363/365'}
            if i>2: fs[i]=f'365/365 · 364/365 · … · {365-i}/365'
            f=label(fs[i],-2.66,38,WH)
            dt=.63 if i<3 else (.50 if i==22 else .19)
            self.remove(tag,formula);self.stage.remove(tag,formula);tag=v;formula=f;self.addstage(tag,formula)
            self.play(token.animate.move_to(target).scale(.30),cells[d-1].animate.set_fill(A,opacity=1),prob.animate.set_value(float(1-p_any(n))),run_time=dt,rate_func=linear)
            self.remove(token)
        # dynamic result from the no-collision path
        final=label('49,27% distintos  |  50,73% algún par',-2.66,34,G)
        self.wait(.45);self.remove(formula);self.stage.remove(formula);self.stage.add(final);self.play(FadeIn(final,shift=UP*.1),run_time=.6)
        self.wait(1.0)
        self.reset()
        self.addstage(self.title('¿POR QUÉ SUPERA EL 50%?'),self.foot('365 fechas equiprobables; cumpleaños independientes.','En la realidad la distribución puede ser diferente.'))
        a=label('P(al menos un par)',4.67,42,CY)
        b=label('= 1 − P(todos distintos)',3.65,41)
        c=label('= 1 − ∏ (365−i)/365',2.47,49,A)
        d=label('i = 0,…,n−1;   1 ≤ n ≤ 365',1.50,30,MU,False)
        self.stage.add(a,b,c,d)
        self.play(LaggedStart(*[Write(q) for q in (a,b,c,d)],lag_ratio=.22),run_time=2.2)
        # complement represented as an active partition rather than static formula
        teal=Rectangle(width=7.2,height=1,stroke_width=0,fill_color=CY,fill_opacity=1).move_to([0,-.45,0])
        gold=Rectangle(width=7.2*float(p_any(23)),height=1,stroke_width=0,fill_color=A,fill_opacity=1).align_to(teal,RIGHT).align_to(teal,UP)
        self.stage.add(teal,gold)
        self.play(GrowFromEdge(teal,LEFT),run_time=.5)
        self.play(GrowFromEdge(gold,RIGHT),run_time=.85)
        self.addstage(tx('49,27%',37,BG,True).move_to([-1.85,-.45,0]),tx('50,73%',37,BG,True).move_to([1.8,-.45,0]))
        result=label('La coincidencia gana.',-2.0,50,G)
        self.stage.add(result);self.play(FadeIn(result,scale=.7),run_time=.55)
        self.wait(.7)
    def curve(self):
        self.reset()
        self.addstage(self.title('¿CUÁNDO SE VUELVE PROBABLE?'),
                      self.foot('Valores exactos para grupos de n personas.','Las líneas unen n enteros como guía.'))
        axes=Axes(x_range=[0,60,10],y_range=[0,1,.25],x_length=6.7,y_length=6.2,
                  axis_config={'include_tip':False,'color':MU,'stroke_width':2}).move_to([.28,.95,0])
        self.addstage(axes)
        for n in [0,10,20,30,40,50,60]:self.addstage(tx(n,22,MU).next_to(axes.c2p(n,0),DOWN,buff=.13))
        for p in [0,.25,.5,.75,1]:self.addstage(tx(str(int(p*100))+'%',22,MU).next_to(axes.c2p(0,p),LEFT,buff=.12))
        self.addstage(DashedLine(axes.c2p(0,.5),axes.c2p(60,.5),color=A,stroke_opacity=.9,stroke_width=2))
        self.addstage(label('Personas (n)',-2.80,27,WH,False))
        nv=ValueTracker(1)
        vals=[float(p_any(n)) for n in range(61)]
        def interpolated(v):
            k=min(int(v),59);return vals[k]+(v-k)*(vals[k+1]-vals[k])
        def tracer():
            v=nv.get_value();k=int(v)
            pts=[axes.c2p(n,vals[n]) for n in range(k+1)]
            if v>k:pts.append(axes.c2p(v,interpolated(v)))
            if len(pts)<2:pts=[pts[0],pts[0]+RIGHT*.0001]
            return VGroup(VMobject(stroke_color=CY,stroke_width=5).set_points_as_corners(pts),Dot(pts[-1],radius=.135,color=A))
        trace=always_redraw(tracer);self.addstage(trace)
        info=always_redraw(lambda:label(f'{round(nv.get_value()):02d} personas  /  {pct(p_any(round(nv.get_value())))}',-4.08,40,A))
        self.addstage(info)
        self.play(nv.animate.set_value(22),run_time=2.7,rate_func=linear)
        dot22=Dot(axes.c2p(22,vals[22]),radius=.12,color=MU);self.addstage(dot22)
        l22=tx('22: 47,57%',25,MU,True).move_to(axes.c2p(22,vals[22])+RIGHT*1.50+DOWN*.53)
        self.stage.add(l22);self.play(FadeIn(l22),run_time=.35)
        self.play(nv.animate.set_value(23),run_time=.7)
        dot23=Dot(axes.c2p(23,vals[23]),radius=.15,color=G);self.addstage(dot23)
        l23=tx('23: 50,73%',26,G,True).move_to(axes.c2p(23,vals[23])+LEFT*1.02+UP*.6)
        self.stage.add(l23);self.play(FadeIn(l23),Indicate(dot23,color=G,scale_factor=2),run_time=.6)
        self.wait(.7)
        self.play(nv.animate.set_value(57),run_time=2.5,rate_func=linear)
        self.addstage(Dot(axes.c2p(57,vals[57]),radius=.14,color=G))
        l57=tx('57: 99,01%',28,G,True).move_to(axes.c2p(57,vals[57])+LEFT*1.05+DOWN*.67)
        self.stage.add(l57);self.play(FadeIn(l57),run_time=.4)
        self.wait(.7)
    def pigeon(self):
        self.reset()
        self.addstage(self.title('¿Y PARA QUE SEA SEGURO?'),label('Un año de 365 días',5.3,34),self.foot('Principio del palomar.','La garantía no necesita uniformidad ni independencia.'))
        w=.31;cells=[]
        for i in range(365):
            p=np.array([(i%20-9.5)*w,(9-i//20)*w+1.37,0])
            c=Square(w*.88,stroke_color=EDGE,stroke_width=1.2,fill_color=CARD,fill_opacity=1).move_to(p);cells.append(c)
        self.addstage(*cells)
        # counter climbs by real occupancy, one cell per date
        occupancy=ValueTracker(0)
        counter=always_redraw(lambda:label(f'{int(round(occupancy.get_value()))} / 365 fechas ocupadas',-2.1,38,CY))
        self.addstage(counter)
        def sync_cells(g):
            k=int(round(occupancy.get_value()))
            for i,c in enumerate(cells):
                c.set_fill(CY if i<k else CARD,.90 if i<k else 1)
        updater=VGroup(*cells);updater.add_updater(sync_cells);self.add(updater)
        self.play(occupancy.animate.set_value(365),run_time=2.7,rate_func=linear)
        updater.clear_updaters();self.remove(updater);self.add(*cells)
        p=cells[133].get_center()
        ball=VGroup(person(A,1.8),tx('366',29,A,True).shift(DOWN*.63)).move_to([0,-3.6,0])
        self.addstage(ball)
        self.play(ball.animate.move_to(p).scale(.30),run_time=.8)
        mark=SurroundingRectangle(cells[133],buff=.06,color=R,stroke_width=5)
        self.stage.add(mark)
        self.play(Create(mark),cells[133].animate.set_fill(R,1),FadeOut(ball),run_time=.5)
        result=label('366 personas: 100%',-3.7,50,A)
        self.stage.add(result);self.play(FadeIn(result,scale=.75),run_time=.65)
        # contrast final thresholds to reinforce learning
        last=label('23 → 50,73%  ·  57 → 99,01%',-4.79,36,WH)
        self.stage.add(last);self.play(FadeIn(last,shift=UP*.2),run_time=.55)
        self.wait(1.5)
