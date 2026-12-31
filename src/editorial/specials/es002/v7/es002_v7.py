"""Narrative adaptation to actual voice, preserving v5 hook and coherent shared geometries."""
from es002_v6_continuacion import *
from pathlib import Path
import json,os
P=Path(__file__).resolve().parent
timeline=json.loads((P.parent/'output'/'timeline.json').read_text())
B=timeline['boundaries_frames'];FR=24;PILOT_FR=217
class ES002V7(ES002V6Continuacion):
    def setup(self):
        super().setup();self.frames_plan=[]
    def play(self,*args,**kwargs):
        d=kwargs.get('run_time',None)
        assert d is not None and round(d*FR)>0
        self.frames_plan.append(round(d*FR))
        r=super().play(*args,**kwargs)
        Path(os.environ.get('ES002_PLAN_PATH',str(P.parent/'output'/'render_frames_plan.json'))).write_text(json.dumps(self.frames_plan))
        return r
    def pace(self,d,weights):
        # exact integer-frame subdivisions, to keep each segment aligned to narration
        n=round(d*FR); q=np.rint(np.cumsum(np.array(weights)/sum(weights)*n)).astype(int)
        q=np.diff(np.r_[0,q]); assert min(q)>0
        return [i/FR for i in q]
    def span(self,i):return (B[i]-B[i-1])/FR
    def construct(self):
        self.compare_story()
        self.calendar_story()
        self.curve_story()
        self.pigeon_story()
        self.return_story()
    def compare_story(self):
        self.cut(74,47.1,1)
        self.p=points23();p=self.p;self.pairs=list(combinations(range(23),2));pair=(0,17);ref=10
        self.ns=VGroup(*[ball(z,.26*1.65 if k in pair else .26,A if k in pair else CY)for k,z in enumerate(p)])
        self.web=VGroup(*[edge(p[i],p[j],CY,1.15,.18)for i,j in self.pairs if (i,j)!=pair])
        self.match=edge(p[0],p[17],A,8,1);self.halo=edge(p[0],p[17],A,20,.12)
        self.rings=VGroup(*[Circle(radius=r,color=CY,stroke_width=1.2,stroke_opacity=.12).shift(OUT*z)for r,z in [(2.75,2.65),(2.95,0),(2.75,-2.65)]])
        self.add(self.rings,self.web,self.match,self.halo,self.ns)
        self.title=lab('23 PERSONAS',6.55,54,CY2);self.desc=lab('253 PARES POSIBLES',5.64,39,CY2)
        self.pct=lab('50,73%',-5.1,82,A);self.caption=lab('de que al menos un par coincida',-6.16,28,WH)
        self.foot=lab('365 fechas equiprobables · cumpleaños independientes',-7.08,20,MU)
        self.fix(self.title,self.desc,self.pct,self.caption,self.foot)
        # After exact pilot, finish first two voice sentences in same space.
        rem=(B[2]-PILOT_FR)/FR;assert rem>1.0
        d1,d2=self.pace(rem,[.45,.55])
        self.move_camera(theta=75*DEGREES,phi=66*DEGREES,zoom=.94,run_time=d1)
        self.desc=self.change(self.desc,lab('365 FECHAS · ¿23 PERSONAS?',5.64,40,CY2))
        self.move_camera(theta=105*DEGREES,phi=78*DEGREES,zoom=.96,run_time=d2)
        # cue 3: same people, star graph, no changing hypothesis midway
        self.unfix(self.pct,self.caption)
        self.desc=self.change(self.desc,lab('¿SOLO CON VOS?',5.64,44,CY2))
        star=VGroup(*[edge(p[ref],p[k],A,3.4,.86)for k in range(23)if k!=ref])
        d=self.pace(self.span(3),[.4,.28,.32])
        self.move_camera(theta=72*DEGREES,phi=76*DEGREES,zoom=1.09,added_anims=[FadeOut(self.web),FadeOut(self.match),FadeOut(self.halo),self.ns[0].animate.scale(1/1.65).set_color(CY),self.ns[17].animate.scale(1/1.65).set_color(CY),self.ns[ref].animate.scale(1.6).set_color(A),LaggedStart(*[Create(e)for e in star],lag_ratio=.04)],run_time=d[0])
        self.num=lab('22 pares',-5.05,48,WH);self.pct=lab('5,86%',-6.04,65,A);self.fix(self.num,self.pct);self.pct.set_opacity(0)
        self.move_camera(theta=15*DEGREES,phi=70*DEGREES,zoom=1.05,added_anims=[self.pct.animate.set_opacity(1)],run_time=d[1])
        self.move_camera(theta=-25*DEGREES,phi=78*DEGREES,zoom=1.07,run_time=d[2],rate_func=linear)
        # cue 4: expand same star, all C(23,2) edges
        self.desc=self.change(self.desc,lab('CUALQUIER PAR',5.64,44,CY2));self.unfix(self.num,self.pct)
        more=VGroup(*[edge(p[i],p[j],CY,1.1,.26)for i,j in self.pairs if ref not in (i,j)])
        d=self.pace(self.span(4),[.55,.45])
        self.move_camera(theta=-65*DEGREES,phi=79*DEGREES,zoom=1.09,added_anims=[LaggedStart(*[Create(e)for e in more],lag_ratio=.002),star.animate.set_stroke(CY,width=1.1,opacity=.26),self.ns[ref].animate.scale(1/1.6).set_color(CY)],run_time=d[0],rate_func=linear)
        self.num=lab('23·22/2 = 253 pares',-4.97,42,CY2);self.pct=lab('50,73%',-6.05,67,A);self.fix(self.num,self.pct);self.pct.set_opacity(0)
        self.move_camera(theta=-100*DEGREES,phi=71*DEGREES,zoom=1.,added_anims=[self.pct.animate.set_opacity(1)],run_time=d[1])
        # cue 5: keep same room, three actual points become visible thought experiment.
        self.desc=self.change(self.desc,lab('¿SUMAR 253 PROBABILIDADES?',5.64,37,CY2));self.unfix(self.num,self.pct)
        ids=[0,10,17];rest=VGroup(*[n for i,n in enumerate(self.ns) if i not in ids])
        ps=[p[i]for i in ids];tri=[self.ns[i]for i in ids]
        labels=[txt(k,32,WH).move_to(x+OUT*.6)for k,x in zip(['Ana','Bruno','Carla'],ps)]
        d=self.pace(self.span(5),[.28,.23,.23,.26])
        self.move_camera(theta=-50*DEGREES,phi=62*DEGREES,zoom=1.13,added_anims=[FadeOut(star),FadeOut(more),rest.animate.set_color(DIM).set_opacity(.23),*[x.animate.scale(1.45)for x in tri]],run_time=d[0])
        self.add_fixed_orientation_mobjects(*labels)
        self.caption=lab('Ana y Bruno coinciden',-5.0,44,A);self.fix(self.caption)
        e1=edge(ps[0],ps[1],A,7,1);e2=edge(ps[1],ps[2],A,7,1);e3=edge(ps[0],ps[2],G,8,1)
        self.move_camera(theta=-20*DEGREES,phi=67*DEGREES,zoom=1.1,added_anims=[Create(e1),tri[0].animate.set_color(A),tri[1].animate.set_color(A)],run_time=d[1])
        self.caption=self.change(self.caption,lab('Y Bruno y Carla coinciden',-5.0,44,A))
        self.move_camera(theta=5*DEGREES,phi=72*DEGREES,zoom=1.08,added_anims=[Create(e2),tri[2].animate.set_color(A)],run_time=d[2])
        self.caption=self.change(self.caption,lab('Entonces Ana y Carla coinciden',-5.0,43,G));self.fix(lab('NO son mutuamente independientes',-6.04,33,WH))
        self.move_camera(theta=32*DEGREES,phi=77*DEGREES,zoom=1.0,added_anims=[Create(e3)],run_time=d[3])
        self.remove_fixed_orientation_mobjects(*labels);self.remove(*labels);self.triangle_edges=VGroup(e1,e2,e3)
    def calendar_story(self):
        # cue6: same spheres flow into 365 date cells (actual 12-month calendar)
        self.unfix(*list(self._fixed)[1:]);self.fix(lab('CALCULEMOS LO CONTRARIO',6.48,43,CY2),lab('Todos con fechas distintas',5.58,37,WH))
        cells,pts,rings=month_cylinder();self.cells=cells;self.pts=pts
        distinct=list(dict.fromkeys(EX))+[133];assert len(set(distinct))==23
        d=self.pace(self.span(6),[.40,.34,.26])
        # diagram transitions from room to calendar; objects are shared, not unrelated cards
        # Cohort itself becomes a small central reservoir; each actual member will move to a date.
        waits=[np.array([.55*np.cos(k*2.4),.55*np.sin(k*2.4),-2.2+4.4*k/22]) for k in range(23)]
        self.move_camera(theta=-36*DEGREES,phi=77*DEGREES,zoom=.92,added_anims=[FadeIn(cells),FadeIn(rings),FadeOut(self.rings),FadeOut(self.triangle_edges),*[m.animate.set_color(CY).set_opacity(.8).move_to(z).scale(.22/max(.1,m.width))for m,z in zip(self.ns,waits)]],run_time=d[0])
        # remove all old geometry except calendar and fixed labels
        for x in list(self.mobjects):
            if x not in self._fixed and x not in (cells,rings):self.remove(x)
        self.waiting=list(self.ns);self.add(*self.waiting)
        self.count=lab('365 fechas equiprobables',4.68,29,WH);self.fix(self.count)
        self.bcap=lab('TODOS DISTINTOS   |   ALGÚN PAR',-3.98,29,MU);self.fix(self.bcap)
        q=ValueTracker(1);self.bar=self.render_bar(q);self.fix(self.bar)
        self.fact=lab('365/365',-5.64,38,WH);self.fix(self.fact)
        self.move_camera(theta=0*DEGREES,phi=78*DEGREES,zoom=.90,run_time=d[1])
        self.place_date(distinct,0,d[2],0,19)
        # cue7: conditional steps: second, third, then remaining 20 distinct illustrative dates
        ds=self.pace(self.span(7),[.24,.25,.51])
        self.place_date(distinct,1,ds[0],19,35);self.place_date(distinct,2,ds[1],35,53)
        tail=self.pace(ds[2],[1]*20)
        for k,(i,dd) in enumerate(zip(range(3,23),tail)):self.place_date(distinct,i,dd,53+k*2.2,53+(k+1)*2.2)
        # cue8: multiply then complement; final value emerges from partitions
        d=self.pace(self.span(8),[.52,.48])
        self.unfix(self.fact,self.bcap,self.count);self.fact=lab('P = 1 − ∏ [(365−i)/365]',-5.4,38,A);self.fix(self.fact,lab('i=0,…,n−1;  1≤n≤365',-6.12,28,MU))
        self.fix(lab('49,27% distintos   |   50,73% algún par',-3.98,31,WH),lab('365 fechas posibles • 12 meses',4.68,29,MU))
        self.move_camera(theta=113*DEGREES,phi=84*DEGREES,zoom=.88,run_time=d[0])
        # curve grows from output of same probability calculation
        self._start_curve()
        self.play(self.nv.animate.set_value(22),run_time=self.pace(d[1],[.34,.66])[0],rate_func=linear)
        self._mark22()
        self.play(self.nv.animate.set_value(23),run_time=self.pace(d[1],[.34,.66])[1],rate_func=lambda t:min(1.,3.4*t))
        self._mark23()
    def place_date(self,distinct,i,d,t0,t1):
        dateidx=distinct[i];target=self.pts[dateidx-1];token=self.waiting[i];token.set_color(A);self.add(token)
        self.count=self.change(self.count,lab(f'Persona {i+1}: {365-i}/365 fechas libres',4.68,30,WH))
        f=['365/365','365/365 · 364/365','365/365 · 364/365 · 363/365']
        self.fact=self.change(self.fact,lab(f[i] if i<3 else f'365/365 · 364/365 · … · {365-i}/365',-5.64,34,WH))
        bar=self.render_bar(ValueTracker(float(1-p_any(i+1))))
        self.move_camera(theta=t1*DEGREES,phi=(74+4*np.sin((i+1)*.35))*DEGREES,zoom=.92,added_anims=[token.animate.move_to(target).scale(.55),self.cells[dateidx-1].animate.set_fill(A,opacity=1).set_stroke(A,width=2),Transform(self.bar,bar)],run_time=d,rate_func=linear)
        self.remove(token)
    def _start_curve(self):
        self.cut(0,-90,1)
        self.fix(lab('¿CUÁNDO SUPERA EL 50%?',6.52,45,CY2),lab('Probabilidad de al menos un par',5.62,34,WH))
        ax=Axes(x_range=[0,60,10],y_range=[0,1,.25],x_length=6.75,y_length=7.3,axis_config={'include_tip':False,'color':MU,'stroke_width':2}).move_to([.25,.8,0]);self.ax=ax;self.add(ax)
        for n in range(0,61,10):self.add(txt(str(n),22,MU).next_to(ax.c2p(n,0),DOWN,buff=.12))
        for f in [0,.25,.5,.75,1]:self.add(txt(f'{int(f*100)}%',22,MU).next_to(ax.c2p(0,f),LEFT,buff=.09))
        self.add(DashedLine(ax.c2p(0,.5),ax.c2p(60,.5),color=A,stroke_width=2,stroke_opacity=.67),txt('Personas (n)',26,MU).move_to([0,-3.67,0]))
        self.vals=[float(p_any(n))for n in range(61)];self.nv=ValueTracker(1)
        def reveal():
            v=self.nv.get_value();k=int(v);vals=self.vals;pp=[ax.c2p(i,vals[i])for i in range(k+1)]
            if v>k:pp.append(ax.c2p(v,vals[k]+(v-k)*(vals[k+1]-vals[k])))
            if len(pp)<2:pp+=[pp[0]+RIGHT*.001]
            return VGroup(VMobject(stroke_color=CY2,stroke_width=5).set_points_as_corners(pp),Dot(pp[-1],radius=.26,color=A,fill_opacity=.17,stroke_width=0),Dot(pp[-1],radius=.12,color=A))
        self.add(always_redraw(reveal))
        self.fix(always_redraw(lambda:lab(f'{round(self.nv.get_value()):02d} personas  /  {pct(p_any(round(self.nv.get_value())))}',-5.23,45,A)),lab('Valores exactos para n entero; línea como guía',-6.34,25,MU))
    def _mark22(self):
        p=self.ax.c2p(22,self.vals[22]);self.add(Dot(p,radius=.12,color=MU),txt('22: 47,57%',28,MU).move_to(p+RIGHT*1.48+DOWN*.63))
    def _mark23(self):
        p=self.ax.c2p(23,self.vals[23]);self.add(Dot(p,radius=.16,color=G),txt('23: 50,73%',29,G).move_to(p+LEFT*.95+UP*.65))
    def curve_story(self):
        d=self.pace(self.span(9),[.60,.40])
        self.play(self.nv.animate.set_value(57),run_time=d[0],rate_func=linear)
        p=self.ax.c2p(57,self.vals[57]);m=Dot(p,radius=.14,color=G);self.add(m,txt('57: 99,01%',29,G).move_to(p+LEFT*.65+DOWN*1.35));self.play(Indicate(m,color=G,scale_factor=2.4),run_time=d[1])
    def pigeon_story(self):
        self.cut(76,-28,1.06)
        self.fix(lab('¿Y CUÁNDO ES SEGURO?',6.48,46,CY2),lab('Un año: 365 fechas posibles',5.58,34,WH))
        cells,pts,rings=month_cylinder();self.add(rings,cells);occ=ValueTracker(57)
        def fill(g):
            k=int(round(occ.get_value()))
            for i,s in enumerate(g):s.set_fill(CY if i<k else DIM,opacity=.9 if i<k else .13)
        cells.add_updater(fill);cnt=lab('Una fecha libre por cada persona',-4.85,35,CY2);self.fix(cnt)
        d=self.pace(self.span(10),[.53,.25,.22])
        self.move_camera(theta=24*DEGREES,phi=83*DEGREES,zoom=1.07,added_anims=[occ.animate.set_value(365)],run_time=d[0],rate_func=linear);cells.clear_updaters();self.unfix(cnt);self.fix(lab('365 personas, 365 fechas distintas',-4.85,35,CY2))
        target=pts[133];radial=target.copy();radial[2]=0;radial/=np.linalg.norm(radial);angle=np.arctan2(radial[1],radial[0]);n=ball(target+radial*2.0+OUT*.7,.44,A,(6,12));self.add(n)
        self.move_camera(theta=142*DEGREES,phi=68*DEGREES,zoom=1.01,added_anims=[n.animate.move_to(target).scale(.30),cells[133].animate.set_fill(R,opacity=1).set_stroke(R,width=3)],run_time=d[1]);self.remove(n)
        mark=Circle(radius=.51,color=R,stroke_width=5).rotate(PI/2,axis=UP).rotate(angle,axis=OUT).move_to(target+radial*.12)
        ans=lab('366 PERSONAS → 100%',-5.98,49,A);self.fix(ans,lab('Principio del palomar • no depende de probabilidades',-7.02,24,MU));ans.set_opacity(0)
        self.move_camera(theta=155*DEGREES,phi=76*DEGREES,zoom=.96,added_anims=[ans.animate.set_opacity(1),Create(mark)],run_time=d[2])
    def return_story(self):
        self.cut(74,47.1,1)
        p=points23();ns=VGroup(*[ball(z,.26*1.65 if k in (0,17) else .26,A if k in (0,17) else CY)for k,z in enumerate(p)])
        self.add(ns)
        self.fix(lab('23 PERSONAS',6.55,54,CY2),lab('CUALQUIER PAR',5.64,39,CY2),lab('50,73%',-5.1,82,A),lab('de que al menos un par coincida',-6.16,28,WH),lab('365 fechas equiprobables · cumpleaños independientes',-7.08,20,MU))
        web=VGroup(*[edge(p[i],p[j],CY,1.15,.25)for i,j in combinations(range(23),2)if (i,j)!=(0,17)])
        pair=edge(p[0],p[17],A,8,1);d=self.pace(self.span(11),[.58,.42])
        self.move_camera(theta=-12*DEGREES,phi=79*DEGREES,zoom=1.08,added_anims=[LaggedStart(*[Create(e)for e in web],lag_ratio=.002),Create(pair)],run_time=d[0],rate_func=linear)
        self.move_camera(theta=-65*DEGREES,phi=70*DEGREES,zoom=1.,run_time=d[1],rate_func=linear)
