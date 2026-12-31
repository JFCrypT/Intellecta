from manim import *
import numpy as np
from scipy.signal import TransferFunction,step
config.frame_width=9;config.frame_height=16;config.pixel_width=540;config.pixel_height=960;config.frame_rate=24
BG="#071A28";CY="#35E4DE";AM="#FFC66D";WH="#F5F8FA";SO="#A4BDC8";GR="#355567";PK="#FF82B3";BL="#8DBBFF"
config.background_color=BG
def T(s,y=0,size=31,c=WH,bold=False,x=0,width=8.1):
 a=Text(s,font="DejaVu Sans",font_size=size,color=c,weight="BOLD" if bold else "NORMAL",line_spacing=.9)
 if a.width>width:a.scale_to_fit_width(width)
 return a.move_to([x,y,0])
def res(z,t):return step(TransferFunction([16],[1,8*z,16]),T=t)[1]
def pts(ax,x,y,col=CY):return VMobject(color=col,stroke_width=4).set_points_as_corners([ax.c2p(a,b) for a,b in zip(x,y)])
class Base(Scene):
 ep=""
 def brand(self):self.b=VGroup(T("INTELLECTA  /  "+self.ep,7.25,23,CY,True,-2.35),T("CONTROL · ELECTRÓNICA",7.25,19,SO,True,2.43,width=3.9));self.add(self.b)
 def h(self,title,sub=""):self.add(T(title,6.05,44,WH,True),T(sub,4.8,26,SO,True))
 def clean(self):self.remove(*[m for m in self.mobjects if m is not self.b])
 def ax(self,xr,yr,xname,yname,xt,yt,y=.35,w=7.1,h=6.8):
  ax=Axes(x_range=xr,y_range=yr,x_length=w,y_length=h,tips=False,axis_config={"color":SO,"stroke_width":2,"include_ticks":False}).move_to([0,y,0])
  labels=VGroup(T(xname,0,23,SO).next_to(ax,DOWN,.22),T(yname,0,23,SO).next_to(ax,UP,.15))
  xmin,xmax=xr[:2];ymin,ymax=yr[:2]
  for x in xt:
   p=ax.c2p(x,ymin);labels.add(Line(p,p+DOWN*.10,color=SO),T(str(x),0,22,SO).move_to(p+DOWN*.23))
  for yy in yt:
   p=ax.c2p(xmin,yy);labels.add(Line(p,p+RIGHT*.10,color=SO),T(str(yy),0,22,SO).move_to(p+LEFT*.33))
  if xt and yt:labels.add(Line(ax.c2p(xmin,ymin),ax.c2p(xmax,ymin),color=GR,stroke_width=1.5),Line(ax.c2p(xmin,ymin),ax.c2p(xmin,ymax),color=GR,stroke_width=1.5))
  labels[0].shift(DOWN*.45);self.add(ax,labels);return ax
 def sweep(self,ax,x,ys,colors,sec=3):
  coords=[np.array([ax.c2p(a,b) for a,b in zip(x,y)]) for y in ys]
  lines=[VMobject(color=c,stroke_width=4).set_points_as_corners([v[0],v[0]+RIGHT*1e-5]) for v,c in zip(coords,colors)]
  dots=[Dot(v[0],color=c,radius=.09) for v,c in zip(coords,colors)]
  group=VGroup(*lines,*dots);self.add(group)
  def update(m,a):
   k=a*(len(x)-1);j=min(int(k),len(x)-2);r=k-j
   for v,l,d in zip(coords,lines,dots):
    tip=(1-r)*v[j]+r*v[j+1];l.set_points_as_corners(np.vstack([v[:j+1],tip]));d.move_to(tip)
  self.play(UpdateFromAlphaFunc(group,update),run_time=sec,rate_func=linear);self.remove(group);self.add(*lines);return lines
 def stat(self,a,b=None):
  self.add(T(a,-4.65,35,AM,True))
  if b:self.add(T(b,-5.75,27,WH))
 def dash(self,ax,x0,y0,x1,y1,col=SO):return DashedLine(ax.c2p(x0,y0),ax.c2p(x1,y1),color=col,stroke_width=2)
 def dot(self,ax,x,y,col=AM):return Dot(ax.c2p(x,y),radius=.11,color=col)
class EP033(Base):
 ep="EP033"
 def construct(self):
  self.brand();t=np.linspace(0,4,241);first=1-np.exp(-2*t);second=res(.5,t)
  self.h("¿Por qué uno sobrepasa\ny el otro no?","MISMO ESCALÓN UNITARIO · CONDICIÓN INICIAL NULA")
  ax=self.ax([0,4,1],[0,1.4,.2],"Tiempo (s)","c(t)",[0,1,2,3,4],[0,.4,.8,1.2]);self.add(self.dash(ax,0,1,4,1))
  self.sweep(ax,t,[first,second],[CY,AM],3.2);self.stat("Misma ganancia estática: 1","Cian: primer orden  ·  Ámbar: segundo orden");self.wait(1.1);self.clean()
  self.h("Primer orden","M(s) = C(s)/R(s) = K/(Ts + 1)   ·   R(s) = 1/s")
  ax=self.ax([0,4,1],[0,1.4,.2],"Tiempo (s)","c(t)",[0,1,2,3,4],[0,.4,.8,1.2]);self.add(self.dash(ax,0,1,4,1))
  self.sweep(ax,t,[first],[CY],2);self.play(Create(self.dash(ax,.5,0,.5,1-np.exp(-1),AM)),FadeIn(self.dot(ax,.5,1-np.exp(-1))),run_time=.5)
  self.stat("T = 0,5 s   →   c(T) = 0,632","c(t) = K(1 − e^(−t/T))   ·   polo = −2 s⁻¹");self.wait(.9);self.clean()
  self.h("Segundo orden: ¿qué cambia?","M(s) = Kωₙ² / (s² + 2ζωₙs + ωₙ²)")
  ax=self.ax([0,4,1],[0,2.1,.5],"Tiempo (s)","c(t)",[0,1,2,3,4],[0,.5,1,1.5,2]);self.add(self.dash(ax,0,1,4,1))
  self.sweep(ax,t,[res(z,t) for z in [0,.25,.5,1,2]],[SO,AM,CY,BL,WH],3.1)
  self.stat("ζ = 0  /  0,25  /  0,5  /  1  /  2","Sin amort. / subamort. / subamort. / crítico / sobreamort.")
  self.add(T("gris / ámbar / cian / azul / blanco",-6.55,23,SO));self.wait(.8);self.clean()
  self.h("Los polos fijan el régimen","ωₙ = 4 rad/s  ·  variar el amortiguamiento ζ")
  ax=self.ax([-8,1,1],[-4.5,4.5,1],"Re(s)","Im(s)",[-8,-6,-4,-2,0],[-4,-2,0,2,4])
  q=ValueTracker(.0);f=lambda z:np.roots([1,8*z,16])
  roots=always_redraw(lambda:VGroup(*[Cross(Dot(ax.c2p(p.real,p.imag),radius=.13),stroke_color=AM,stroke_width=4) for p in f(q.get_value()) if p.real>=-8]))
  self.add(roots,always_redraw(lambda:T("ζ = %.2f"%q.get_value(),2.8,28,CY,True,x=-2.25)),T("p₁,₂ = −ζωₙ ± ωₙ√(ζ² − 1)",-4.65,32,WH,True));self.play(q.animate.set_value(1),run_time=2.0);self.play(q.animate.set_value(.5),run_time=.55)
  self.add(T("s² + 4s + 16 = 0  →  −2 ± j3,464 s⁻¹",-5.7,30,AM,True));self.wait(.8);self.clean()
  self.h("¿Cuánto sobrepasa?","0 < ζ < 1   ·   ωd = ωₙ√(1 − ζ²)")
  ax=self.ax([0,4,1],[0,1.4,.2],"Tiempo (s)","c(t)",[0,1,2,3,4],[0,.4,.8,1.2]);self.add(self.dash(ax,0,1,4,1));self.sweep(ax,t,[second],[CY],2.1)
  tp=np.pi/(4*np.sqrt(.75));yp=1+np.exp(-np.pi*.5/np.sqrt(.75));self.play(FadeIn(self.dot(ax,tp,yp)),Create(self.dash(ax,tp,0,tp,yp,AM)),run_time=.5)
  self.stat("tₚ = 0,907 s  ·  MO = 16,3 %","tₚ = π/ωd  ·  MO% = 100e^(−πζ/√(1−ζ²))");self.wait(1);self.clean()
  self.h("¿Cuándo se estabiliza?","Banda del 2 % · permanecer dentro, no solo entrar")
  ax=self.ax([0,4,1],[0,1.4,.2],"Tiempo (s)","c(t)",[0,1,2,3,4],[0,.4,.8,1.2]);ts=2.01908724
  band=Polygon(ax.c2p(0,.98),ax.c2p(4,.98),ax.c2p(4,1.02),ax.c2p(0,1.02),fill_color=AM,fill_opacity=.21,stroke_width=0)
  self.add(band,self.dash(ax,0,.98,4,.98,AM),self.dash(ax,0,1.02,4,1.02,AM));self.sweep(ax,t,[second],[CY],2);self.play(Create(self.dash(ax,ts,0,ts,.98,AM)),FadeIn(self.dot(ax,ts,.98)),run_time=.6)
  self.stat("tₛ ≈ 2,02 s   ·   banda ±2 %","4/(ζωₙ) = 2 s es solo una aproximación");self.wait(1.3)
class EP043(Base):
 ep="EP043"
 def construct(self):
  self.brand();self.h("¿Cuánto falta para\nla inestabilidad?","L(s) = 4/(s + 1)³   ·   respuesta sinusoidal permanente");t=np.linspace(0,2*np.pi,241)
  ax=self.ax([0,6.3,1],[-1.6,1.6,.5],"Tiempo (s)","Amplitud",[0,2,4,6],[-1,0,1]);self.sweep(ax,t,[np.sin(t),np.sqrt(2)*np.sin(t-3*np.pi/4)],[CY,AM],3)
  self.stat("ω = 1 rad/s:  |L| = √2  ∠ −135°","Cian: entrada  ·  Ámbar: salida");self.wait(1);self.clean()
  x=np.linspace(-2,2,241);w=10**x;mag=lambda w:20*np.log10(4/(1+w*w)**1.5);phase=lambda w:-3*np.degrees(np.arctan(w))
  self.h("La magnitud en decibeles","A(ω) = 20 log₁₀ |L(jω)|")
  ax=self.ax([-2,2,1],[-110,20,20],"log₁₀ ω (rad/s)","dB",[-2,-1,0,1,2],[-100,-60,-20,0,20]);self.sweep(ax,x,[mag(w)],[CY],2.6)
  self.play(FadeIn(self.dot(ax,0,mag(1))),run_time=.4);self.stat("ω = 1:  3,01 dB exactos","3 polos · pendiente final −60 dB/década");self.wait(.9);self.clean()
  self.h("La fase cae con cada polo","φ(ω) = −3 arctan(ω/ωₚ)   ·   ωₚ = 1 rad/s")
  ax=self.ax([-2,2,1],[-280,10,60],"log₁₀ ω (rad/s)","Fase (°)",[-2,-1,0,1,2],[-270,-180,-90,0]);self.sweep(ax,x,[phase(w)],[CY],2.6);self.play(FadeIn(self.dot(ax,0,phase(1))),run_time=.4);self.stat("ω = 1: −135°","Cada polo real aporta de 0° a −90°");self.wait(.8);self.clean()
  wc=np.sqrt(4**(2/3)-1)
  self.h("Margen de fase","ωcg: cruce de 0 dB · |L| = 1")
  ax=self.ax([-2,2,1],[-280,10,60],"log₁₀ ω (rad/s)","Fase (°)",[-2,-1,0,1,2],[-270,-180,-90,0]);self.add(pts(ax,x,phase(w)));self.play(Create(self.dash(ax,-2,-180,2,-180)),run_time=.5)
  z=np.log10(wc);p=phase(wc);self.play(FadeIn(self.dot(ax,z,p)),Create(Line(ax.c2p(z,-180),ax.c2p(z,p),color=AM,stroke_width=7)),run_time=.7)
  self.stat("MF = 27,14°  ·  ωcg = 1,233 rad/s","MF = 180° + ∠L(jωcg)");self.wait(1.6);self.clean()
  self.h("Margen de ganancia","ωcp: cruce de fase −180°")
  ax=self.ax([-2,2,1],[-110,20,20],"log₁₀ ω (rad/s)","dB",[-2,-1,0,1,2],[-100,-60,-20,0,20]);self.add(pts(ax,x,mag(w)));self.play(Create(self.dash(ax,-2,0,2,0)),run_time=.5)
  z=np.log10(np.sqrt(3));p=mag(np.sqrt(3));self.play(FadeIn(self.dot(ax,z,p)),Create(Line(ax.c2p(z,0),ax.c2p(z,p),color=AM,stroke_width=7)),run_time=.7)
  self.stat("MG = 6,02 dB  ·  ωcp = √3 rad/s","MGdB = −20 log₁₀|L(jωcp)|  ·  factor 2");self.wait(1.6);self.clean()
  self.h("Probemos: mover la ganancia","L(s) = K/(s + 1)³   ·   M(s) = K/[(s + 1)³ + K]")
  ax=self.ax([-3.5,1,1],[-2.5,2.5,1],"Re(s)","Im(s)",[-3,-2,-1,0,1],[-2,-1,0,1,2]);q=ValueTracker(4)
  def rr():
   k=q.get_value();c=CY if k<7.999 else AM if k<=8.001 else PK
   return VGroup(*[Cross(Dot(ax.c2p(p.real,p.imag),radius=.11),stroke_color=c,stroke_width=5) for p in np.roots([1,3,3,1+k])])
  self.add(always_redraw(rr),T("K=4 estable → K=8 marginal → K=10 inestable",-5.6,27,WH,True),always_redraw(lambda:T("K = %.2f"%q.get_value(),-4.65,36,AM,True)));self.play(q.animate.set_value(8),run_time=2);self.wait(.7);self.play(q.animate.set_value(10),run_time=1.1);self.wait(1.2)
def p(x,y):return np.array([x,y,0.])
def wire(*ps,col=SO):return VGroup(*[Line(p(*a),p(*b),color=col,stroke_width=3.1) for a,b in zip(ps,ps[1:])])
def node(x,y,col=CY):return Dot(p(x,y),radius=.065,color=col)
def ground(x,y):return VGroup(wire((x,y),(x,y-.15)),*[Line(p(x-w,y-.15-j*.115),p(x+w,y-.15-j*.115),color=SO,stroke_width=3) for j,w in enumerate([.31,.21,.11])])
def resistor(x,y1,y2,name,side=1):
 ym=(y1+y2)/2
 return VGroup(wire((x,y1),(x,ym+.44)),Rectangle(width=.28,height=.88,color=WH,stroke_width=3).move_to(p(x,ym)),wire((x,ym-.44),(x,y2)),T(name,ym,24,CY,True,x+side*.62,width=1.9))
def src(x,y1,y2,name,dependent=False):
 ym=(y1+y2)/2
 shape=(Square(side_length=.65,color=WH,stroke_width=3).rotate(PI/4) if dependent else Circle(radius=.46,color=WH,stroke_width=3)).move_to(p(x,ym))
 mark=Arrow(p(x,ym+.26),p(x,ym-.26),buff=0,color=AM,stroke_width=2.8,max_tip_length_to_length_ratio=.35) if dependent else VGroup(T("+",ym+.14,22,AM,x=x),T("−",ym-.17,22,AM,x=x))
 return VGroup(wire((x,y1),(x,ym+.46)),shape,mark,wire((x,ym-.46),(x,y2)),T(name,ym,24,AM,True,x+.95,width=1.65))
def npn(x,y):
 collector=p(x+.82,y+.83);emitter=p(x+.82,y-.83)
 return VGroup(Circle(radius=.90,color=GR,stroke_width=2.2).move_to(p(x+.14,y)),wire((x-.96,y),(x-.36,y)),Line(p(x-.36,y-.60),p(x-.36,y+.60),color=WH,stroke_width=6),Line(p(x-.36,y+.40),collector,color=WH,stroke_width=3.5),Arrow(p(x-.36,y-.40),emitter,buff=0,color=WH,stroke_width=3.3,max_tip_length_to_length_ratio=.20),T("B",y+.27,23,CY,True,x-.88),T("C",y+1.05,23,CY,True,x+.85),T("E",y-1.06,23,CY,True,x+.85))
def dc():
 return VGroup(wire((-3.1,-2.4),(-3.1,-1.45)),src(-3.1,2.75,-1.45,"10 V"),ground(-3.1,-2.4),wire((-3.1,2.75),(1.72,2.75)),node(-1.4,2.75),resistor(-1.4,2.75,-.1,"930 kΩ",-1),wire((-1.4,-.1),(-.96,-.1)),npn(0,-.1),wire((.82,.73),(1.72,.73)),resistor(1.72,2.75,.73,"5 kΩ"),wire((.82,-.93),(.82,-2.4)),ground(.82,-2.4),T("RB",1.0,20,SO,x=-.91),T("RC",1.4,20,SO,x=1.28))
def model(mode="EC",ro=False):
 b=-2.7;c=.5;r=2.9;top=2.25;bot=-.2
 group=VGroup(wire((b,top),(-1.65,top)),resistor(-1.65,top,bot,"rπ",-1),wire((-1.65,bot),(c,bot)),src(c,top,bot,"gm vπ",True),node(-1.65,top),node(-1.65,bot),node(c,top),node(c,bot),T("B",top+.36,25,CY,True,b),T("C",top+.36,25,CY,True,c),T("E",bot-.37,25,CY,True,c))
 if ro:group.add(wire((c,top),(r,top)),resistor(r,top,bot,"rₒ",1),wire((r,bot),(c,bot)))
 elif mode=="EC":group.add(wire((c,top),(r,top)),resistor(r,top,-1.1,"RC",-1),ground(r,-1.1),ground(c,bot-.55),wire((c,bot),(c,bot-.55)),T("vᵢ",top-.35,24,AM,True,b),T("vₒ",top+.38,24,AM,True,r))
 elif mode=="BC":group.add(wire((c,top),(r,top)),resistor(r,top,-1.1,"RC",-1),ground(r,-1.1),ground(b,top-.3),wire((b,top),(b,top-.3)),wire((c,bot),(r,bot)),T("vᵢ",bot-.45,24,AM,True,r),T("vₒ",top+.38,24,AM,True,r))
 elif mode=="CC":group.add(wire((c,top),(r,top)),ground(r,top-.25),wire((r,top),(r,top-.25)),wire((c,bot),(r,bot)),resistor(r,bot,-2.65,"RE",-1),ground(r,-2.65),T("vᵢ",top-.35,24,AM,True,b),T("vₒ",bot+.35,24,AM,True,r))
 return group
def hmodel():
 return VGroup(wire((-3,2),(-1.8,2)),resistor(-1.8,2,.75,"hie",-1),wire((-1.8,.75),(-1.8,.52)),Square(side_length=.58,color=WH).rotate(PI/4).move_to(p(-1.8,.10)),T("+",.27,22,AM,x=-1.8),T("−",-.06,22,AM,x=-1.8),T("hre vce",.10,21,CY,x=-.80),wire((-1.8,-.31),(-1.8,-.75),(.7,-.75),(2.8,-.75)),src(.7,2,-.75,"hfe ib",True),wire((.7,2),(2.8,2)),resistor(2.8,2,-.75,"",1),T("1/hoe",.625,22,CY,x=3.7,width=1.25),node(.7,2),node(.7,-.75),T("B",2.35,25,CY,True,-3),T("C",2.35,25,CY,True,.7),T("E común",-1.08,23,CY,True,.7))
class EP044(Base):
 ep="EP044"
 def construct(self):
  self.brand();self.h("¿Cómo amplifica un BJT\nuna señal pequeña?","CONTINUA + ALTERNA · LINEALIZACIÓN ALREDEDOR DE Q")
  ax=self.ax([0,6.3,1],[0,1.6,.4],"Tiempo","i_C (mA)",[0,2,4,6],[0,.4,.8,1.2,1.6]);t=np.linspace(0,2*np.pi,241);self.add(self.dash(ax,0,1,6.3,1,AM));self.sweep(ax,t,[1+.3*np.sin(t)],[CY],3.0)
  self.stat("i_C(t) = ICQ + ic(t)","Primero continua: Q. Luego equivalente de CA.");self.wait(.8);self.clean()
  self.h("Circuito de continua","Acoples abiertos · β = 100 · VBE = 0,7 V");self.add(dc())
  for path,c in [([(-3.1,2.75),(-1.4,2.75),(-1.4,-.1),(-.96,-.1)],AM),([(-3.1,2.75),(1.72,2.75),(1.72,.73),(.82,.73)],CY)]:
   d=Dot(p(*path[0]),color=c,radius=.10);self.add(d);self.play(MoveAlongPath(d,VMobject().set_points_as_corners([p(*pt) for pt in path])),run_time=1.3,rate_func=linear);self.remove(d)
  self.stat("IBQ = 10 μA  ·  ICQ = 1 mA  ·  VCEQ = 5 V","IBQ = (VCC − VBE)/RB  ·  ICQ = βIBQ");self.add(T("Q en región activa",-6.65,23,SO));self.wait(1.1);self.clean()
  self.h("Equivalente incremental","VCC a masa de CA · acoples y bypass en corto a banda media")
  self.add(model(ro=True).scale(.88).move_to([0,2.02,0]),T("Híbrido π: rπ, gm vπ, rₒ",3.75,26,CY,True));self.play(FadeIn(hmodel().scale(.83).move_to([0,-1.65,0])),run_time=.8);self.add(T("Modelo h de emisor común",.25,26,CY,True))
  self.stat("gm = 38,46 mS  ·  rπ = 2,60 kΩ  ·  re = 25,74 Ω","gm=ICQ/VT   ·   rπ=β/gm   ·   re=VT/IEQ; VT=26 mV");self.add(T("hie≈rπ; hfe≈β si hre≈hoe≈0",-6.65,24,SO));self.wait(2.5);self.clean()
  for mode,ttl,sub,gain,formula,zi in [("EC","Emisor común · invierte","Entrada B · salida C · emisor a masa de CA",-192.30769,"Aᵥ = −gm R′_C;  Zᵢ = RB ∥ rπ;  Zₒ = RC","Zᵢ ≈ 2,59 kΩ"),("BC","Base común · no invierte","Entrada E · salida C · base a masa de CA",192.30769,"Aᵥ = +gm R′_C;  Zᵢ ≈ re;  Zₒ ≈ RC","Zᵢ ≈ 25,74 Ω"),("CC","Colector común · sigue","Entrada B · salida E · colector a masa de CA",.974903,"Aᵥ = R′_E/(R′_E+re); Zᵢ = RB∥(β+1)(R′_E+re)","Zₒ ≈ RE ∥ re, fuente ideal")]:
   self.h(ttl,sub+" · rₒ → ∞");self.add(model(mode).scale(.9).move_to([0,1.78,0]),T("Polarización y RL no dibujadas",-.58,19,SO,x=-.8))
   ax=self.ax([0,6.3,1],[-1.2,1.2,.5],"","",[],[],y=-2.7,w=6.8,h=2.05);self.add(T("Cian: entrada · ámbar: salida (normalizadas)",-1.35,23,SO))
   self.sweep(ax,t,[np.sin(t),np.sign(gain)*np.sin(t)],[CY,AM],2.1)
   if gain>0:self.add(T("Coinciden en fase al normalizar",-3.95,20,AM,True))
   self.stat("Aᵥ ≈ "+("%.3f"%gain).replace(".",",")+"  ·  "+zi,formula)
   self.add(T("R′_C=RC∥RL (sin RL: RC=5 kΩ)" if mode!="CC" else "R′_E=RE∥RL=1 kΩ",-6.45,23,SO),T("Zₒ: retirar RL y anular entrada · Aᵢ=AᵥZᵢ/RL",-7.03,22,SO));self.wait(1.1)
   if mode!="CC":self.clean()
