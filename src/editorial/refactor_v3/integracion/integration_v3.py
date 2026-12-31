from manim import *
import numpy as np
import json
from pathlib import Path
from fractions import Fraction
config.background_color="#071A28"; config.frame_width=9;config.frame_height=16
BG="#071A28";C="#35E4DE";A="#FFC66D";W="#F5F8FA";M="#9EB2C4";D="#294455";E="#FF7D89"
def txt(s,size=38,col=W,maxw=8.1,font="DejaVu Sans"):
    t=Text(s,font=font,font_size=size,color=col)
    if t.width>maxw:t.scale_to_fit_width(maxw)
    return t
def L(s,x,y,size=38,col=W,maxw=8.1,font="DejaVu Sans"):
    return txt(s,size,col,maxw,font).move_to([x,y,0])
def line(s,y,size=38,col=W,maxw=8.1):return L(s,0,y,size,col,maxw)
def title(s,ss):return VGroup(line(s,5.91,49),line(ss,5.03,33,M))
def box(s,t,x,y,w=7.65,h=1.30,col=C):
    r=RoundedRectangle(width=w,height=h,corner_radius=.15,stroke_width=2,stroke_color=col,fill_color=D,fill_opacity=.35).move_to([x,y,0])
    return VGroup(r,L(s,x,y+.25,30,col,w-.3),L(t,x,y-.25,31,W,w-.3))
def graph(f,b=2,ymax=4.5,cx=0,cy=.9,w=6.25,h=4.7,n=4,axis='x',ylab='f(x)',small=False):
    # Position maps data directly; each sampled coordinate computed from f.
    x0=cx-w/2; y0=cy-h/2
    p=lambda x,y: np.array([x0+w*x/b,y0+h*y/ymax,0])
    g=VGroup(Line(p(0,0),p(b,0),color=M,stroke_width=2),Line(p(0,0),p(0,ymax),color=M,stroke_width=2))
    for i,x in enumerate(np.linspace(0,b,n+1)):
        g.add(DashedLine(p(x,0),p(x,ymax),color=D,stroke_width=1.2))
        if not small or i in (0,n):g.add(L(str(round(float(x),3)).rstrip("0").rstrip(".") if x!=0 else "0",p(x,0)[0],p(x,0)[1]-.23,24 if not small else 20,M))
    if not small:
        for y in np.linspace(0,ymax if ymax%1==0 else int(ymax),5):
            if y==0:continue
            g.add(Line(p(0,y),p(b,y),color=D,stroke_width=1),L(f'{y:g}',p(0,y)[0]-.27,p(0,y)[1],24,M))
        g.add(L(ylab,p(0,ymax)[0]+.30,p(0,ymax)[1]+.34,26,M),L(axis,p(b,0)[0]+.17,p(b,0)[1]-.62,26,M))
    xx=np.linspace(0,b,180);curve=VMobject(color=A,stroke_width=5 if not small else 3).set_points_as_corners([p(x,f(x)) for x in xx])
    nodes=VGroup(*[Dot(p(x,f(x)),radius=.075 if not small else .045,color=W) for x in np.linspace(0,b,n+1)])
    return g,p,curve,nodes
def polygons(f,b,n,p,mode,color=C):
    xx=np.linspace(0,b,n+1);out=VGroup()
    for a,z in zip(xx[:-1],xx[1:]):
        l=f(a);r=f(z)
        if mode=='left':r=l
        elif mode=='right':l=r
        if max(l,r)==0:continue
        out.add(Polygon(p(a,0),p(a,l),p(z,r),p(z,0),color=color,stroke_width=2.4,fill_color=color,fill_opacity=.28))
    return out
def area(f,a,b,p,col=C,op=.25):
    xx=np.linspace(a,b,90)
    return Polygon(p(a,0),*[p(x,f(x)) for x in xx],p(b,0),color=col,stroke_width=1.5,fill_color=col,fill_opacity=op)
def parabola(f,b,n,p,col=C):
    out=VGroup(); fills=VGroup()
    xs=np.linspace(0,b,n+1)
    for i in range(0,n,2):
        a,z=xs[i],xs[i+2]
        q=np.poly1d(np.polyfit(xs[i:i+3],[f(x) for x in xs[i:i+3]],2))
        xx=np.linspace(a,z,90)
        out.add(VMobject(color=col,stroke_width=4).set_points_as_corners([p(x,q(x)) for x in xx]))
        fills.add(area(q,a,z,p,col,.22))
    return out,fills
def bars(values,labels,colors,ys,maxval=None,fmt=None):
    if maxval is None:maxval=max(values)
    ret=VGroup()
    for val,lab,col,y in zip(values,labels,colors,ys):
        width=max(.035,6.6*val/maxval);r=Rectangle(width=width,height=.50,fill_color=col,fill_opacity=.90,stroke_width=0).move_to([-3.54,y,0],aligned_edge=LEFT)
        ret.add(VGroup(L(lab,-3.54,y+.52,30,M,5.18).align_to([-3.54,0,0],LEFT),r,L(fmt(val) if fmt else f'{val:g}',3.55,y+.52,31,col,1.55).align_to([3.55,0,0],RIGHT)))
    return ret
class Base(Scene):
    ep="";subtitle="";section="CÁLCULO NUMÉRICO"
    def start(self):
        self.h=VGroup(line("INTELLECTA / "+self.section,7.45,26,C),line(self.ep+" · "+self.subtitle,7,30,M),Line([-4.05,6.65,0],[4.05,6.65,0],color=D,stroke_width=2))
        self.f=line("CONOCIMIENTO EN MOVIMIENTO",-7.43,22,M);self.add(self.h,self.f);self.boundaries=[]
    def cut(self,*m):
        self.boundaries.append(round(self.time,4))
        self.remove(*[a for a in list(self.mobjects) if a is not self.h and a is not self.f])
        if len(self.boundaries)==1:self.add(*m)
        else:self.play(FadeIn(VGroup(*m),shift=UP*.10),run_time=.35)
    def close(self):
        self.boundaries.append(round(self.time,4));Path(f'{self.ep}_boundaries.json').write_text(json.dumps(self.boundaries))
    def graph_anim(self,f,b,ymax,n,mode,fig_title,subtitle,formula,foot,axis='x',ylab='f(x)'):
        g,p,c,ds=graph(f,b,ymax,n=n,axis=axis,ylab=ylab)
        self.cut(title(fig_title,subtitle),g,c,ds)
        if mode=='exact':
            ar=area(f,0,b,p);self.play(FadeIn(ar),run_time=.7);self.remove(c,ds);self.add(c,ds)
        elif mode=='simpson':
            q,fills=parabola(f,b,n,p);self.play(LaggedStart(*[FadeIn(m) for m in fills],lag_ratio=.4),run_time=.8);self.play(*[Create(m) for m in q],run_time=1.5);self.remove(c,ds);self.add(c,ds)
        else:
            pp=polygons(f,b,n,p,mode);self.play(LaggedStart(*[FadeIn(z) for z in pp],lag_ratio=.4),run_time=2.2);self.remove(c,ds);self.add(c,ds)
        self.play(FadeIn(line(formula,-3.64,42,C)),FadeIn(line(foot,-4.67,34,W)),run_time=.65)
        return g,p,c,ds
class EP048(Base):
    ep="EP048";subtitle="RECTÁNGULOS Y TRAPECIOS"
    def construct(self):
        self.start();f=lambda x:x*x
        g1,p1,c1,ds1=graph(f,cx=-2.07,cy=.9,w=3.18,h=3.7,small=True)
        g2,p2,c2,ds2=graph(f,cx=2.07,cy=.9,w=3.18,h=3.7,small=True)
        self.cut(title("¿La misma malla, menos error?","f(x) = x² · [0,2] · n = 4 · h = 0,5"),g1,polygons(f,2,4,p1,'left'),c1,ds1,g2,polygons(f,2,4,p2,'trap'),c2,ds2,
                 L("Rect. izquierdos",-2.07,3.42,31,C,3.8),L("Trapecios",2.07,3.42,33,C),
                 L("1,750",-2.07,-2.12,49,W),L("2,750",2.07,-2.12,49,W),line("Integral exacta = 8/3 ≈ 2,667",-3.49,40,A),line("Error 0,917 frente a 0,0833",-4.60,43,C),line("Sin tomar muestras adicionales.",-6.05,34,M))
        scan=Line(p1(0,0),p1(0,4.5),color=W,stroke_width=3);scan2=Line(p2(0,0),p2(0,4.5),color=W,stroke_width=3)
        self.add(scan,scan2);self.play(scan.animate.shift(RIGHT*3.18),scan2.animate.shift(RIGHT*3.18),run_time=2.7,rate_func=linear);self.remove(scan,scan2);self.wait(3)
        self.graph_anim(f,2,4.5,4,'exact',"¿Qué aproximamos?","Área con signo a partir de muestras","∫₀² x² dx = 8/3 ≈ 2,667","n = 4 · h = (2 − 0)/4 = 0,5")
        self.wait(3.2)
        g,p,c,ds=self.graph_anim(f,2,4.5,4,'left',"Rectángulos izquierdos","Cada intervalo toma la altura inicial","R = h ∑ f(x_i)   (i = 0…n−1)","0,5(0 + 0,25 + 1 + 2,25) = 1,75")
        rr=polygons(f,2,4,p,'right',A)
        self.play(FadeIn(line("Derechos: usar la muestra final → 3,75",-5.80,35,A)),run_time=.6);self.wait(2.5)
        self.graph_anim(f,2,4.5,4,'trap',"Trapecios: uní los extremos","Dos muestras consecutivas, una recta","T = (h/2)[f₀ + 2∑ f_i + fₙ]","0,25[0 + 2(3,5) + 4] = 2,75")
        self.play(FadeIn(line("Suma interior: i = 1…n−1",-5.82,33,M)),run_time=.45);self.wait(2.6)
        self.cut(title("Comparación de errores absolutos","La misma malla; el valor exacto es 8/3"),line("E = |I_exacta − I_aproximada|",3.87,40,W))
        bb=bars([11/12,13/12,1/12],["Rectángulo izquierdo · 1,750","Rectángulo derecho · 3,750","Trapecio · 2,750"],[M,A,C],[2.35,.35,-1.65],fmt=lambda x:f'{x:.4f}'.replace('.',','))
        self.play(LaggedStart(*[FadeIn(b) for b in bb],lag_ratio=.5),run_time=1.8)
        self.play(FadeIn(line("Errores: 0,917 · 1,083 · 0,0833",-3.05,36,C)),FadeIn(line("El trapecio aprovecha ambas alturas.",-4.24,34,W)),run_time=.7);self.wait(3.3)
        # mesh refinement exact
        g,p,c,ds=graph(f,n=4);p4=polygons(f,2,4,p,'trap')
        self.cut(title("¿Qué pasa si reducís h a la mitad?","Para f(x)=x²: mismo intervalo"),g,p4,c,ds,line("h = 0,5 · error = 0,0833",-3.60,41,A))
        p8=polygons(f,2,8,p,'trap');ds8=VGroup(*[Dot(p(x,f(x)),radius=.06,color=W) for x in np.linspace(0,2,9)])
        self.play(FadeOut(p4),FadeIn(p8),FadeIn(ds8),run_time=1.7)
        self.play(FadeIn(line("h = 0,25 · error = 0,0208",-4.60,41,C)),FadeIn(line("4 veces menor aquí · O(h²) si f ∈ C².",-5.38,33,W)),run_time=.55)
        self.play(FadeIn(line("|E_T| ≤ (b−a)h² M₂/12;  M₂ = max |f″|",-6.27,33,M)),run_time=.60);self.wait(2.65)
        self.cut(title("¿Y en un microcontrolador?","El sensor entrega muestras consecutivas"))
        b1=box("Sensor","e[k−1] → e[k]",0,3.05);b2=box("Alternativa A: rectángulo","ΔI = h · e[k−1]",0,.95,7.65,1.3,A);b3=box("Alternativa B: trapecio","ΔI = (h/2)(e[k]+e[k−1])",0,-1.1,7.65,1.3,C)
        self.play(FadeIn(b1),run_time=.5);self.play(FadeIn(b2),run_time=.6);self.play(FadeIn(b3),run_time=.6)
        self.play(FadeIn(line("I[k] = I[k−1] + ΔI",-3.08,45,W)),FadeIn(line("Guardá e[k]; precalculá h/2.",-4.25,36,C)),run_time=.7)
        self.play(FadeIn(line("Una suma adicional, sin otro muestreo.",-5.50,36,A)),FadeIn(line("Segundo orden si f ∈ C².",-6.25,30,M)),run_time=.5);self.wait(3);self.close()
class EP049(Base):
    ep="EP049";subtitle="SIMPSON 1/3"
    def construct(self):
        self.start();f=lambda x:x**4
        g,p,c,ds=graph(f,ymax=18);q,fill=parabola(f,2,4,p)
        self.cut(title("¿Una parábola mejora el área?","f(x)=x⁴ · [0,2] · n=4 · h=0,5"),g,fill,c,q,ds,line("Trapecios 7,0625",-3.75,41,A),line("Simpson 6,4167",-4.65,45,C),line("Exacta 6,4000",-5.54,40,W),line("Mismos cinco nodos.",-6.25,32,M))
        scan=Line(p(0,0),p(0,18),color=W,stroke_width=2);self.add(scan);self.play(scan.animate.shift(RIGHT*6.25),run_time=2.6,rate_func=linear);self.remove(scan);self.wait(3)
        self.graph_anim(f,2,18,4,'exact',"¿Qué queremos integrar?","La integral exacta de este ejemplo es conocida","∫₀² x⁴ dx = 32/5 = 6,4","n = 4 · h = 0,5")
        self.wait(3)
        g,p,c,ds=self.graph_anim(f,2,18,4,'simpson',"Interpolá por grupos de tres","Dos intervalos de igual tamaño por parábola","p₂(x_i) = f_i    ·    i = 0,1,2","Ámbar: función; cian: interpolante")
        self.play(FadeIn(line("Primer par: f₀=0; f₁=0,0625; f₂=1",-5.79,37,A)),run_time=.6);self.wait(2.3)
        # zoom mathematically to first pair
        g,p,c,ds=graph(f,b=1,ymax=1.2,n=2)
        q,fill=parabola(f,1,2,p)
        self.cut(title("Simpson simple: pesos 1, 4, 1","Primer par de intervalos [0,1]"),g,fill,c,q,ds)
        for x,z in zip([0,.5,1],[1,4,1]):
            circ=Circle(radius=.22,color=W).move_to(p(x,f(x)));self.play(Create(circ),FadeIn(L(str(z),p(x,f(x))[0],p(x,f(x))[1]+.43,30,C)),run_time=.45)
        self.play(FadeIn(line("S = (h/3)(f₀ + 4f₁ + f₂)",-3.60,43,W)),FadeIn(line("(0,5/3)(0 + 4×0,0625 + 1)",-4.60,38,M)),run_time=.7)
        self.play(FadeIn(line("S = 5/24 ≈ 0,2083",-5.70,46,C)),FadeIn(line("La parábola puede pasar bajo cero: área con signo.",-6.48,28,M)),run_time=.5);self.wait(2.7)
        self.cut(title("Simpson compuesto","n par y paso uniforme h = (b−a)/n"))
        g,p,c,ds=graph(f,ymax=18,cy=1.1,h=4.2,axis=' ');q,fill=parabola(f,2,4,p)
        self.play(FadeIn(g),FadeIn(fill),FadeIn(c),FadeIn(q),FadeIn(ds),run_time=.7)
        for x,w in zip(np.linspace(0,2,5),[1,4,2,4,1]):
            self.play(FadeIn(L(str(w),p(x,0)[0],p(x,0)[1]-.70,34,A)),run_time=.20)
        self.play(FadeIn(line("S = (h/3)(f₀+4f₁+2f₂+4f₃+f₄)",-3.64,39,W)),FadeIn(line("S = 6,4167  ·  T = 7,0625",-4.63,42,C)),run_time=.65);self.wait(3)
        self.cut(title("¿Cuánto mejora el error?","Exacta = 6,4 · misma malla"),line("E = |I_exacta − I_aprox|",3.75,40,W))
        bb=bars([.6625,1/60],["Trapecios · 7,0625","Simpson · 6,4167"],[A,C],[1.95,-.3],fmt=lambda z:f'{z:.4f}'.replace('.',','))
        self.play(LaggedStart(*[FadeIn(x) for x in bb],lag_ratio=.5),run_time=1.45)
        self.play(FadeIn(line("0,6625 frente a 0,0167",-2.22,45,C)),FadeIn(line("Exacto para polinomios hasta grado 3.",-3.40,35,W)),run_time=.65)
        self.play(FadeIn(line("|E_S| ≤ (b−a)h⁴ M₄/180",-4.62,44,W)),FadeIn(line("M₄ = max |f⁽⁴⁾| · f ∈ C⁴",-5.68,35,M)),run_time=.65);self.wait(3)
        self.cut(title("¿Cuándo conviene usarlo?","Convergencia y costo por intervalo"))
        a=box("Trapecios · O(h²)","Procesa cada intervalo",0,3.1,7.65,1.35,A)
        b=box("Simpson · O(h⁴)","Necesita pares de intervalos",0,.95,7.65,1.35,C)
        self.play(FadeIn(a),FadeIn(b),run_time=.8)
        g=VGroup(*[Rectangle(width=.75,height=.45,stroke_color=C if (i//2)%2==0 else A,fill_color=C if (i//2)%2==0 else A,fill_opacity=.20).move_to([-2.625+.75*i,-.65,0]) for i in range(8)])
        self.play(LaggedStart(*[Create(x) for x in g],lag_ratio=.13),run_time=1.3)
        self.play(FadeIn(line("x⁴: h=0,5 → 0,25; error 16 veces menor",-2.35,40,C)),FadeIn(line("Ambos reutilizan las muestras.",-3.66,36,W)),run_time=.65)
        self.play(FadeIn(line("Ruido o discontinuidades pueden degradar",-5.04,33,A)),FadeIn(line("la aproximación.",-5.8,33,W)),run_time=.55);self.wait(2.7);self.close()
class EP050(Base):
    ep="EP050";subtitle="INTEGRACIÓN DIGITAL DEL PID";section="CONTROL"
    def code_scene(self,head,sub,rows,part,formula,foot):
        self.cut(title(head,sub))
        r=VGroup()
        for i,x in enumerate(rows):
            ind=len(x)-len(x.lstrip());m=txt(x.lstrip(),30,C if i in [0,len(rows)-1] else W,7.7-ind*.095,"DejaVu Sans Mono");m.move_to([-3.88+ind*.095+m.width/2,3.48-i*.51,0]);r.add(m)
        b=RoundedRectangle(width=8.13,height=r.height+.4,corner_radius=.14,stroke_color=D).move_to([0,r.get_center()[1],0]);self.add(b)
        self.play(LaggedStart(*[FadeIn(x,shift=RIGHT*.10) for x in r],lag_ratio=.08),run_time=2.6)
        self.play(FadeIn(line(part,-3.56,32,M)),FadeIn(line(formula,-4.57,39,C)),FadeIn(line(foot,-5.76,31,A)),run_time=.65);self.wait(3.35)
    def construct(self):
        self.start();f=lambda t:1+t
        g1,p1,c1,ds1=graph(f,b=1,ymax=2.2,cx=-2.07,cy=.9,w=3.18,h=3.7,small=True)
        g2,p2,c2,ds2=graph(f,b=1,ymax=2.2,cx=2.07,cy=.9,w=3.18,h=3.7,small=True)
        self.cut(title("¿Podés integrar mejor en Arduino?","e(t)=1+t rad · Tₛ=0,25 s · ejemplo ideal"),g1,polygons(f,1,4,p1,'left'),c1,ds1,g2,polygons(f,1,4,p2,'trap'),c2,ds2,
                 L("Rect. izquierdos",-2.07,3.42,31,C,3.8),L("Trapecios",2.07,3.42,33,C),L("1,375",-2.07,-2.05,49,W),L("1,500",2.07,-2.05,49,W),line("Integral exacta = 1,500 rad·s",-3.45,42,A),line("Mismas muestras. Sin medir el centro.",-4.56,35,C),line("Ejemplo sintético; sin actuadores.",-6.04,33,M))
        sc1=Line(p1(0,0),p1(0,2.2),color=W,stroke_width=3);sc2=Line(p2(0,0),p2(0,2.2),color=W,stroke_width=3)
        self.add(sc1,sc2);self.play(sc1.animate.shift(RIGHT*3.18),sc2.animate.shift(RIGHT*3.18),run_time=2.7,rate_func=linear);self.remove(sc1,sc2);self.wait(2.65)
        self.graph_anim(f,1,2.2,4,'exact',"¿Qué integra un PID?","El MCU recibe muestras, no una función.","e[k] = r[k] − y[k]","Tₛ = 0,25 s · cuatro intervalos en 1 s",axis='t (s)',ylab='e (rad)')
        self.wait(2.9)
        self.cut(title("El término integral del PID","Acumular área con signo y aplicar la ganancia"))
        b1=box("Error e[k]","rad · muestra actual",0,3.35)
        b2=box("I[k] = I[k−1] + ΔI","rad·s · estado acumulado",0,1.25)
        b3=box("u_I[k] = K_i · I[k]","V si K_i en V/(rad·s)",0,-.85)
        self.play(FadeIn(b1),run_time=.55)
        for l,r in [(b1,b2),(b2,b3)]:self.play(GrowArrow(Arrow(l[0].get_bottom(),r[0].get_top(),buff=.1,color=C)),FadeIn(r),run_time=.7)
        self.play(FadeIn(line("I(t) = ∫₀ᵗ e(τ)dτ",-3.05,43,W)),FadeIn(line("K_i = 2 V/(rad·s) en este ejemplo",-4.3,34,C)),run_time=.65);self.wait(3.3)
        self.graph_anim(f,1,2.2,4,'left',"Rectángulo izquierdo","Usá la muestra de inicio de cada intervalo","I[k] = I[k−1] + Tₛ e[k−1]","I[1] = 0,25×1 = 0,25 rad·s",axis='t (s)',ylab='e (rad)')
        self.play(FadeIn(line("I[4] = 1,375 rad·s",-5.73,44,A)),run_time=.5);self.wait(2.5)
        self.graph_anim(f,1,2.2,4,'trap',"Trapecio discreto","Promedio de extremos, sin muestra intermedia","I[k] = I[k−1]+(Tₛ/2)(e[k−1]+e[k])","I[1]=0,125(1+1,25)=0,28125",axis='t (s)',ylab='e (rad)')
        self.play(FadeIn(line("I[4] = 1,500 rad·s",-5.73,44,C)),run_time=.5);self.wait(2.5)
        self.code_scene("Arduino: inicialización","Código original · señal sintética sin actuadores",
            ["// Señal de prueba, sin actuadores.","const float Ki = 2.0f;","const unsigned long Ts_us = 250000UL;","float integral = 0.0f;","float ePrev = 1.0f, t = 0.0f;","unsigned long tPrev;","void setup() {","    Serial.begin(115200);","    tPrev = micros();","}"],
            "Parte 1/2 · inicialización","Tₛ = 250.000 µs = 0,25 s","ePrev=1 rad · Ki=2 V/(rad·s)")
        self.code_scene("Arduino: integra cada paso","Código original · microsegundos a segundos",
            ["void loop() {","    unsigned long now = micros();","    unsigned long du = now - tPrev;","    if (du < Ts_us || t >= 1) return;","    float dt = du * 1e-6f;","    tPrev = now; t += dt;","    float e = 1.0f + t;","    integral += 0.5f*dt*(e+ePrev);","    ePrev = e;","    Serial.println(Ki*integral, 4);","}"],
            "Parte 2/2 · usa dt medido","ΔI = (Δt/2)(e[k] + e[k−1])","Serial imprime Ki·integral · sin planta")
        self.cut(title("¿Cuánto vale el término integral?","En t=1 s ideal: I_exacta = ∫₀¹ (1+t)dt"))
        self.play(FadeIn(box("Integral exacta","1,500 rad·s",0,3.35,7.65,1.25,W)),FadeIn(box("Rectángulo","1,375 rad·s · error 0,125",0,1.25,7.65,1.25,A)),FadeIn(box("Trapecio","1,500 rad·s · error 0",0,-.85,7.65,1.25,C)),run_time=1.1)
        self.play(FadeIn(line("u_I = 2 · 1,5 = 3 V (t=1 s)",-2.75,43,C)),FadeIn(line("Exacto aquí por ser e(t) lineal.",-3.83,35,W)),run_time=.65)
        self.play(FadeIn(line("En hardware, dt real puede variar.",-4.72,33,M)),FadeIn(line("No garantiza llegar exactamente a 1 s.",-5.36,32,M)),FadeIn(line("Si el actuador satura, aplicar antiwindup.",-6.25,32,A)),run_time=.75);self.wait(4.3);self.close()
