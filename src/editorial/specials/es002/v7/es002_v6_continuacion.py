from manim import *
from model import *
from itertools import combinations
from datetime import date,timedelta
import calendar, math, numpy as np
config.frame_width=9
config.frame_height=16
BG='#041018'; CY='#22E7EA'; CY2='#63F4F7'; A='#FFBC53'; WH='#F4FFFF'; MU='#A1C0CC'; DIM='#266779'; R='#FF7185'; G='#8AF0AC'
def txt(s,size,color=WH,maxw=8.16):
    t=Text(str(s),font='DejaVu Sans',font_size=size,color=color,weight='BOLD')
    if t.width>maxw:t.scale_to_fit_width(maxw)
    return t

def lab(s,y,size,color=WH):return txt(s,size,color).move_to([0,y,0])

def ball(p,r=.26,c=CY,res=(5,10)):
    m=Dot3D(p,radius=r,color=c,resolution=res)
    m.set_stroke(c,width=.22,opacity=.4)
    return m

def points23():
    p=[]
    for n,z,r,off in [(8,2.65,2.75,-.88),(7,0,2.95,-.37),(8,-2.65,2.75,.35)]:
        for k in range(n):
            theta=TAU*k/n+off
            p.append(np.array([r*np.cos(theta),r*np.sin(theta),z+.34*np.sin(2*theta)]))
    return p

def edge(a,b,c=CY,width=1.3,op=.3):return Line(a,b,color=c,stroke_width=width,stroke_opacity=op)

def month_cylinder():
    cells=[]; pts=[]; rings=[]; lengths=[]
    for m in range(1,13):
        n=calendar.monthrange(2025,m)[1];lengths.append(n)
        z=(5.5-(m-1))*.53
        off=(m%2)*.08
        for k in range(n):
            theta=TAU*k/n+off
            p=np.array([2.66*np.cos(theta),2.66*np.sin(theta),z])
            # each actual date occupies one tangent tile, with real XYZ position
            sq=Square(side_length=.29,stroke_color='#326B76',stroke_width=1.2,fill_color=DIM,fill_opacity=.13)
            sq.rotate(PI/2,axis=UP).rotate(theta,axis=OUT).move_to(p)
            cells.append(sq);pts.append(p)
        rings.append(Circle(radius=2.66,color=CY,stroke_width=.75,stroke_opacity=.10).shift(OUT*z))
    assert len(cells)==365 and sum(lengths)==365
    return VGroup(*cells),pts,VGroup(*rings)

class ES002V6Continuacion(ThreeDScene):
    def setup(self):
        self.camera.background_color=BG
        self._fixed=[]
    def fix(self,*obj):
        self.add_fixed_in_frame_mobjects(*obj);self._fixed.extend(obj)
    def unfix(self,*obj):
        self.remove_fixed_in_frame_mobjects(*obj);self.remove(*obj)
        for m in obj:
            if m in self._fixed:self._fixed.remove(m)
    def change(self,old,new):
        self.unfix(old);self.fix(new);return new
    def cut(self,phi,theta,zoom=1):
        # Intentional cut to a different physical demonstration; no blank title cards.
        for m in list(self._fixed):self.remove_fixed_in_frame_mobjects(m)
        self.clear();self._fixed=[]
        self.set_camera_orientation(phi=phi*DEGREES,theta=theta*DEGREES,zoom=zoom)
        self.fix(lab('INTELLECTA   •   ESPECIAL 002',7.52,19,MU))
    def render_bar(self,v):
        # partition fixed on screen. One continuous complementary probability.
        q=float(v.get_value());w=7.28; y=-4.67
        br=RoundedRectangle(width=w+.05,height=.46,corner_radius=.06,stroke_color=WH,stroke_width=1.4,fill_opacity=0).move_to([0,y,0])
        a=Rectangle(width=max(.001,w*q),height=.42,stroke_width=0,fill_color=CY,fill_opacity=1).move_to([-w/2+w*q/2,y,0])
        b=Rectangle(width=max(.001,w*(1-q)),height=.42,stroke_width=0,fill_color=A,fill_opacity=1).move_to([w*q/2,y,0])
        return VGroup(a,b,br)
    def construct(self):
        self.compare()
        self.dependency()
        self.complement()
        self.curve()
        self.pigeon()
    def compare(self):
        # same cohort, same coordinates as the accepted v5 opening
        self.cut(74,47.1,1.0)
        p=points23();pairs=list(combinations(range(23),2));assert len(pairs)==253
        pair=(0,17);ref=10
        ns=VGroup(*[ball(z,.26*1.65 if k in pair else .26,A if k in pair else CY) for k,z in enumerate(p)])
        web=VGroup(*[edge(p[i],p[j],CY,1.15,.18) for i,j in pairs if (i,j)!=pair])
        match=edge(p[pair[0]],p[pair[1]],A,8,1)
        halo=edge(p[pair[0]],p[pair[1]],A,20,.12)
        rings=VGroup(*[Circle(radius=r,color=CY,stroke_width=1.2,stroke_opacity=.12).shift(OUT*z) for r,z in [(2.75,2.65),(2.95,0),(2.75,-2.65)]])
        t=lab('23 PERSONAS',6.55,54,CY2);s=lab('253 PARES POSIBLES',5.64,39,CY2)
        b=lab('50,73%',-5.1,82,A);c=lab('de que al menos un par coincida',-6.16,28,WH)
        mdl=lab('365 fechas equiprobables · cumpleaños independientes',-7.08,20,MU)
        self.fix(t,s,b,c,mdl);self.add(rings,web,match,halo,ns)
        # reveal the controlled change: keep every position fixed, restrict accepted pairs
        self.wait(.2)
        s=self.change(s,lab('¿SOLO CON VOS?',5.64,45,CY2))
        self.unfix(b,c)
        star=VGroup(*[edge(p[ref],p[k],A,3.3,.86)for k in range(23)if k!=ref])
        self.move_camera(theta=12*DEGREES,phi=76*DEGREES,zoom=1.10,
             added_anims=[FadeOut(web),FadeOut(match),FadeOut(halo),
             ns[pair[0]].animate.scale(1/1.65).set_color(CY),ns[pair[1]].animate.scale(1/1.65).set_color(CY),
             ns[ref].animate.scale(1.6).set_color(A),
             LaggedStart(*[Create(e)for e in star],lag_ratio=.035)],
             run_time=2.0,rate_func=smooth)
        c22=lab('22 pares',-5.05,48,WH);r22=lab('5,86%',-6.04,65,A)
        self.fix(c22,r22);r22.set_opacity(0)
        self.move_camera(theta=-6*DEGREES,phi=72*DEGREES,zoom=1.04,added_anims=[r22.animate.set_opacity(1)],run_time=.95)
        self.wait(.65)
        # re-expand same set, the mathematical distinction is visible in geometry
        s=self.change(s,lab('CUALQUIER PAR',5.64,44,CY2));self.unfix(c22,r22)
        rest=[(i,j)for i,j in pairs if ref not in (i,j)]
        assert len(rest)==231 and len(star)==22
        more=VGroup(*[edge(p[i],p[j],CY,1.1,.35) for i,j in rest])
        self.move_camera(theta=-47*DEGREES,phi=79*DEGREES,zoom=1.09,
             added_anims=[LaggedStart(*[Create(e) for e in more],lag_ratio=.002),star.animate.set_stroke(CY,width=1.1,opacity=.35),ns[ref].animate.scale(1/1.6).set_color(CY)],
             run_time=2.0,rate_func=linear)
        f=lab('23·22/2 = 253 pares',-4.97,42,CY2);r=lab('50,73%',-6.05,67,A)
        self.fix(f,r);r.set_opacity(0)
        self.move_camera(theta=-66*DEGREES,phi=72*DEGREES,zoom=1.0,added_anims=[r.animate.set_opacity(1)],run_time=.8)
        self.wait(.55)
    def dependency(self):
        self.cut(64,-68,1.03)
        h=lab('¿253 PRUEBAS INDEPENDIENTES?',6.45,40,CY2)
        st=lab('Una hipótesis: fechas A, B y C',5.50,34,WH)
        self.fix(h,st)
        ps=[np.array([-2.15,-.9,1.20]),np.array([0,1.7,2.1]),np.array([2.2,-.95,-1.05])]
        a,b,c=[ball(p,.59,CY,(12,24))for p in ps];self.add(a,b,c)
        # anchored face-camera label beside each 3D sphere (not over body)
        labs=[txt(k,48,WH).move_to(p+OUT*(1.12 if k!='C' else -1.12)) for k,p in zip('ABC',ps)]
        self.add_fixed_orientation_mobjects(*labs); self.add(*labs)
        eq1=edge(ps[0],ps[1],A,8,1);eq2=edge(ps[1],ps[2],A,8,1);forced=edge(ps[0],ps[2],G,10,1)
        m1=lab('Si A = B',-4.87,42,A)
        self.fix(m1);m1.set_opacity(0)
        self.move_camera(theta=-42*DEGREES,phi=73*DEGREES,zoom=1.14,
                         added_anims=[Create(eq1),a.animate.set_color(A),b.animate.set_color(A),m1.animate.set_opacity(1)],run_time=1.15)
        m1=self.change(m1,lab('Y B = C',-4.87,42,A))
        self.move_camera(theta=-25*DEGREES,phi=64*DEGREES,zoom=1.12,
                         added_anims=[Create(eq2),c.animate.set_color(A)],run_time=1.0)
        m1=self.change(m1,lab('Entonces A = C',-4.87,45,G))
        no=lab('NO son mutuamente independientes.',-6.04,34,WH);self.fix(no);no.set_opacity(0)
        self.move_camera(theta=5*DEGREES,phi=75*DEGREES,zoom=1.06,
                         added_anims=[Create(forced),no.animate.set_opacity(1)],run_time=1.1)
        self.wait(1.0)
        self.remove_fixed_orientation_mobjects(*labs)
    def complement(self):
        self.cut(77,-36,.92)
        ttl=lab('CALCULEMOS LO CONTRARIO',6.48,43,CY2)
        sub=lab('Todos con fechas distintas',5.58,37,WH)
        self.fix(ttl,sub)
        cells,pts,rings=month_cylinder()
        self.add(rings,cells)
        # Real 12-month non-leap calendar, not uniform 31-day approximation.
        count=lab('365 fechas posibles',4.68,29,MU);self.fix(count)
        factors=lab('365/365',-5.64,38,WH);self.fix(factors)
        bar_caption=lab('TODOS DISTINTOS   |   ALGÚN PAR',-3.98,29,MU);self.fix(bar_caption)
        q=ValueTracker(1);bar=self.render_bar(q);self.fix(bar)
        # each factor uses exactly one hypothetical distinct day
        distinct=list(dict.fromkeys(EX))+[133];assert len(set(distinct))==23
        for i,d in enumerate(distinct):
            # choose date in actual calendar, and animate an incoming spatial person.
            n=i+1; target=pts[d-1]
            token=ball(np.array([0.,0.,target[2]+.5]),.21,A,(4,8));self.add(token)
            new_count=lab(f'Persona {n}: {365-i}/365 fechas libres',4.68,30,WH)
            count=self.change(count,new_count)
            f=['365/365','365/365 · 364/365','365/365 · 364/365 · 363/365']
            fstr=f[i] if i<3 else f'365/365 · 364/365 · … · {365-i}/365'
            factors=self.change(factors,lab(fstr,-5.64,34,WH))
            val=float(1-p_any(n));targetbar=self.render_bar(ValueTracker(val))
            # fixed graphic becomes same geometry with new widths. Text never interpolates.
            self.move_camera(theta=(-36+2.65*n)*DEGREES,phi=(74+4*np.sin(n*.35))*DEGREES,zoom=.92,
                added_anims=[token.animate.move_to(target).scale(.40),cells[d-1].animate.set_fill(A,opacity=1).set_stroke(A,width=2),Transform(bar,targetbar),q.animate.set_value(val)],
                run_time=.65 if i<3 else (.55 if i==22 else .22),rate_func=linear)
            self.remove(token)
        # camera reveals depth and the complementary probability in same scene, not a formula slide
        count=self.change(count,lab('365 fechas posibles • 12 meses',4.68,29,MU))
        self.unfix(factors,sub)
        sub=lab('P(algún par) = 1 − P(todos distintos)',5.58,33,WH);self.fix(sub)
        factors=lab('P = 1 − ∏ [(365−i)/365]',-5.45,39,A);self.fix(factors)
        lim=lab('i=0,…,n−1;  1≤n≤365',-6.12,28,MU);self.fix(lim)
        self.unfix(bar_caption)
        bar_caption=lab('49,27% distintos   |   50,73% algún par',-3.98,31,WH);self.fix(bar_caption)
        self.move_camera(theta=50*DEGREES,phi=85*DEGREES,zoom=.87,run_time=1.05)
        foot=lab('365 fechas equiprobables • cumpleaños independientes',-7.06,21,MU);self.fix(foot)
        self.move_camera(theta=70*DEGREES,phi=72*DEGREES,zoom=.90,run_time=1.0)
        self.wait(1.1)
    def curve(self):
        # Probability curve lives naturally in 2 dimensions, so change from spatial object
        # to a clear time-evolving Cartesian plot. No decorative depth that distorts values.
        self.cut(0,-90,1.0)
        self.fix(lab('¿CUÁNDO SUPERA EL 50%?',6.52,45,CY2),
                 lab('Probabilidad de al menos un par',5.62,34,WH))
        axes=Axes(x_range=[0,60,10],y_range=[0,1,.25],x_length=6.75,y_length=7.3,
                  axis_config={'include_tip':False,'color':MU,'stroke_width':2}).move_to([.25,.8,0])
        self.add(axes)
        for n in [0,10,20,30,40,50,60]:
            self.add(txt(str(n),22,MU).next_to(axes.c2p(n,0),DOWN,buff=.12))
        for f in [0,.25,.5,.75,1]:
            self.add(txt(f'{int(f*100)}%',22,MU).next_to(axes.c2p(0,f),LEFT,buff=.09))
        horiz=DashedLine(axes.c2p(0,.5),axes.c2p(60,.5),color=A,stroke_width=2,stroke_opacity=.67)
        self.add(horiz,txt('Personas (n)',26,MU).move_to([0,-3.67,0]))
        vals=[float(p_any(n)) for n in range(61)];nv=ValueTracker(1)
        def interp(v):
            k=min(int(v),59);return vals[k]+(v-k)*(vals[k+1]-vals[k])
        def reveal():
            v=nv.get_value();k=int(v)
            pp=[axes.c2p(i,vals[i]) for i in range(k+1)]
            if v>k:pp.append(axes.c2p(v,interp(v)))
            if len(pp)<2:pp+=[pp[0]+RIGHT*.001]
            path=VMobject(stroke_color=CY2,stroke_width=5).set_points_as_corners(pp)
            glow=Dot(pp[-1],radius=.26,color=A,fill_opacity=.17,stroke_width=0)
            mark=Dot(pp[-1],radius=.12,color=A)
            return VGroup(path,glow,mark)
        tr=always_redraw(reveal);self.add(tr)
        # numbers tied to integer n; interpolating guide only and exact display values
        read=always_redraw(lambda:lab(f'{round(nv.get_value()):02d} personas  /  {pct(p_any(round(nv.get_value())))}',-5.23,45,A))
        self.fix(read)
        self.fix(lab('Valores exactos para n entero; línea como guía',-6.34,25,MU))
        self.play(nv.animate.set_value(22),run_time=2.2,rate_func=linear)
        p22=axes.c2p(22,vals[22]);d22=Dot(p22,radius=.12,color=MU);self.add(d22)
        l22=txt('22: 47,57%',28,MU).move_to(p22+RIGHT*1.48+DOWN*.63);self.add(l22)
        self.play(nv.animate.set_value(23),run_time=.7,rate_func=linear)
        p23=axes.c2p(23,vals[23]);d23=Dot(p23,radius=.16,color=G);self.add(d23)
        l23=txt('23: 50,73%',29,G).move_to(p23+LEFT*.95+UP*.65);self.add(l23)
        self.play(Indicate(d23,color=G,scale_factor=2.4),run_time=.6)
        self.wait(.65)
        self.play(nv.animate.set_value(57),run_time=2.5,rate_func=linear)
        p57=axes.c2p(57,vals[57]);d57=Dot(p57,radius=.14,color=G);self.add(d57)
        l57=txt('57: 99,01%',29,G).move_to(p57+LEFT*.65+DOWN*1.35);self.add(l57)
        self.wait(1.0)
    def pigeon(self):
        self.cut(76,-28,1.06)
        title=lab('¿Y CUÁNDO ES SEGURO?',6.48,46,CY2);self.fix(title)
        sub=lab('Un año: 365 fechas posibles',5.58,34,WH);self.fix(sub)
        cells,pts,rings=month_cylinder();self.add(rings,cells)
        occ=ValueTracker(0)
        def fill(g):
            k=int(round(occ.get_value()))
            for i,s in enumerate(g):
                s.set_fill(CY if i<k else DIM,opacity=.9 if i<k else .13)
        cells.add_updater(fill)
        count=lab('Se ocupan las 365 fechas…',-4.85,37,CY2)
        self.fix(count)
        self.move_camera(theta=24*DEGREES,phi=83*DEGREES,zoom=1.07,added_anims=[occ.animate.set_value(365)],run_time=2.8,rate_func=linear)
        cells.clear_updaters();self.unfix(count);count=lab('365 personas, 365 fechas distintas',-4.85,35,CY2);self.fix(count)
        # incoming 366th has no unused date, visibly forces a repeat on an already occupied cell
        # choose foreground date at index ordinal 134; actual 14 May.
        target=pts[133];radial=target.copy();radial[2]=0;radial/=np.linalg.norm(radial);angle=np.arctan2(radial[1],radial[0]);n=ball(target+radial*2.0+OUT*.7,.44,A,(6,12));self.add(n)
        self.move_camera(theta=142*DEGREES,phi=68*DEGREES,zoom=1.01,
             added_anims=[n.animate.move_to(target).scale(.30),cells[133].animate.set_fill(R,opacity=1).set_stroke(R,width=3)],run_time=1.15)
        self.remove(n)
        mark=Circle(radius=.51,color=R,stroke_width=5,stroke_opacity=1).rotate(PI/2,axis=UP).rotate(angle,axis=OUT).move_to(target+radial*.12)
        answer=lab('366 PERSONAS → 100%',-5.98,49,A);self.fix(answer);answer.set_opacity(0)
        foot=lab('Principio del palomar • no depende de probabilidades',-7.02,24,MU);self.fix(foot)
        self.move_camera(theta=155*DEGREES,phi=76*DEGREES,zoom=.96,added_anims=[answer.animate.set_opacity(1),Create(mark)],run_time=.95)
        self.wait(1.4)
