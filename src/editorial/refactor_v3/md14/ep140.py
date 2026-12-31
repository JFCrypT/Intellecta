from md_common import *
from fractions import Fraction as F
class EP140(MD):
 ep='EP140';sub='MODELOS DINÁMICOS DISCRETOS'
 def threshold(self):
  g,p=graph((1,23),(0,1300),cy=-.10,w=6.5,h=4.8,xt=[1,6,11,16,21],yt=[0,500,1000],xlabel='año n',ylabel='cuentas')
  self.play(FadeIn(g),run_time=.45);self.add(DashedLine(p(1,1000),p(23,1000),color=A,stroke_width=3))
  vals=[96*1.12**(i-1) for i in range(1,24)];dots=VGroup();pts=[]
  for i,v in enumerate(vals,1):
   q=Dot(p(i,v),radius=.065,color=A if i>=22 else C);pts.append(p(i,v));dots.add(q)
  self.play(LaggedStart(*[FadeIn(q,scale=.6) for q in dots],lag_ratio=.11),run_time=3.6)
  self.play(FadeIn(line('Año 21 ≈ 926 · año 22 ≈ 1037',-3.7,33,C)),run_time=.5)
  self.add(line('Primer año entero con aₙ > 1000: 22',-4.4,38,A),footer('Modelo ideal: sin límite de recursos.',-5.35))
 def cobweb(self):
  R=2.8;x=.2
  g,p=graph((0,1),(0,1),cy=-.3,w=6.7,h=4.1,xt=[0,.5,1],yt=[0,.5,1],xlabel='xₙ',ylabel='xₙ₊₁')
  self.play(FadeIn(g),run_time=.32);xx=np.linspace(0,1,141)
  f=lambda x:R*x*(1-x)
  self.play(Create(curve(xx,[f(t) for t in xx],p,C,4)),Create(Line(p(0,0),p(1,1),color=M,stroke_width=2)),run_time=.7)
  star=1-1/R;self.add(Dot(p(star,star),color=G,radius=.11))
  self.add(Lb('x* ≈ 0,642857',p(star,star)[0]+.9,p(star,star)[1]+.24,23,G,maxw=2.6))
  initial=Dot(p(x,0),radius=.12,color=A);self.add(initial)
  for i in range(13):
   y=f(x);a=p(x,0 if i==0 else x);b=p(x,y);d=p(y,y)
   self.play(Create(Line(a,b,color=A,stroke_width=3)),initial.animate.move_to(b),run_time=.19)
   self.play(Create(Line(b,d,color=A,stroke_width=3)),initial.animate.move_to(d),run_time=.19)
   x=y
  self.add(line(f'x₁₃ ≈ {x:.4f}'.replace('.',','),-3.85,36,A),footer('Las líneas son iteraciones discretas, no tiempo continuo.',-5.60))
 def construct(self):
  self.start()
  self.cut(title('¿Crecer para siempre?','Tres modelos: aumentar, estabilizar, saldar'),line('12% anual · 96 cuentas iniciales',3.72,36,C),line('¿Cuándo superará las 1000 cuentas?',-6.0,31,A))
  self.threshold();self.wait(1.4)
  self.cut(title('Crecimiento exponencial','96 cuentas en el primer año'),tag('aₙ = 96·1,12ⁿ⁻¹'))
  self.add(line('aₙ = 1,12·aₙ₋₁',3.1,35,W))
  self.threshold();self.wait(1.8)
  self.cut(title('¿Qué ocurre con recursos finitos?','Regancho · población normalizada'),tag('aₙ₊₁ = b aₙ(M − aₙ)'))
  self.add(line('x=a/M; r=bM; M>0',3.1,31,W),line('xₙ₊₁ = r xₙ(1−xₙ)',2.35,41,C))
  self.cobweb()
  self.add(line('r=2,8; x₀=0,2; [0,1] invariante si 0≤r≤4',-4.67,28,C));self.wait(1.6)
  self.cut(title('El zigzag no es casual','Punto fijo y estabilidad local'),tag('x* = 1 − 1/r ≈ 0,642857'))
  self.add(line('f′(x*) = 2 − r = −0,8',3.1,41,G))
  self.cobweb()
  self.add(line('|f′(x*)| < 1 → estable localmente',-4.62,31,G));self.wait(1.6)
  self.cut(title('La deuda también tiene dinámica','Ejemplo ilustrativo, no una oferta financiera'),tag('C=1000; I=2% al mes; P=150'))
  self.add(line('Bₙ₊₁ = (1+I)Bₙ − P',3.1,42,C))
  B=F(1000);rate=F(51,50);P=F(150);bal=[B];pmts=[]
  while B:
   accrued=B*rate;v=min(P,accrued);B=accrued-v;bal.append(B);pmts.append(v)
  g,p=graph((0,8),(0,1100),cy=-.45,w=6.4,h=4.5,xt=list(range(9)),yt=[0,250,500,750,1000],xlabel='mes n',ylabel='saldo')
  self.play(FadeIn(g),run_time=.35);d=Dot(p(0,float(bal[0])),color=C,radius=.11);self.add(d)
  for i in range(1,9):
   a=p(i-1,float(bal[i-1]));b=p(i,float(bal[i]))
   self.play(Create(Line(a,b,color=C,stroke_width=4)),d.animate.move_to(b),run_time=.42,rate_func=linear)
   self.add(Dot(b,radius=.065,color=A if i==8 else C))
  self.add(line('Interés antes de descontar pago.',-3.8,30,M),line('Mes 8: saldo cero; última cuota parcial.',-4.55,34,A),footer(f'Última cuota ≈ {float(pmts[-1]):.2f}'.replace('.',','),-5.35,C));self.wait(1.8)
  self.cut(title('Solución cerrada','Antes de ajustar la última cuota'),tag('B₀ = C,    I ≠ 0'))
  flow(self,[('Homogénea','A(1+I)ⁿ'),('Particular','P/I'),('Dato inicial','A = C−P/I'),('Saldo','Bₙ=(C−P/I)(1+I)ⁿ+P/I')],ys=(2.4,.9,-.6,-2.1))
  self.add(line('Con I>0, para extinguir deuda: P>IC',-3.72,33,A),line('Si I=0: Bₙ=C−nP hasta saldar.',-4.6,32,C));self.wait(2.2)
  self.close()
