from manim import *
import math,numpy as np
config.background_color="#071A28";config.frame_width=9;config.frame_height=16
BG="#071A28";C="#35E4DE";A="#FFC66D";W="#F5F8FA";M="#9CB8C6";G="#9DEB75";P="#F687BE";E="#315568";PN="#102B3B"
def t(s,size=36,col=W,w=7.9):
 o=Text(str(s),font="DejaVu Sans",font_size=size,color=col,line_spacing=.9)
 if o.width>w:o.scale_to_fit_width(w)
 return o
def title(a,b):return VGroup(t(a,49),t(b,44,C)).arrange(DOWN,buff=.1).move_to([0,6.2,0])
def block(lines,y=-4.5,size=36,col=W):
 return VGroup(*[t(i,size,col) for i in lines]).arrange(DOWN,buff=.2).move_to([0,y,0])
def box(s,x,y,w=6.8,h=.82,col=C,size=35):
 r=RoundedRectangle(width=w,height=h,corner_radius=.15,stroke_width=2.5,stroke_color=col,fill_color=PN,fill_opacity=1).move_to([x,y,0])
 return VGroup(r,t(s,size,W,w-.25).move_to(r))
def head(s,ep,a,b):
 s.add(t("INTELLECTA",22,M).move_to([-2.9,7.38,0]),t(ep,22,M,w=3.10).move_to([2.6,7.38,0]));h=title(a,b);s.add(h);return h
def clear(s,h,grp,a,b):
 nh=title(a,b);s.play(FadeOut(h),FadeOut(grp),run_time=.20);s.play(FadeIn(nh),run_time=.18);return nh
def wheel(n,y=1.1,r=2.55,start=0):
 c=np.array([0.,y,0.]);p=lambda k:c+r*np.array([math.sin(TAU*(k-start)/n),math.cos(TAU*(k-start)/n),0])
 ns=VGroup(*[VGroup(Circle(radius=.28,stroke_color=E,fill_color=PN,fill_opacity=1).move_to(p(k)),t(k,34 if n<10 else 28).move_to(p(k))) for k in range(start,start+n)])
 return VGroup(Circle(radius=r,color=E,stroke_width=3).move_to(c),ns),p
def labels(s,list_,y=-4.8,size=35,col=W,rt=.45):
 g=block(list_,y,size,col);s.play(FadeIn(g,shift=UP*.15),run_time=rt);return g
def cards(s,strings,y=3.2,step=1.5):
 r=VGroup(*[box(x,0,y-i*step,7.8,.92,[C,A,G,P][i%4],36)for i,x in enumerate(strings)])
 s.play(LaggedStart(*[FadeIn(x,shift=UP*.2)for x in r],lag_ratio=.4),run_time=1.25);return r
class EP124(Scene):
 def construct(self):
  h=head(self,"EP124 • ESTRUCTURAS","¿Cómo pueden 2 y 3","dar cero al multiplicar?")
  q,p=wheel(6);m=Dot(p(2),radius=.15,color=A);self.add(q,m);trails=VGroup()
  for u,v in [(2,4),(4,0)]:
   a=ArcBetweenPoints(p(u),p(v),angle=-TAU/3,color=C,stroke_width=5);self.play(MoveAlongPath(m,a),Create(a),run_time=.58);trails.add(a)
  ans=labels(self,["2 + 2 + 2 ≡ 0 (mod 6)","2·3 ≡ 0; los factores no son cero."],-3.4,39,A);self.wait(.85)
  h=clear(self,h,VGroup(q,m,trails,ans),"Una operación","con reglas")
  rules=[("Semigrupo","Cierre + asociatividad"),("Monoide","+ elemento neutro"),("Grupo","+ inverso de cada elemento"),("Grupo abeliano","+ conmutatividad")]
  rs=VGroup()
  for i,(a,b) in enumerate(rules):
   y=3.6-i*1.53;card=box(a,0,y,7.0,.75,C,38);sub=t(b,31,M).next_to(card,DOWN,buff=.1)
   self.play(FadeIn(card,shift=UP*.3),Write(sub),run_time=.48);rs.add(card,sub)
  ex=labels(self,["N positivos +: semigrupo","N con 0 +: monoide","ℤ con +: grupo abeliano"],-3.9,37);self.wait(1.4)
  h=clear(self,h,VGroup(rs,ex),"Dos operaciones","forman un anillo")
  r=cards(self,["Suma: grupo abeliano","Producto: semigrupo","Distributividad"])
  ex=labels(self,["ℤ₆ tiene unidad 1 y neutro 0.","4 + 4 ≡ 2 (mod 6)","Cada elemento tiene inverso aditivo."],-3.7,37);self.wait(1.7)
  h=clear(self,h,VGroup(r,ex),"¿Cuándo se puede dividir?","Cuerpo frente a anillo")
  r=cards(self,["ℤ₆: 2·3 ≡ 0","ℤ₅: 1·1=1; 2·3≡1","ℤ₅: 4·4≡1"])
  ex=labels(self,["ℤₚ es un cuerpo si p es primo.","Todos los elementos no nulos","tienen inverso multiplicativo."],-3.7,37);self.wait(1.6)
  h=clear(self,h,VGroup(r,ex),"Un grupo multiplicativo","puede recorrer el conjunto")
  seq=[pow(2,k,11) for k in range(11)];q,p=wheel(10,start=1);d=Dot(p(1),color=A,radius=.1)
  self.play(Create(q),FadeIn(d),run_time=.65)
  stat=t("2⁰ ≡ 1 (mod 11)",38,A).move_to([0,-2.5,0]);self.add(stat)
  for i,(u,v) in enumerate(zip(seq,seq[1:]),1):
   ar=Arrow(p(u),p(v),buff=.30,color=C,stroke_width=3,tip_length=.15);exponent=str(i).translate(str.maketrans("0123456789","⁰¹²³⁴⁵⁶⁷⁸⁹"))
   self.play(Create(ar),d.animate.move_to(p(v)),Transform(stat,t(f"2{exponent} ≡ {v} (mod 11)",38,A).move_to(stat)),run_time=.32)
  labels(self,["Orden de 2 = 10 en ℤ₁₁*","2⁵ ≡ 10; 2² ≡ 4","ℤₙ*: unidades, MCD(a,n)=1."],-4.6,35);self.wait(2)
class EP125(Scene):
 def construct(self):
  h=head(self,"EP125 • CONGRUENCIAS","¿Cómo pueden 79 y 3","ser equivalentes?")
  q,p=wheel(4);m=Dot(p(3),color=A,radius=.15);self.add(q,m)
  arc=Arc(radius=2.55,start_angle=-PI,angle=-TAU,arc_center=np.array([0,1.1,0]),color=C,stroke_width=5)
  self.play(Create(arc),MoveAlongPath(m,arc),run_time=1.25)
  a=labels(self,["79 = 19·4 + 3","79 ≡ 3 (mod 4)"],-3.2,42,A);self.wait(.7)
  b=labels(self,["a ≡ b (mod n) ⇔ n | (a−b)","n ≥ 2; no es igualdad en ℤ."],-5.1,35);self.wait(1.25)
  h=clear(self,h,VGroup(q,m,arc,a,b),"Sumar y reducir","en el reloj modular")
  q,p=wheel(7);m=Dot(p(5),color=A,radius=.13);self.add(q,m);trails=VGroup()
  for i in range(4):
   a=ArcBetweenPoints(p((5+i)%7),p((6+i)%7),angle=-TAU/7,color=C,stroke_width=5);trails.add(a);self.play(Create(a),MoveAlongPath(m,a),run_time=.42)
  ans=labels(self,["5 + 4 ≡ 2 (mod 7)","17 ≡ 3 (mod 7)","La congruencia conserva suma y producto."],-4.3,34);self.wait(1)
  h=clear(self,h,VGroup(q,m,trails,ans),"¿Qué número deshace","una multiplicación?")
  q,p=wheel(11);m=Dot(p(0),color=A,radius=.13);self.add(q,m)
  stat=t("8·0 ≡ 0 (mod 11)",39,A).move_to([0,-2.45,0]);self.add(stat)
  for j in range(1,8):
   v=8*j%11;self.play(m.animate.move_to(p(v)),Transform(stat,t(f"8·{j} ≡ {v} (mod 11)",39,A).move_to(stat)),run_time=.33)
  a=labels(self,["8⁻¹ ≡ 7 (mod 11)","Existe ⇔ MCD(a,n)=1.","También 3⁻¹ ≡ 5 (mod 7)."],-4.65,35);self.wait(1.25)
  h=clear(self,h,VGroup(q,m,stat,a),"¿Y si no hay inverso?","8x ≡ 12 (mod 28)")
  r=cards(self,["d=MCD(8,28)=4; 4|12","2x ≡ 3 (mod 7)","2⁻¹ ≡ 4; x ≡ 12 ≡ 5 (mod 7)"],3.4,1.2)
  cells=VGroup(*[box(x,-3.15+(x%7)*1.05,-.50-(x//7)*.76,.86,.62,E,30) for x in range(28)])
  self.play(FadeIn(cells),run_time=.45)
  for x in [5,12,19,26]:self.play(cells[x][0].animate.set_stroke(G,4).set_fill("#244C41",1),run_time=.28)
  a=labels(self,["x = 12 + 7k, k entero","5, 12, 19, 26 módulo 28"],-4.45,36,A);self.wait(1.2)
  h=clear(self,h,VGroup(r,cells,a),"La condición del MCD","decide cuántas soluciones")
  r=cards(self,["ax ≡ b (mod n), d=MCD(a,n)","Si d divide b: d soluciones mod n","Si d no divide b: ninguna"])
  labels(self,["4x ≡ 2 (mod 6): x=2,5","4x ≡ 1 (mod 6): ninguna","5x ≡ 2 (mod 10): ninguna"],-3.8,36);self.wait(2)
class EP126(Scene):
 def construct(self):
  h=head(self,"EP126 • TCR","¿Cuatro restos pueden","recuperar un número?")
  congr=[(5,2),(2,0),(7,-1),(3,2)]
  dots=VGroup(*[Dot([-3.75+(k%21)*.375,3.5-(k//21)*.38,0],radius=.095,color=M)for k in range(210)])
  self.add(dots);current=list(range(210));tag=t("210 candidatos: 0 a 209",36,W).move_to([0,-.65,0]);self.add(tag);chips=VGroup()
  for i,(n,a) in enumerate(congr):
   keep=[k for k in current if k%n==a%n];ch=box(f"x ≡ {a} (mod {n})",(-2 if i%2==0 else 2),-2-(i//2)*1.1,3.75,.85,C,35);chips.add(ch);out=set(current)-set(keep)
   self.play(AnimationGroup(*[dots[k].animate.set_color(BG).set_opacity(.1) for k in out],lag_ratio=.005),AnimationGroup(*[dots[k].animate.set_color(C) for k in keep],lag_ratio=.01),FadeIn(ch),Transform(tag,t(("1 candidato" if len(keep)==1 else f"{len(keep)} candidatos"),36,A).move_to(tag)),run_time=.8);current=keep
  self.play(dots[62].animate.scale(2.1).set_color(G),run_time=.45)
  ans=labels(self,["Solo x = 62","Período común: 210."],-5.05,40,G);self.wait(1.1)
  h=clear(self,h,VGroup(dots,tag,chips,ans),"Teorema chino del resto","¿Cómo se calcula 62?")
  intro=block(["Módulos 5, 2, 7, 3: coprimos dos a dos.","N = 5·2·7·3 = 210"],3.95,34);self.play(FadeIn(intro),run_time=.45)
  columns=["i","aᵢ","nᵢ","Nᵢ","yᵢ","aᵢNᵢyᵢ"];xs=[-3.65,-2.48,-1.35,.02,1.38,2.88]
  tab=VGroup(*[t(s,33,C,1.7).move_to([x,2.25,0])for s,x in zip(columns,xs)]);self.play(FadeIn(tab),run_time=.4)
  rows=[[1,2,5,42,3,252],[2,0,2,105,1,0],[3,-1,7,30,4,-120],[4,2,3,70,1,140]]
  for j,r in enumerate(rows):
   line=VGroup(*[t(x,34,W if i!=5 else A,1.65).move_to([px,1.25-j*.85,0])for i,(x,px)in enumerate(zip(r,xs))]);tab.add(line);self.play(FadeIn(line,shift=RIGHT*.2),run_time=.55)
  ex=labels(self,["Nᵢ = N/nᵢ; Nᵢyᵢ ≡ 1 (mod nᵢ)","Cada Nᵢ anula los demás módulos.","252 + 0 − 120 + 140 = 272"],-3.55,36);self.wait(1.2)
  z=labels(self,["x₀ = 272 mod 210 = 62"],-5.45,42,G);self.wait(1.4)
  h=clear(self,h,VGroup(intro,tab,ex,z),"Comprobar es esencial","62 cumple los cuatro restos")
  rs=cards(self,["62 mod 5 = 2","62 mod 2 = 0","62 mod 7 = 6 ≡ −1","62 mod 3 = 2"],3.1,1.1)
  ex=labels(self,["x ≡ 62 (mod 210)","x = 62 + 210k, k entero","Solución única en [0,209]."],-3.25,37,A);self.wait(1.5)
  h=clear(self,h,VGroup(rs,ex),"¿Y si los módulos","no son coprimos?")
  r=cards(self,["x ≡ 0 (mod 2)","x ≡ 1 (mod 4)"],3.25,1.35)
  a=labels(self,["Uno pide par; el otro impar.","MCD(2,4)=2 no divide 1."],.1,37)
  b=labels(self,["Para dos módulos: existe si","MCD(m,n) | (a−b).","Si existe: única clase módulo mcm."],-3.0,36,A);self.wait(2)
  h=clear(self,h,VGroup(r,a,b),"El mismo método","con dos módulos coprimos")
  labels(self,["x ≡ 2 (mod 3), x ≡ 3 (mod 5)","2·5·2 + 3·3·2 = 38","x ≡ 8 (mod 15)"],1.5,40,C);self.wait(2)
