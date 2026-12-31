from manim import *
import numpy as np
import json
from pathlib import Path
from simulation import constellation,simulate,SEED,N
config.background_color="#071A28";config.frame_width=9;config.frame_height=16
BG="#071A28"; C="#35E4DE"; A="#FFC66D"; W="#F5F8FA"; M="#9EB2C4"; D="#294455"; ERR="#FF7D89"
BITS=[1,0,1,1]
DATA,SAMPLES=simulate(True)
def txt(s,size=38,col=W,maxw=8.1,font="DejaVu Sans"):
    m=Text(s,font=font,font_size=size,color=col)
    if m.width>maxw:m.scale_to_fit_width(maxw)
    return m
def label(s,x,y,size=38,col=W,maxw=8.1,font="DejaVu Sans"):
    return txt(s,size,col,maxw,font).move_to([x,y,0])
def line(s,y,size=38,col=W,maxw=8.1):return label(s,0,y,size,col,maxw)
def box(s,t,x,y,w=7.6,h=1.15,col=C):
    r=RoundedRectangle(width=w,height=h,corner_radius=.16,stroke_color=col,stroke_width=2,fill_color=D,fill_opacity=.4).move_to([x,y,0])
    return VGroup(r,label(s,x,y+.22,30,col,w-.3),label(t,x,y-.23,28,W,w-.3))
def plane(x,y,span=3.3,extent=1.25):
    o=np.array([x,y,0]); scale=span/(2*extent)
    p=lambda z:o+scale*np.array([np.real(z),np.imag(z),0])
    grid=VGroup(Line(p(-extent),p(extent),color=M,stroke_width=2),Line(p(-1j*extent),p(1j*extent),color=M,stroke_width=2),
                label("I",p(extent)[0]+.12,y-.2,25,M),label("Q",x+.17,p(1j*extent)[1]+.13,25,M))
    return grid,p
def wave(kind,y,height=1.1,w=7.15,labels=True):
    x0=-3.4; p=lambda t,v: np.array([x0+w*t/4,y+height*v,0])
    g=VGroup(Line(p(0,0),p(4,0),color=D,stroke_width=2))
    for k in range(5):
        if k>0 and k<4:g.add(DashedLine(p(k,-1.12),p(k,1.12),color=D,stroke_width=2))
        if labels:g.add(label(str(k),p(k,-1.25)[0],p(k,-1.25)[1],24,M))
    if labels:
        g.add(label("t (ms)",3.36,y-height*1.5-.13,25,M))
        for k,b in enumerate(BITS):g.add(label(str(b),p(k+.5,1.35)[0],p(k+.5,1.35)[1],31,A))
    paths=VGroup()
    for k,b in enumerate(BITS):
        u=np.linspace(0,1,150)
        v=b*np.cos(2*np.pi*4*u) if kind=="ASK" else np.cos(2*np.pi*(4 if b else 2)*u) if kind=="FSK" else np.cos(2*np.pi*4*u+np.pi*b)
        paths.add(VMobject(color=C if kind!="PSK" else A,stroke_width=4).set_points_as_corners([p(k+a,z) for a,z in zip(u,v)]))
    return g,paths,p
def const_points(k,x,y,span=5,ext=1.25,labs=True):
    g,p=plane(x,y,span,ext); c,ls=constellation(k)
    for z,l in zip(c,ls):
        g.add(Dot(p(z),radius=.10 if k==2 else .08,color=C if k==2 else A))
        if labs:
            g.add(txt(''.join(str(a) for a in l),27 if k==2 else 21,W).next_to(p(z),UR,.10))
    return g,p,c,ls
class Base(Scene):
    ep=""; subtitle=""
    def start(self):
        self.h=VGroup(line("INTELLECTA / COMUNICACIONES DIGITALES",7.45,26,C),line(self.ep+" · "+self.subtitle,7.0,31,M),Line([-4.05,6.65,0],[4.05,6.65,0],color=D,stroke_width=2))
        self.f=line("CONOCIMIENTO EN MOVIMIENTO",-7.43,22,M)
        self.add(self.h,self.f);self.boundaries=[]
    def cut(self,*m):
        self.boundaries.append(round(self.time,3))
        self.remove(*[a for a in list(self.mobjects) if a is not self.h and a is not self.f])
        if len(self.boundaries)==1:self.add(*m)
        else:self.play(FadeIn(VGroup(*m),shift=UP*.10),run_time=.35)
    def close(self):
        self.boundaries.append(round(self.time,3));Path(f'{self.ep}_boundaries.json').write_text(json.dumps(self.boundaries))
class EP097(Base):
    ep="EP097";subtitle="ASK, FSK Y PSK"
    def construct(self):
        self.start()
        g=VGroup(line("¿Cómo viajan estos cuatro bits?",5.82,48),line("1  ·  0  ·  1  ·  1",4.91,54,A),line("Tres formas de modificar una portadora",4.13,32,M))
        for kind,y,desc in [('ASK',2.35,'amplitud'),('FSK',-.45,'frecuencia'),('PSK',-3.24,'fase')]:
            ax,ws,p=wave(kind,y,.70,6.6,False);g.add(label(kind+" · "+desc,-2.50,y+.99,31,C if kind!='PSK' else A),ax,ws)
        g.add(line("Mismos datos. Distintas ondas.",-5.73,42,W),line("T de símbolo = 1 ms",-6.36,30,M))
        self.cut(g)
        scan=Line([-3.4,3.17,0],[-3.4,-4.08,0],color=W,stroke_width=2)
        self.play(Create(scan),run_time=.35);self.play(scan.animate.shift(RIGHT*6.6),run_time=3.5,rate_func=linear);self.remove(scan);self.wait(2)
        # System flow
        title=VGroup(line("¿Qué significa modular?",5.92,54),line("La moduladora cambia la portadora.",5.05,34,M))
        b1=box("MODULADORA","Bits 1011",-2.02,3.5,3.85,1.25,A);b2=box("PORTADORA LOCAL","A cos(2π f_c t + φ)",2.02,3.5,3.85,1.25,C)
        b3=box("MODULADOR","Señal modulada",0,1.55);b4=box("CANAL","Transmisión de señal",0,-.45);b5=box("DEMODULADOR","Decisión de símbolo",0,-2.45)
        self.cut(title,b1,b2)
        arrows=VGroup(Arrow(b1[0].get_bottom(),b3[0].get_top()+LEFT*1.8,buff=.05,color=A),Arrow(b2[0].get_bottom(),b3[0].get_top()+RIGHT*1.8,buff=.05,color=C))
        self.play(Create(arrows),FadeIn(b3),run_time=.7)
        self.play(GrowArrow(Arrow(b3[0].get_bottom(),b4[0].get_top(),buff=.1,color=C)),FadeIn(b4),run_time=.65)
        self.play(GrowArrow(Arrow(b4[0].get_bottom(),b5[0].get_top(),buff=.1,color=C)),FadeIn(b5),run_time=.65)
        self.play(FadeIn(line("s(t) = A cos(2π f_c t + φ)",-4.46,43,W)),FadeIn(line("ASK: A      FSK: f      PSK: φ",-5.66,36,A)),run_time=.55);self.wait(3.6)
        for mode,title,sub,formula,foot in [
            ('ASK','ASK: cambia la amplitud','OOK: caso binario, portadora presente o ausente','s_b(t) = A_b cos(2π f_c t)','A₀ = 0    ·    A₁ = A   (f_c = 4 kHz)'),
            ('FSK','FSK: cambia la frecuencia','BFSK: amplitud constante; 0 → 2 kHz, 1 → 4 kHz','s_b(t) = A cos(2π f_b t + φ_b)','f₀ = 2 kHz    ·    f₁ = 4 kHz'),
            ('PSK','PSK: cambia la fase','BPSK: dos fases opuestas, misma amplitud','s_b(t) = A cos(2π f_c t + πb)','Bit 0 → 0°    ·    bit 1 → 180°')]:
            ag,wp,p=wave(mode,.8,1.55,7.1,True)
            self.cut(line(title,5.90,54),line(sub,5.0,33,M),line("Datos: 1  0  1  1",4.1,40,A),ag,label("s(t)",-3.68,2.58,27,M),line("T de símbolo = 1 ms",-4.5,35,M))
            self.play(LaggedStart(*[Create(w) for w in wp],lag_ratio=.45),run_time=2.8)
            marker=Line(p(0,-1.15),p(0,1.15),color=W,stroke_width=3)
            self.add(marker);self.play(marker.animate.shift(RIGHT*7.1),run_time=1.6,rate_func=linear);self.remove(marker)
            self.play(FadeIn(line(formula,-5.42,42,C)),FadeIn(line(foot,-6.22,34,W)),run_time=.5);self.wait(1.65)
        # decode
        title=line("De la onda a los bits",5.91,54)
        ag,wp,p=wave("FSK",2.3,1.23,7.1,False)
        boxes=VGroup(*[box(str(b),"símbolo",x, -.82,1.7,1.2,C) for b,x in zip(BITS,[-2.85,-.95,.95,2.85])])
        self.cut(title,line("El receptor estima cada símbolo.",5.0,35,M),ag,wp)
        self.play(LaggedStart(*[FadeIn(b) for b in boxes],lag_ratio=.35),run_time=2.1)
        self.play(FadeIn(line("Bits estimados: 1 0 1 1",-2.62,44,C)),run_time=.65)
        self.play(FadeIn(line("b ∈ {0, 1}",-3.73,41,W)),FadeIn(line("En un canal ideal recuperamos las etiquetas.",-4.75,33,M)),run_time=.6)
        self.wait(1.1);self.play(FadeIn(line("El ruido y la separación entre estados",-5.67,31,A)),FadeIn(line("determinan los errores.",-6.23,31,W)),run_time=.55);self.wait(2.9);self.close()
class EP098(Base):
    ep="EP098";subtitle="CONSTELACIONES QPSK Y 16-QAM"
    def construct(self):
        self.start()
        g1,p1,c1,l1=const_points(2,-2.04,1.05,3.45,1.2,False);g2,p2,c2,l2=const_points(4,2.04,1.05,3.45,1.2,False)
        self.cut(line("¿El doble de bits en un símbolo?",5.89,47),line("QPSK → 16-QAM: sí.",5.04,38,C),
                 label("QPSK",-2.04,3.48,39,C),label("16-QAM",2.04,3.48,39,A),g1,g2,
                 label("2 bits",-2.04,-1.25,43,C),label("4 bits",2.04,-1.25,43,A),line("1 Mbaud", -2.48,44,W),
                 label("2 Mbit/s",-2.04,-3.36,41,C),label("4 Mbit/s",2.04,-3.36,41,A),
                 line("Pero hay un precio: puntos más próximos.",-5.63,34,W),line("Sin FEC ni encabezados",-6.32,29,M))
        for k in range(4):
            r1=Circle(radius=.18,color=W).move_to(p1(c1[k]));r2=Circle(radius=.18,color=W).move_to(p2(c2[[0,5,10,15][k]]))
            self.play(FadeIn(r1),FadeIn(r2),run_time=.3);self.wait(.3);self.remove(r1,r2)
        self.wait(3.2)
        ax,p=plane(-.1,1.1,5.8,4.0);o=p(0);a=p(3);b=p(3+2j)
        self.cut(line("Un símbolo es un punto",5.9,54),line("I: real · Q: imaginario",5.0,36,M),ax)
        self.play(GrowArrow(Arrow(o,a,buff=0,color=A,stroke_width=5)),FadeIn(label("I = 3",a[0]-.55,a[1]-.5,31,A)),run_time=1.1)
        self.play(GrowArrow(Arrow(a,b,buff=0,color=A,stroke_width=5)),FadeIn(label("Q = 2",a[0]+.65,(a[1]+b[1])/2,31,A)),run_time=1)
        self.play(GrowArrow(Arrow(o,b,buff=0,color=C,stroke_width=6)),FadeIn(Dot(b,color=W,radius=.14)),run_time=1.1)
        self.play(FadeIn(line("s = I + jQ",-3.43,55,C)),FadeIn(line("Ejemplo: s = 3 + j2",-4.52,43,W)),run_time=.75);self.wait(2.5)
        for k,name,form,sub,foot in [(2,'QPSK','s = (±1 ± j) / √2','Cuatro fases, igual módulo; 2 bits/símbolo','Vecinos Gray: difieren en un solo bit'),
                                    (4,'16-QAM','I, Q ∈ {−3, −1, 1, 3} / √10','Amplitud y fase; 4 bits/símbolo','Gray por eje: 00, 01, 11, 10')]:
            graph,p,c,ls=const_points(k,0,.65,5.6,1.22,True)
            self.cut(line(name+": símbolos discretos",5.92,49),line(sub,5.01,33,M),graph)
            inds=[0,1,3,2] if k==2 else [0,1,2,3,7,11,15]
            for i in inds:
                z=c[i]; ring=Circle(radius=.18,color=W).move_to(p(z));v=Arrow(p(0),p(z),buff=0,color=C if k==2 else A,stroke_width=4)
                text=line(''.join(map(str,ls[i])),-3.12,48,C if k==2 else A)
                self.play(FadeIn(ring),GrowArrow(v),FadeIn(text),run_time=.28);self.wait(.24);self.remove(ring,v,text)
            self.play(FadeIn(line(form,-4.20,41,W)),FadeIn(line("Energía media por símbolo = 1",-5.10,35,C)),FadeIn(line(foot,-6.05,33,A)),run_time=.7);self.wait(3.2)
        # throughput explicitly preserved
        self.cut(line("Bits, símbolos y velocidad",5.9,53),line("M = número de símbolos equiprobables",5.03,34,M),line("k = log₂(M)",3.95,50,W))
        for name,kval,col,y in [("QPSK",2,C,1.85),("16-QAM",4,A,-.75)]:
            self.play(FadeIn(box(name+f" · {kval} bits por símbolo",f"1 Mbaud → {kval} Mbit/s",0,y,7.6,1.58,col)),run_time=.7)
            pulses=VGroup(*[Rectangle(width=.19,height=.32,color=col,fill_color=col,fill_opacity=.8,stroke_width=0).move_to([-3.1+j*.28,y-1.03,0]) for j in range(kval*4)])
            self.play(LaggedStart(*[GrowFromCenter(r) for r in pulses],lag_ratio=.06),run_time=.95)
        self.play(FadeIn(line("R_b = R_s log₂(M)",-4.2,52,C)),FadeIn(line("Tasa bruta, sin FEC ni encabezados",-5.25,33,M)),run_time=.7);self.wait(2.4)
        # distance compare
        g1,p1,c1,_=const_points(2,-2.04,.8,3.45,1.2,False);g2,p2,c2,_=const_points(4,2.04,.8,3.45,1.2,False)
        self.cut(line("¿Por qué no usar siempre 16-QAM?",5.9,48),line("Misma energía media por símbolo: 1",5.02,34,M),
                 label("QPSK",-2.04,3.29,38,C),label("16-QAM",2.04,3.29,38,A),g1,g2)
        self.play(Create(Line(p1(c1[0]),p1(c1[1]),color=W,stroke_width=6)),Create(Line(p2(c2[0]),p2(c2[1]),color=W,stroke_width=6)),run_time=.7)
        self.play(FadeIn(label("√2 = 1,414",-2.04,-1.48,35,C)),FadeIn(label("2/√10 = 0,632",2.04,-1.48,35,A)),run_time=.6)
        self.play(FadeIn(line("d mínima: separación entre vecinos",-3.10,37,W)),FadeIn(line("Más bits ≠ igual BER",-4.28,44,A)),run_time=.6)
        self.play(FadeIn(line("Ni igual ancho de banda garantizado.",-5.34,33,M)),run_time=.5);self.wait(4.3);self.close()
class EP099(Base):
    ep="EP099";subtitle="BER · QPSK VS 16-QAM"
    def construct(self):
        self.start()
        self.cut(line("¿Duplicar bits tiene un costo?",5.91,51),line("BER simulada · E_b/N₀ = 6 dB",5.03,38,M),
                 line("QPSK",3.82,42,C),line("16-QAM",.23,42,A),line("Mismo E_b/N₀, energía de símbolo = 1",-4.31,35,W),line("AWGN coherente · sin FEC",-5.25,33,M),line("No son mediciones de hardware.",-6.04,32,M))
        b1=Rectangle(width=6.23*(.00248/.0279975),height=.72,fill_color=C,fill_opacity=.95,stroke_width=0).move_to([-3.58,2.45,0],aligned_edge=LEFT)
        b2=Rectangle(width=6.23,height=.72,fill_color=A,fill_opacity=.95,stroke_width=0).move_to([-3.58,-1.15,0],aligned_edge=LEFT)
        self.add(line("0,00248",1.35,48,C),line("0,02800", -2.25,48,A),b1.copy().set_fill(opacity=0).set_stroke(C,2),b2.copy().set_fill(opacity=0).set_stroke(A,2))
        self.play(GrowFromEdge(b1,LEFT),GrowFromEdge(b2,LEFT),run_time=2.3);self.wait(3.3)
        self.cut(line("Medí errores de bit",5.92,54),line("Contá bits, no símbolos.",5.01,35,M),
                 box("BITS TRANSMITIDOS","10.000",0,2.7,7.4,1.55,C),box("BITS ERRÓNEOS","25",0,.1,7.4,1.55,A))
        self.play(FadeIn(line("BER = N_err / N_b",-2.25,51,C)),run_time=.75)
        self.play(FadeIn(line("25 / 10.000 = 0,0025",-3.44,46,W)),FadeIn(line("0,25 %",-4.58,54,A)),run_time=.8);self.wait(3.75)
        # actual seed samples
        g1,p1=plane(-2.04,1.05,3.6,1.60);g2,p2=plane(2.04,1.05,3.6,1.60)
        for k,g,p,col in [(2,g1,p1,C),(4,g2,p2,A)]:
            c,ls,idx,s,r,j,n0=SAMPLES[k]
            for z in c:g.add(Dot(p(z),radius=.065,color=col))
            # decision boundaries same scale
            th=[0] if k==2 else [-2/np.sqrt(10),0,2/np.sqrt(10)]
            for b in th:g.add(DashedLine(p(complex(b,-1.6)),p(complex(b,1.6)),color=D,stroke_width=1.5),DashedLine(p(complex(-1.6,b)),p(complex(1.6,b)),color=D,stroke_width=1.5))
        self.cut(line("El ruido desplaza los símbolos",5.9,49),line("Misma escala I–Q · E_b/N₀ = 6 dB",5.03,36,M),
                 label("QPSK",-2.04,3.45,35,C),label("16-QAM",2.04,3.45,35,A),g1,g2,
                 line("r = s + n",-2.57,53,W),line("n_I, n_Q ~ N(0, N₀/2) · independientes",-3.57,36,W))
        for k,p,col in [(2,p1,C),(4,p2,A)]:
            c,ls,idx,s,r,j,n0=SAMPLES[k]
            dots=VGroup(*[Dot(p(z),radius=.029,color=ERR if j[i]!=idx[i] else col,fill_opacity=.58) for i,z in enumerate(r)])
            self.play(FadeIn(dots),run_time=.7)
        # selected actual first 16QAM error: sent → received → nearest
        c,ls,idx,s,r,j,n0=SAMPLES[4];i=int(np.flatnonzero(j!=idx)[0])
        sent=Circle(radius=.12,color=W).move_to(p2(s[i]));rec=Dot(p2(r[i]),radius=.07,color=ERR);dec=Circle(radius=.14,color=A).move_to(p2(c[j[i]]))
        self.play(FadeIn(sent),GrowArrow(Arrow(p2(s[i]),p2(r[i]),buff=0,color=ERR,stroke_width=3,max_tip_length_to_length_ratio=.25)),FadeIn(rec),run_time=.8)
        self.play(FadeIn(dec),Create(DashedLine(p2(r[i]),p2(c[j[i]]),color=W)),run_time=.65)
        self.play(FadeIn(line("128 muestras de esta simulación por esquema",-4.65,31,M)),FadeIn(line("Rosa: decisión de símbolo incorrecta",-5.54,32,ERR)),run_time=.6);self.wait(2.1)
        self.cut(line("¿Qué igualamos al comparar?",5.92,52),line("E_b/N₀, no E_s/N₀.",5.01,41,C),
                 box("QPSK · k = 2","E_s = 1  ·  E_b = 0,5",0,2.55,7.6,1.6,C),box("16-QAM · k = 4","E_s = 1  ·  E_b = 0,25",0,-.1,7.6,1.6,A))
        self.play(FadeIn(line("k = log₂ M      E_b = 1/k",-2.48,45,W)),run_time=.6)
        self.play(FadeIn(line("γ_b = E_b/N₀ = 10^(dB/10)",-3.50,41,W)),FadeIn(line("N₀ = 1/(k γ_b)",-4.50,45,C)),run_time=.7)
        self.play(FadeIn(line("6 dB: σ por eje = 0,2506 vs 0,1772",-5.69,34,A)),run_time=.5);self.wait(3.4)
        self.cut(line("Simulá y decidí por distancia",5.90,49),line("N = 200.000 símbolos/esquema/punto",5.02,34,M),
                 line("ŝ = arg min |r − c|²  (c ∈ C)",3.86,42,C))
        code=["# c normalizada; labels Gray",
              "idx = rng.integers(len(c), size=N)",
              "s = c[idx]    # una vez por esquema",
              "for db in [0,2,4,6,8]:",
              "    n0 = 1/(k*10**(db/10))",
              "    n = np.sqrt(n0/2)*(",
              "        rng.normal(size=N)",
              "        + 1j*rng.normal(size=N))",
              "    r = s+n",
              "    j = np.argmin(abs(r[:,None]-c)**2,1)",
              "    ber = np.mean(labels[j]!=labels[idx])"]
        rows=VGroup()
        for i,x in enumerate(code):
            ind=len(x)-len(x.lstrip());m=txt(x.lstrip(),28,C if i in [0,3,10] else W,7.7-ind*.09,"DejaVu Sans Mono");m.move_to([-3.88+ind*.09+m.width/2,2.86-i*.48,0]);rows.add(m)
        bb=RoundedRectangle(width=8.15,height=rows.height+.40,corner_radius=.15,stroke_color=D).move_to([0,rows.get_center()[1],0])
        self.add(bb);self.play(LaggedStart(*[FadeIn(m,shift=RIGHT*.10) for m in rows],lag_ratio=.1),run_time=2.7)
        self.play(FadeIn(line("rng = default_rng(20261227)",-4.44,36,M)),FadeIn(line("Código completo: simulation.py",-5.43,33,A)),run_time=.7);self.wait(3.6)
        # actual Monte Carlo graph
        self.cut(line("Resultados Monte Carlo",5.9,54),line("BER · AWGN coherente sin FEC",5.01,35,M))
        ax=Axes(x_range=[0,8,2],y_range=[-4,0,1],x_length=6.5,y_length=5.4,axis_config={"color":M,"stroke_width":2,"include_tip":False}).move_to([.45,.7,0])
        grid=VGroup(*[Line(ax.c2p(0,y),ax.c2p(8,y),color=D,stroke_width=1.5) for y in [-4,-3,-2,-1,0]])
        nums=VGroup(*[txt(str(x),27,M).next_to(ax.c2p(x,-4),DOWN,.13) for x in [0,2,4,6,8]],*[txt('10'+{'-4':'⁻⁴','-3':'⁻³','-2':'⁻²','-1':'⁻¹','0':'⁰'}[str(y)],26,M).next_to(ax.c2p(0,y),LEFT,.10) for y in [-4,-3,-2,-1,0]])
        self.add(grid,ax,nums,line("E_b/N₀ (dB)",-2.96,31,M))
        for k,col in [(2,C),(4,A)]:
            pp=[ax.c2p(row['db'],np.log10(row['ber'])) for row in DATA if row['k']==k]
            curve=VMobject(color=col,stroke_width=5).set_points_as_corners(pp)
            self.play(Create(curve),*[GrowFromCenter(Dot(p,radius=.075,color=col)) for p in pp],run_time=1.15)
        self.add(label("QPSK",-2.6,-3.66,32,C),label("16-QAM",2.1,-3.66,32,A))
        self.play(Create(DashedLine(ax.c2p(6,-4),ax.c2p(6,0),color=W)),FadeIn(line("6 dB: 0,00248  vs  0,02800",-4.35,41,W)),run_time=.6)
        self.play(FadeIn(line("QPSK teórica: P_b = Q(√(2γ_b))",-5.21,36,C)),FadeIn(line("16-QAM: mayor BER en este intervalo.",-6.11,34,A)),run_time=.65);self.wait(5.2);self.close()
