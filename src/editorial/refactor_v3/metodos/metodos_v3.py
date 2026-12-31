"""Intellecta Métodos matemáticos: Manim visual-first redesign of three approved examples."""
from manim import *
import numpy as np
from fractions import Fraction
import io
from PIL import Image
import matplotlib
matplotlib.use('Agg')
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
config.background_color="#071A28";config.frame_width=8;config.frame_height=128/9
config.pixel_width=540;config.pixel_height=960;config.frame_rate=24
BG="#071A28"; CY="#35E4DE"; AM="#FFC66D"; WH="#F5FAFF"; MUT="#A8BCCB"; GRID="#365B6B"; BLUE="#83AEFF"; RED="#FB8794"
FONT='DejaVu Sans'
def T(s,n=33,c=WH,w=7.35,b=False):
    t=Text(str(s),font=FONT,font_size=n,color=c,weight=BOLD if b else NORMAL)
    if t.width>w:t.scale_to_fit_width(w)
    return t
def L(s,y,n=33,c=WH,w=7.35,b=False):return T(s,n,c,w,b).move_to([0,y,0])
def F(s,y,c=WH,h=.59,w=7.25):
    q=io.BytesIO();math_to_image('$'+s+'$',q,prop=FontProperties(size=33),dpi=170,format='png',color=c);q.seek(0)
    a=np.array(Image.open(q).convert('RGBA'));rgb=np.array(tuple(bytes.fromhex(c[1:])));j=int(np.argmin(rgb));alpha=np.clip((255-a[:,:,j].astype(float))/(255-rgb[j]),0,1);a[:,:,:3]=rgb;a[:,:,3]=(255*alpha).astype(np.uint8)
    im=ImageMobject(a).set_height(h)
    if im.width>w:im.set_width(w)
    return im.move_to([0,y,0])
def lab(ax,x,y,s,n=24,c=MUT,offset=ORIGIN):return T(s,n,c,w=1.9).move_to(ax.c2p(x,y)+offset)
def num(x):
    if abs(x-round(x))<1e-8:return str(int(round(x))).replace('-','−')
    return ('%g'%x).replace('.',',').replace('-','−')
def chart(xrange,yrange,xticks,yticks,xlab,ylab,xlen=6.35,ylen=4.70,cy=2.22):
    ax=Axes(x_range=xrange,y_range=yrange,x_length=xlen,y_length=ylen,tips=False,axis_config={'color':MUT,'stroke_width':2.4,'include_ticks':False}).move_to([.20,cy,0])
    guides=VGroup()
    for x in xticks:
        guides.add(Line(ax.c2p(x,yrange[0]),ax.c2p(x,yrange[1]),stroke_width=1,color=GRID,stroke_opacity=.6))
        guides.add(lab(ax,x,yrange[0],num(x),20,offset=DOWN*.26))
    for y in yticks:
        guides.add(Line(ax.c2p(xrange[0],y),ax.c2p(xrange[1],y),stroke_width=1,color=GRID,stroke_opacity=.6))
        guides.add(lab(ax,xrange[0],y,num(y),20,offset=LEFT*.38))
    guides.add(T(xlab,22,MUT).next_to(ax.get_bottom(),DOWN,buff=.47));guides.add(T(ylab,23,MUT).move_to(ax.c2p(xrange[0],yrange[1])+UP*.32+RIGHT*.30))
    return ax,VGroup(guides,ax)
def panel(x,y,w,h,col=GRID):
    return RoundedRectangle(width=w,height=h,corner_radius=.16,stroke_width=1.4,stroke_color=col,fill_color='#102B3D',fill_opacity=.85).move_to([x,y,0])
def caption(lines,y=-5.62,n=31,c=WH):
    return VGroup(*[T(s,n,c) for s in lines]).arrange(DOWN,buff=.20).move_to([0,y,0])
def head(a,b):return VGroup(L(a,6.08,44,WH,b=True),L(b,5.25,29,MUT))
def dot_label(ax,x,y,s,c=AM,off=UP*.5):
    d=Dot(ax.c2p(x,y),radius=.115,color=c).set_z_index(7);t=T(s,25,c).move_to(d.get_center()+off).set_z_index(8);return d,t
def lineplot(ax,xs,ys,c=CY,w=5):
    return VMobject(color=c,stroke_width=w).set_points_as_corners([ax.c2p(x,y) for x,y in zip(xs,ys)])
class Base(Scene):
    def begin(self,ep,a,b):
        self.add(T('INTELLECTA',24,CY,b=True).move_to([-2.68,6.77,0]),T(ep+'  •  MÉTODOS',21,MUT).move_to([0,6.77,0]).to_edge(RIGHT,buff=.20))
        self.h=head(a,b);self.add(self.h);self.note=None;self.form=None
    def title(self,a,b):
        new=head(a,b);self.play(FadeOut(self.h),run_time=.15);self.play(FadeIn(new),run_time=.22);self.h=new
    def say(self,*lines,y=-5.6,n=31,c=WH):
        t=caption(lines,y,n,c)
        if self.note is not None:self.play(FadeOut(self.note),run_time=.13)
        self.play(FadeIn(t),run_time=.28);self.note=t
    def eq(self,s,y=-2.0,c=CY,h=.57):
        t=F(s,y,c,h)
        if self.form is not None:self.play(FadeOut(self.form),run_time=.14)
        self.play(FadeIn(t),run_time=.28);self.form=t
    def clear_note(self):
        if self.note is not None:self.play(FadeOut(self.note),run_time=.15);self.note=None
    def clear_form(self):
        if self.form is not None:self.play(FadeOut(self.form),run_time=.15);self.form=None
class EP007(Base):
    def construct(self):
        self.begin('EP007','¿Cómo aprende un parámetro?','Descenso por gradiente · minimizar una pérdida')
        ax,g=chart([-2,6,2],[0,16,4],[-2,0,2,4,6],[0,4,8,12,16],'w','J(w)')
        curve=ax.plot(lambda w:(w-2)**2,x_range=[-2,6],color=CY,stroke_width=5)
        root=Dot(ax.c2p(2,0),color=CY,radius=.12).set_z_index(7);roottext=T('mínimo w* = 2',25,CY).move_to(ax.c2p(2,6.2));target=VGroup(roottext,DashedLine(roottext.get_bottom()+DOWN*.05,root.get_center()+UP*.15,color=CY,stroke_width=2,dash_length=.11))
        vals=[-1]
        for k in range(12):vals.append(vals[-1]-.2*2*(vals[-1]-2))
        d=Dot(ax.c2p(vals[0],9),color=AM,radius=.13).set_z_index(9)
        counter=L('w₀ = −1    |    J = 9',-2.92,38,AM,b=True)
        self.form=F(r'J(w)=(w-2)^2',-1.67,CY,.55);self.note=caption(['El objetivo: encontrar el mínimo','sin conocerlo de antemano.'],-5.50,34)
        self.add(g,curve,root,target,d,counter,self.form,self.note)
        # Continuous point follows exact parabola between discrete parameter values.
        ghost=VGroup(Dot(d.get_center(),radius=.06,color=AM))
        self.add(ghost)
        for i in range(1,5):
            w0,w1=vals[i-1],vals[i];path=curve.copy().set_points_as_corners([ax.c2p(t,(t-2)**2) for t in np.linspace(w0,w1,65)]).set_stroke(AM,width=5)
            self.play(Create(path),MoveAlongPath(d,path),run_time=.68)
            new=L(f'w{["₀","₁","₂","₃","₄"][i]} = {w1:.4f}'.replace('.',',')+f'    |    J = {(w1-2)**2:.4f}'.replace('.',','),-2.92,35,AM,b=True)
            self.play(FadeOut(counter),run_time=.10);self.play(FadeIn(new),run_time=.15);counter=new
            ghost.add(Dot(d.get_center(),radius=.063,color=AM));self.add(ghost);self.play(FadeOut(path),run_time=.15)
        self.wait(.6)
        self.title('El gradiente da la dirección','Pérdida J y pendiente J′')
        self.eq(r'\min_w J(w),\quad J\prime(w)=2(w-2)',-1.63,CY,.58)
        self.say('Moverse en sentido opuesto al gradiente.','En este ejemplo el mínimo global es J(2)=0.',n=30)
        tan=Line(ax.c2p(-1.7,13.2),ax.c2p(.4,.6),color=AM,stroke_width=4);self.play(Create(tan),run_time=.65);self.wait(.9)
        self.title('¿Cuánto avanzamos?','La tasa de aprendizaje η controla el paso')
        self.eq(r'w_{k+1}=w_k-\eta J\prime(w_k)',-1.63,CY,.59)
        self.say('w₀ = −1; η = 0,2; J′(−1) = −6.','w₁ = −1 − 0,2(−6) = 0,2.','w₂ = 0,92.',n=32)
        new=L('w₀ = −1  →  w₁ = 0,2',-3.1,36,AM,b=True);self.play(FadeOut(counter),run_time=.11);self.play(FadeIn(new),run_time=.16);counter=new
        dp=Dot(ax.c2p(-1,9),color=AM,radius=.135).set_z_index(10)
        path=lineplot(ax,np.linspace(-1,.2,60),(np.linspace(-1,.2,60)-2)**2,AM,6);self.add(dp);self.play(Create(path),MoveAlongPath(dp,path),run_time=.75)
        self.wait(1.8)
        self.title('Cada paso reduce el error','Cuando |1 − 2η| < 1')
        self.play(FadeOut(VGroup(g,curve,root,target,d,counter,ghost,tan,dp,path)),run_time=.35)
        ax,g=chart([0,12,3],[0,4,1],[0,3,6,9,12],[0,1,2,3,4],'iteración k','|error|')
        self.play(FadeIn(g),run_time=.3)
        k=np.arange(13);es=3*.6**k
        cc=lineplot(ax,k,es,CY);dots=VGroup(*[Dot(ax.c2p(a,b),radius=.055,color=CY) for a,b in zip(k,es)]);self.play(Create(cc),LaggedStart(*[FadeIn(x)for x in dots],lag_ratio=.10),run_time=2.2)
        self.eq(r'e_k=w_k-2=-3(1-2\eta)^k',-1.63,CY,.56)
        self.say('Con η=0,2, |error| se multiplica por 0,6','en cada iteración.',n=33);self.wait(1.0)
        self.title('¿Más rápido o inestable?','Tres tasas, el mismo punto inicial')
        self.play(FadeOut(VGroup(g,cc,dots)),run_time=.3)
        ax,g=chart([0,12,3],[0,28,7],[0,3,6,9,12],[0,7,14,21,28],'iteración k','|error|')
        self.play(FadeIn(g),run_time=.3)
        labels=VGroup(T('η=0,2',25,CY),T('η=0,9',25,BLUE),T('η=1,1',25,AM)).arrange(RIGHT,buff=.48).move_to([0,-1.43,0])
        self.clear_form();self.play(FadeIn(labels),run_time=.25)
        self.eq(r'e_{k+1}=(1-2\eta)e_k',-2.52,CY,.62)
        kval=ValueTracker(.001)
        curves=[];tracers=[]
        for eta,c in [(0.2,CY),(.9,BLUE),(1.1,AM)]:
            er=3*np.abs(1-2*eta)**k
            def current_path(er=er,c=c):
                j=min(12.,max(.001,kval.get_value())); xs=np.append(np.arange(int(np.floor(j))+1),j); ys=np.interp(xs,k,er);return lineplot(ax,xs,ys,c)
            curves.append(always_redraw(current_path))
            tracers.append(always_redraw(lambda er=er,c=c:Dot(ax.c2p(kval.get_value(),np.interp(kval.get_value(),k,er)),radius=.075,color=c).set_z_index(8)))
        guide=always_redraw(lambda:DashedLine(ax.c2p(kval.get_value(),0),ax.c2p(kval.get_value(),28),color=MUT,stroke_opacity=.55,dash_length=.12,stroke_width=2))
        self.add(guide,*curves,*tracers);self.play(kval.animate.set_value(12),run_time=3.3,rate_func=linear);self.remove(guide)
        self.say('η=0,9 oscila (factor −0,8), pero converge.','η=1,1 oscila y diverge (factor −1,2).',n=30)
        self.wait(1.2)
        self.title('La convergencia tiene límites','Condición de esta pérdida, no regla universal')
        self.eq(r'|1-2\eta|<1\ \Longleftrightarrow\ 0<\eta<1',-2.52,CY,.60)
        self.say('Definí J, calculá el gradiente ∇J,','actualizá parámetros y comprobá','error, magnitud del gradiente y límite de pasos.',n=30)
        self.wait(3.0)
class EP010(Base):
    def construct(self):
        self.begin('EP010','¿Una recta encuentra √2?','Newton–Raphson · raíces de una función')
        vals=[2.]
        for _ in range(4):vals.append((vals[-1]+2/vals[-1])/2)
        r=np.sqrt(2)
        ax,g=chart([1.2,2.2,.2],[-.8,3,.8],[1.2,1.4,1.6,1.8,2,2.2],[0,1,2,3],'x','f(x)')
        curve=ax.plot(lambda x:x*x-2,x_range=[1.2,2.2],color=CY,stroke_width=5)
        root=Dot(ax.c2p(r,0),radius=.085,color=CY).set_z_index(6);rl=T('√2',25,CY).next_to(root,DOWN,buff=.10).shift(LEFT*.23)
        x=vals[0];p=Dot(ax.c2p(x,x*x-2),radius=.12,color=AM).set_z_index(8)
        self.form=F(r'f(x)=x^2-2=0',-1.62,CY,.58)
        self.note=caption(['Queremos la raíz positiva.','Una tangente mejora la estimación.'],-5.5,33)
        cnt=L('x₀ = 2',-3.1,44,AM,b=True)
        self.add(g,curve,root,rl,p,self.form,self.note,cnt)
        allmarks=VGroup()
        def tangent(k,dt=.66):
            x=vals[k];n=vals[k+1];p0=ax.c2p(x,x*x-2);p1=ax.c2p(n,0)
            t=Line(p0,p1,color=AM,stroke_width=5);end=Dot(p1,color=WH,radius=.075);upper=Dot(p0,color=AM,radius=.085)
            cursor=Dot(p0,radius=.11,color=WH).set_z_index(9);self.add(cursor)
            self.play(Create(t),FadeIn(upper),cursor.animate.move_to(p1),run_time=dt,rate_func=linear)
            self.play(FadeIn(end),run_time=.18)
            allmarks.add(t,end,upper)
            if k<3:
                up=DashedLine(p1,ax.c2p(n,n*n-2),color=MUT,dash_length=.07,stroke_width=2.8)
                self.play(Create(up),cursor.animate.move_to(ax.c2p(n,n*n-2)),run_time=.40);allmarks.add(up)
            self.remove(cursor)
            return end
        tangent(0)
        new=L('x₁ = 1,5',-3.1,44,AM,b=True);self.play(FadeOut(cnt),FadeIn(new),run_time=.27);cnt=new;self.wait(.9)
        self.title('La regla de Newton','La nueva estimación corta el eje x')
        self.eq(r'x_{n+1}=x_n-\frac{f(x_n)}{f\prime(x_n)}',-1.62,CY,.83)
        self.say('f′(x)=2x. Para x₀=2: f(2)=2, f′(2)=4.','x₁ = 2 − 2/4 = 1,5.',n=31)
        self.wait(1.7)
        self.title('Repetir cambia la raíz estimada','La tangente siempre se recalcula')
        tangent(1,dt=.7)
        self.eq(r'x_2=\frac{3}{2}-\frac{(3/2)^2-2}{3}=\frac{17}{12}',-1.62,CY,.78)
        new=L('x₂ ≈ 1,416667',-3.1,40,AM,b=True);self.play(FadeOut(cnt),FadeIn(new),run_time=.25);cnt=new
        self.say('La pendiente de la tangente depende de xₙ.','Reemplazamos la estimación y repetimos.',n=31)
        self.wait(.9)
        # Small zoom in chart near root, preserve true function and geometry.
        self.title('Enfoque cerca de √2','La escala cambia; la matemática no')
        self.play(FadeOut(VGroup(g,curve,root,rl,p,allmarks)),run_time=.4)
        ax,g=chart([1.4135,1.4175,.001],[-.002,.012,.004],[1.414,1.416,1.417],[0,.004,.008,.012],'x','f(x)')
        curve=ax.plot(lambda x:x*x-2,x_range=[1.4135,1.4175],color=CY,stroke_width=5)
        root=Dot(ax.c2p(r,0),radius=.07,color=CY);rl=T('√2',25,CY).next_to(root,DOWN,buff=.10).shift(LEFT*.16)
        allmarks=VGroup()
        self.play(FadeIn(VGroup(g,curve,root,rl)),run_time=.45)
        for k in (2,3):
            tangent(k,.82)
            new=L(f'x{["₀","₁","₂","₃","₄"][k+1]} ≈ {vals[k+1]:.9f}'.replace('.',','),-3.1,39,AM,b=True)
            self.play(FadeOut(cnt),FadeIn(new),run_time=.25);cnt=new
        self.eq(r'1.5\to1.416667\to1.414216\to1.414214',-1.60,CY,.50)
        self.wait(1.4)
        self.title('El error cae muy rápido','Convergencia cuadrática local')
        self.play(FadeOut(VGroup(g,curve,root,rl,allmarks,cnt)),run_time=.3)
        ax,g=chart([0,4,1],[-12,0,3],[0,1,2,3,4],[-12,-9,-6,-3,0],'iteración n','log₁₀ |error|')
        self.play(FadeIn(g),run_time=.3);y=np.log10(np.abs(np.array(vals)-r));cl=lineplot(ax,np.arange(5),y,AM,5)
        ds=VGroup(*[Dot(ax.c2p(i,e),color=AM,radius=.088) for i,e in enumerate(y)])
        self.play(Create(cl),LaggedStart(*[FadeIn(d)for d in ds],lag_ratio=.2),run_time=1.7)
        self.eq(r'|e_{n+1}|=O(|e_n|^2)',-1.62,CY,.58)
        self.say('Raíz simple, f suficientemente suave','y un punto inicial suficientemente cercano.','|x₄−√2| < 2×10⁻¹²',n=32)
        self.wait(1.9)
        self.title('¿Cuándo detenerse?','Residuo pequeño no garantiza convergencia')
        self.eq(r'|f(x_n)|\leq\varepsilon,\quad f\prime(x_n)\ne0',-1.62,CY,.66)
        self.say('Verificá f′≠0 antes de actualizar.','Controlá residuo, tamaño de paso y límite.','Estas comprobaciones no garantizan convergencia.',n=30)
        self.wait(3)
class EP011(Base):
    def construct(self):
        self.begin('EP011','¿Por qué tarda en cargar?','Transformada de Laplace · circuito RC')
        ax,g=chart([0,.5,.1],[0,1,.2],[0,.1,.2,.3,.4,.5],[0,.2,.4,.6,.8,1],'t (s)','vC (V)')
        tr=ax.plot(lambda t:1-np.exp(-10*t),x_range=[0,.5],color=CY,stroke_width=5);fin=DashedLine(ax.c2p(0,1),ax.c2p(.5,1),color=MUT,dash_length=.1)
        tau=.1;a=ax.c2p(tau,1-np.exp(-1));p=Dot(ax.c2p(0,0),radius=.11,color=AM).set_z_index(8)
        self.form=F(r'v_C(t)=1-e^{-10t}',-1.63,CY,.60);self.note=caption(['El capacitor no alcanza 1 V de inmediato.','Podemos predecir la curva con Laplace.'],-5.5,31)
        faint=tr.copy().set_stroke(CY,width=3,opacity=.46);self.add(g,fin,faint,self.form,self.note,p)
        self.play(Create(tr),MoveAlongPath(p,tr.copy()),run_time=2.0,rate_func=linear);self.remove(faint)
        marker=VGroup(DashedLine(ax.c2p(.1,0),a,color=AM,dash_length=.08),DashedLine(ax.c2p(0,1-np.exp(-1)),a,color=AM,dash_length=.08),Dot(a,radius=.09,color=AM),T('63,2 %',25,AM).next_to(a,UR,buff=.10))
        self.play(Create(marker),run_time=.7);self.wait(.9)
        self.title('Del tiempo al dominio s','Laplace transforma derivadas en álgebra')
        self.eq(r'F(s)=\int_0^\infty f(t)e^{-st}\,dt',-1.63,CY,.83)
        self.say('Transformada unilateral, donde converge.','Planteamos la EDO, resolvemos en s','y aplicamos la transformada inversa.',n=30)
        self.wait(1.4)
        self.title('El modelo físico','Circuito serie RC · salida en el capacitor')
        self.play(FadeOut(VGroup(g,tr,fin,p,marker)),run_time=.35)
        # Actual closed circuit; voltage source positive at upper terminal, capacitor plates.
        o=np.array([-2.55,.05,0]);top=o+UP*3.65;right=top+RIGHT*5.15
        r1=top+RIGHT*.85;r2=top+RIGHT*3.60
        s0=o+UP*1.825;cap0=right+DOWN*1.825
        wires=VGroup(Line(o,s0+DOWN*.58,color=MUT,stroke_width=4),Line(s0+UP*.58,top,color=MUT,stroke_width=4),
                     Line(top,r1,color=MUT,stroke_width=4),Line(r2,right,color=MUT,stroke_width=4),
                     Line(right,cap0+UP*.20,color=MUT,stroke_width=4),Line(cap0+DOWN*.20,right+DOWN*3.65,color=MUT,stroke_width=4),
                     Line(right+DOWN*3.65,o,color=MUT,stroke_width=4))
        zpts=[r1]+[r1+(r2-r1)*i/10+UP*(.20 if i%2 else -.20)for i in range(1,10)]+[r2]
        zig=VMobject(color=CY,stroke_width=5).set_points_as_corners(zpts)
        caps=VGroup(Line(cap0+UP*.20+LEFT*.54,cap0+UP*.20+RIGHT*.54,color=AM,stroke_width=6),Line(cap0+DOWN*.20+LEFT*.54,cap0+DOWN*.20+RIGHT*.54,color=AM,stroke_width=6))
        source=Circle(radius=.58,color=CY,stroke_width=4).move_to(s0)
        labels=VGroup(T('+',27).move_to(s0+UP*.26),T('−',27).move_to(s0+DOWN*.26),T('R = 1 kΩ',30,CY).next_to(zig,UP,buff=.24),T('C = 100 μF',29,AM).next_to(caps,LEFT,buff=.18),T('vᵢ = 1 V',28,CY).move_to([-1.12,1.28,0]),T('vC',27,AM).next_to(caps,RIGHT,buff=.14),T('+',23,AM).move_to(cap0+UP*.57+RIGHT*.70),T('−',23,AM).move_to(cap0+DOWN*.57+RIGHT*.70))
        circ=VGroup(wires,zig,caps,source,labels)
        self.play(Create(wires),Create(source),Create(zig),Create(caps),FadeIn(labels),run_time=1.05)
        # Current indicator follows conducting upper branch only, not through capacitor dielectric.
        for _ in range(3):
            path=VMobject().set_points_as_corners([s0+UP*.58,top,*zpts,right,cap0+UP*.20])
            pulse=Dot(s0+UP*.58,color=AM,radius=.08).set_z_index(8);self.add(pulse);self.play(MoveAlongPath(pulse,path),run_time=.85,rate_func=linear);self.remove(pulse)
        self.eq(r'RC\,\frac{dv_C}{dt}+v_C=v_i',-1.63,CY,.83)
        self.say('Por Kirchhoff: vR + vC = vᵢ.','τ=RC=0,1 s; escalón de 1 V.','Capacitor inicialmente descargado.',n=31)
        self.wait(1.1)
        self.title('Transformar la derivada','Separá la condición inicial')
        self.eq(r'\mathcal{L}\{v_C\prime\}=sV_C(s)-v_C(0^-)',-1.63,CY,.64)
        self.say('vC(0⁻)=0; L{1}=1/s.','Multiplicá por RC y sumá V_C(s).',n=31)
        extra=F(r'(0.1s+1)V_C(s)=\frac{1}{s}',-3.24,AM,.67);self.play(FadeIn(extra),run_time=.38);self.wait(1.6)
        self.title('La función de transferencia','Relación salida / entrada con CI nulas')
        self.play(FadeOut(circ),FadeOut(extra),run_time=.35)
        # Domain algebra, progressive steps with block diagram.
        blocks=VGroup(panel(-2.55,2.50,2.12,1.12),panel(0,2.50,2.24,1.12,CY),panel(2.55,2.50,2.12,1.12))
        texts=VGroup(T('Entrada',28,MUT).move_to([-2.55,2.67,0]),T('H(s)',31,CY,b=True).move_to([0,2.50,0]),T('Salida',28,MUT).move_to([2.55,2.67,0]))
        fb=F(r'V_i(s)',2.24,WH,.34,w=1.35).shift(LEFT*2.55);fo=F(r'V_C(s)',2.24,WH,.34,w=1.35).shift(RIGHT*2.55)
        arrows=VGroup(Arrow([-1.45,2.5,0],[-1.15,2.5,0],buff=0,color=CY,stroke_width=4),Arrow([1.15,2.5,0],[1.45,2.5,0],buff=0,color=CY,stroke_width=4))
        self.play(FadeIn(blocks),FadeIn(texts),FadeIn(fb),FadeIn(fo),GrowArrow(arrows[0]),GrowArrow(arrows[1]),run_time=.7)
        sf=F(r'V_i(s)=1/s',1.05,WH,.53);out=F(r'V_C(s)=H(s)V_i(s)',-.02,AM,.57)
        self.play(FadeIn(sf),run_time=.4);self.eq(r'H(s)=\frac{V_C(s)}{V_i(s)}=\frac{1}{1+0.1s}',-1.63,CY,.78);self.play(FadeIn(out),run_time=.38)
        self.say('Multiplicar H(s) por Vᵢ(s) da la salida.','Nos queda una expresión racional en s.',n=31)
        self.wait(1.6)
        self.title('Dos fracciones, una curva','La inversa revela la respuesta temporal')
        self.play(FadeOut(Group(blocks,texts,fb,fo,arrows,sf,out)),run_time=.3)
        frac=F(r'V_C(s)=\frac{1}{s(1+0.1s)}',3.40,WH,.76);split=F(r'V_C(s)=\frac{1}{s}-\frac{1}{s+10}',2.03,AM,.75)
        self.play(FadeIn(frac),run_time=.45)
        down=Arrow([0,2.94,0],[0,2.65,0],buff=0,color=CY,stroke_width=5);self.play(GrowArrow(down),FadeIn(split),run_time=.6)
        self.eq(r'v_C(t)=1-e^{-10t},\quad t\geq0',-1.63,CY,.64)
        self.say('Aplicando la inversa de cada término.','La constante de tiempo es τ=RC=0,1 s.',n=31)
        self.wait(1.6)
        self.title('Comprobación en el tiempo','A τ se alcanza 63,2 % del valor final')
        self.play(FadeOut(Group(frac,split,down)),run_time=.35)
        self.play(FadeIn(g),FadeIn(fin),run_time=.35);self.play(Create(tr),run_time=1.6)
        self.play(Create(marker),run_time=.60)
        self.eq(r'v_C(t)=1-e^{-t/\tau},\qquad\tau=RC',-1.63,CY,.60)
        self.say('vC(0)=0 V; vC(0,1 s)≈0,632 V.','vC(∞)=1 V. Modelo RC ideal.',n=33)
        self.wait(3.0)
