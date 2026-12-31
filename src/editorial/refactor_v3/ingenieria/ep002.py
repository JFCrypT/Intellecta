from common import *
from model import WN,RCRIT,TRLC,RLCS
def schematic(kind,y):
 xL=-2.75;xR=2.7;top=y+.65;bot=y-.65;left=np.array([xL,y,0]);src=Circle(radius=.34,color=W,stroke_width=3).move_to(left)
 g=VGroup(src,Lb("+",xL,y+.10,23,W),Lb("−",xL,y-.13,24,W),Lb("1 V",xL-.70,y,29,A),Line([xL,top,0],[xL,y+.34,0],color=W,stroke_width=3),Line([xL,y-.34,0],[xL,bot,0],color=W,stroke_width=3),Line([xL,bot,0],[xR,bot,0],color=W,stroke_width=3),Line([xL,top,0],[-1.9,top,0],color=W,stroke_width=3))
 pts=[[-1.9,top,0]]+[[x,top+(.13 if i%2==0 else -.13),0] for i,x in enumerate(np.linspace(-1.76,-.65,9))]+[[-.5,top,0]]
 g.add(VMobject(color=W,stroke_width=3).set_points_as_corners(pts),Lb("R",-.99,top+.41,27,C))
 if kind in ('RL','RLC'):
  g.add(Line([-.5,top,0],[-.17,top,0],color=W,stroke_width=3))
  for j in range(4):g.add(Arc(radius=.18,start_angle=PI,angle=-PI,arc_center=[.01+.36*j,top,0],color=W,stroke_width=3))
  g.add(Line([1.27,top,0],[xR,top,0],color=W,stroke_width=3),Lb("L",.56,top+.41,27,C))
 else:g.add(Line([-.5,top,0],[xR,top,0],color=W,stroke_width=3))
 if kind in ('RC','RLC'):
  g.add(Line([xR,top,0],[xR,y+.12,0],color=W,stroke_width=3),Line([xR-.24,y+.12,0],[xR+.24,y+.12,0],color=W,stroke_width=4),Line([xR-.24,y-.12,0],[xR+.24,y-.12,0],color=W,stroke_width=4),Line([xR,y-.12,0],[xR,bot,0],color=W,stroke_width=3),Lb("C",xR+.46,y,27,C))
 else:g.add(Line([xR,top,0],[xR,bot,0],color=W,stroke_width=3))
 return g
class EP002(Base):
 ep="EP002";section="ELECTRÓNICA";sub="TRANSITORIOS RC, RL Y RLC"
 def construct(self):
  self.start();g,p=graph((0,.04),(0,1.6),xt=[0,.01,.02,.03,.04],yt=[0,.4,.8,1.2,1.6],ylabel="v_C (V)")
  paths=VGroup(*[curve(TRLC,RLCS[z],p,col) for z,col in [(0.25,C),(1,A),(4,G)]])
  self.cut(title("¿Por qué unos circuitos oscilan?","RLC serie · escalón ideal de 1 V"),g,paths,Lb("ξ=0,25",-2.6,-3.0,32,C),Lb("ξ=1",0,-3.0,32,A),Lb("ξ=4",2.6,-3.0,32,G),line("Tres respuestas. Mismo L y C.",-4.35,41,W),line("Cambiamos el amortiguamiento.",-5.42,34,M))
  sc=Line(p(0,0),p(0,1.6),color=W,stroke_width=2);self.add(sc);self.play(sc.animate.shift(RIGHT*6.9),run_time=2.9,rate_func=linear);self.remove(sc);self.wait(2.8)
  self.cut(title("Ley de mallas y transitorio","Escalón de 1 V · condiciones iniciales nulas"),schematic("RLC",2.25))
  self.play(FadeIn(line("v_i = v_R + v_L + v_C",-.12,49,C)),run_time=.6)
  self.play(FadeIn(line("En conmutación: i_L y v_C son continuas",-1.45,36,W)),FadeIn(line("si no hay impulsos ideales.",-2.22,36,M)),run_time=.65)
  self.play(FadeIn(line("Resolver 0⁻, 0⁺ y ∞.",-3.76,45,A)),FadeIn(line("La salida será v_C o i, según circuito.",-5.20,34,W)),run_time=.6);self.wait(4.4)
  for kind,par,ymax,ylabel,eq,trans,num in [("RC","1 kΩ · 100 µF",1.1,"v_C (V)","RC·dv_C/dt + v_C = v_i","H_C(s) = 1/(RCs+1)","τ = RC = 0,1 s  ·  v_C(τ)=0,632 V"),("RL","R=10 Ω · L=1 H",.11,"i (A)","L·di/dt + Ri = v_i","H_I(s) = 1/(Ls+R)","τ = L/R = 0,1 s  ·  i(τ)=0,0632 A")]:
   amp=1 if kind=="RC" else .1;t=np.linspace(0,.5,300);val=amp*(1-np.exp(-t/.1));g,p=graph((0,.5),(0,ymax),cy=-.03,h=3.45,xt=[0,.1,.2,.3,.4,.5],yt=np.linspace(0,amp,6),ylabel=ylabel)
   self.cut(title(kind+" serie: respuesta de primer orden",par),schematic(kind,3.08),g);self.play(Create(curve(t,val,p)),run_time=1.45)
   d=Dot(p(.1,amp*(1-np.exp(-1))),radius=.12,color=A);self.play(FadeIn(d),Create(DashedLine(p(.1,0),d.get_center(),color=A)),run_time=.65)
   self.play(FadeIn(line(num,-3.28,35,A)),FadeIn(line(eq,-4.29,43,C)),FadeIn(line(trans,-5.34,42,W)),run_time=.8);self.wait(3.35)
  self.cut(title("RLC serie: intercambio de energía","Inductor y capacitor almacenan energía"),schematic("RLC",2.81),line("L = 0,1 H    ·    C = 100 µF",1.32,40,M))
  self.play(FadeIn(box("Inductor","E_L = L i²/2",-2.02,-.06,3.8,1.45,C)),FadeIn(box("Capacitor","E_C = C v_C²/2",2.02,-.06,3.8,1.45,A)),run_time=.65)
  self.play(FadeIn(line("LC·d²v_C/dt² + RC·dv_C/dt + v_C = v_i",-2.32,37,W)),run_time=.6)
  self.play(FadeIn(line("H(s) = V_C(s)/V_i(s)",-3.52,42,C)),FadeIn(line("= 1/(LCs²+RCs+1)",-4.43,47,W)),run_time=.65)
  self.play(FadeIn(line("α = R/(2L)    ·    ω₀ = 1/√(LC)",-5.76,37,A)),run_time=.55);self.wait(3.4)
  g,p=graph((0,.04),(0,1.6),xt=[0,.01,.02,.03,.04],yt=[0,.4,.8,1.2,1.6],ylabel="v_C (V)")
  self.cut(title("Tres regímenes de amortiguamiento","L = 0,1 H · C = 100 µF"),g)
  for z,col in [(.25,C),(1,A),(4,G)]:self.play(Create(curve(TRLC,RLCS[z],p,col)),run_time=.95)
  self.play(FadeIn(Lb("ξ=0,25",-2.65,-2.82,31,C)),FadeIn(Lb("ξ=1",0,-2.82,31,A)),FadeIn(Lb("ξ=4",2.65,-2.82,31,G)),run_time=.6)
  self.play(FadeIn(line("ξ = α/ω₀    ·    ω₀ = 316,23 rad/s",-3.66,39,W)),FadeIn(line("R_crítica = 63,25 Ω",-4.58,42,A)),run_time=.6)
  self.play(FadeIn(line("0<ξ<1: sub · ξ=1: crítico · ξ>1: sobre",-5.48,32,M)),FadeIn(line("ξ=0: sin amortiguación.",-6.10,31,M)),run_time=.5);self.wait(2.5)
  g,p=graph((0,.5),(0,1.1),xt=[0,.1,.2,.3,.4,.5],yt=[0,.2,.4,.6,.8,1],ylabel="normalizada");t=np.linspace(0,.5,250);v=1-np.exp(-t/.1)
  self.cut(title("RC y RL: misma forma normalizada","Cuando τ=0,1 s en ambos circuitos"),g)
  self.play(Create(curve(t,v,p,C,7)),run_time=1.1);self.play(Create(curve(t,v,p,A,3)),run_time=.9)
  self.play(FadeIn(line("RC: v_C/1 V · RL: i/0,1 A",-3.05,38,W)),FadeIn(line("v_C/V_i = i/(V_i/R) = 1 − e^(−t/τ)",-4.02,37,C)),run_time=.65)
  self.play(FadeIn(line("A 5τ: 99,33 % del valor final.",-5.20,42,A)),run_time=.6);self.wait(3.2);self.close()
