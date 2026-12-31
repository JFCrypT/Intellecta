"""MD08: exact dynamic lattice and extended Euclid; course examples plus approved v1.1 examples."""
from manim import *
import numpy as np,io
from PIL import Image
import matplotlib
matplotlib.use('Agg')
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
config.background_color="#071A28";config.frame_width=8;config.frame_height=128/9
config.pixel_width=540;config.pixel_height=960;config.frame_rate=24
BG="#071A28";CY="#35E4DE";AM="#FFC66D";WH="#F5FAFF";MUT="#A8BCCB";GRID="#365B6B";RED="#FB8794";FONT='DejaVu Sans'
def T(s,n=33,c=WH,w=7.35,b=False):
 t=Text(str(s),font=FONT,font_size=n,color=c,weight=BOLD if b else NORMAL)
 if t.width>w:t.scale_to_fit_width(w)
 return t
def L(s,y,n=33,c=WH,w=7.35,b=False):return T(s,n,c,w,b).move_to([0,y,0])
def F(s,y,c=WH,h=.59,w=7.25):
 q=io.BytesIO();math_to_image('$'+s+'$',q,prop=FontProperties(size=33),dpi=170,format='png',color=c);q.seek(0);a=np.array(Image.open(q).convert('RGBA'));rgb=np.array(tuple(bytes.fromhex(c[1:])));j=int(np.argmin(rgb));alpha=np.clip((255-a[:,:,j].astype(float))/(255-rgb[j]),0,1);a[:,:,:3]=rgb;a[:,:,3]=(255*alpha).astype(np.uint8);im=ImageMobject(a).set_height(h)
 if im.width>w:im.set_width(w)
 return im.move_to([0,y,0])
def heading(a,b):return VGroup(L(a,6.08,44,WH,b=True),L(b,5.25,28,MUT))
def note(lines,y=-5.5,n=31,c=WH):return VGroup(*[T(s,n,c)for s in lines]).arrange(DOWN,buff=.21).move_to([0,y,0])
def num(x):return str(x).replace('-','−')
def lattice(a,b,c,xmin,xmax,ymin,ymax,xt=1,yt=1):
 ax=Axes(x_range=[xmin,xmax,xt],y_range=[ymin,ymax,yt],x_length=6.45,y_length=5.25,axis_config={'include_numbers':False,'include_ticks':False,'color':MUT,'stroke_width':2.2},tips=False).move_to([.20,2.2,0])
 display=VGroup(ax)
 for x in range(xmin,xmax+1,xt):
  display.add(Line(ax.c2p(x,ymin),ax.c2p(x,ymax),color=GRID,stroke_width=.8,stroke_opacity=.52));display.add(T(num(x),20,MUT,w=.55).move_to(ax.c2p(x,ymin)+DOWN*.25))
 for y in range(ymin,ymax+1,yt):
  display.add(Line(ax.c2p(xmin,y),ax.c2p(xmax,y),color=GRID,stroke_width=.8,stroke_opacity=.52));display.add(T(num(y),20,MUT,w=.55).move_to(ax.c2p(xmin,y)+LEFT*.34))
 display.add(T('x',22,MUT).move_to(ax.get_bottom()+DOWN*.51));display.add(T('y',22,MUT).move_to(ax.c2p(xmin,ymax)+RIGHT*.27+DOWN*.18))
 dots=VGroup(*[Dot(ax.c2p(x,y),radius=.026,color=MUT,fill_opacity=.45)for x in range(xmin,xmax+1)for y in range(ymin,ymax+1)])
 pts=[(x,(c-a*x)/b)for x in(xmin,xmax)]+[((c-b*y)/a,y)for y in(ymin,ymax)]
 pts=[p for p in pts if xmin-1e-9<=p[0]<=xmax+1e-9 and ymin-1e-9<=p[1]<=ymax+1e-9]
 start,end=max(((u,v)for u in pts for v in pts),key=lambda uv:np.linalg.norm(np.array(uv[0])-uv[1]))
 ln=Line(ax.c2p(*start),ax.c2p(*end),color=CY,stroke_width=4.3).set_z_index(1)
 sol=[(x,y)for x in range(xmin,xmax+1)for y in range(ymin,ymax+1) if a*x+b*y==c]
 return ax,VGroup(display,dots,ln),ln,sol
def marks(ax,points,c=AM):
 m=VGroup()
 for x,y in points:
  d=Dot(ax.c2p(x,y),radius=.105,color=c).set_z_index(5);m.add(d)
  label=T(f'({num(x)}, {num(y)})',21,c,w=1.6).move_to(d.get_center()+UP*.30+(RIGHT*.36 if x<ax.x_range[1]-1 else LEFT*.38)).set_z_index(7)
  m.add(VGroup(BackgroundRectangle(label,color=BG,fill_opacity=.86,buff=.04).set_z_index(6),label))
 return m
def euclid(a,b):
 rows=[(a,1,0,'—'),(b,0,1,'—')]
 while rows[-1][0]:
  r0,x0,y0,_=rows[-2];r1,x1,y1,_=rows[-1];q,r=divmod(r0,r1);rows.append((r,x0-q*x1,y0-q*y1,q))
 return rows
def table(rows):
 cols=['resto r','coef. x','coef. y','q usado'];dx=1.78;top=4.35;dy=.64
 header=VGroup(*[T(v,24,MUT,w=1.62,b=True).move_to([(j-1.5)*dx,top,0])for j,v in enumerate(cols)])
 result=[]
 for i,row in enumerate(rows):
  vals=[]
  for j,val in enumerate(row):
   box=RoundedRectangle(width=dx-.08,height=dy-.06,corner_radius=.07,stroke_width=1.5,stroke_color=GRID,fill_color=BG,fill_opacity=.7)
   vals.append(VGroup(box,T(num(val),27,WH,w=1.5)).move_to([(j-1.5)*dx,top-(i+1)*dy,0]))
  result.append(VGroup(*vals))
 return header,result
class Base(Scene):
 def begin(self,ep,a,b):
  self.add(T('INTELLECTA',24,CY,b=True).move_to([-2.68,6.77,0]),T(ep+'  •  DISCRETA',21,MUT).move_to([0,6.77,0]).to_edge(RIGHT,buff=.20));self.h=heading(a,b);self.add(self.h);self.note=None;self.form=None
 def title(self,a,b):
  new=heading(a,b);self.play(FadeOut(self.h),run_time=.13);self.play(FadeIn(new),run_time=.22);self.h=new
 def say(self,*lines,y=-5.5,n=31,c=WH):
  t=note(lines,y,n,c)
  if self.note is not None:self.play(FadeOut(self.note),run_time=.13)
  self.play(FadeIn(t),run_time=.28);self.note=t
 def eq(self,s,y=-2.07,c=CY,h=.63):
  t=F(s,y,c,h)
  if self.form is not None:self.play(FadeOut(self.form),run_time=.13)
  self.play(FadeIn(t),run_time=.28);self.form=t
 def reveal(self,ax,pts,col=AM,dt=.48):
  g=VGroup()
  for p in pts:
   m=marks(ax,[p],col);g.add(m);self.play(GrowFromCenter(m[0]),FadeIn(m[1]),run_time=dt)
  return g
 def scan(self,ln):
  d=Dot(ln.get_start(),color=WH,radius=.09).set_z_index(9);self.add(d);self.play(MoveAlongPath(d,ln.copy()),run_time=1.25,rate_func=linear);self.remove(d)
class EP121(Base):
 def construct(self):
  self.begin('EP121','¿Qué puntos son enteros?','Ecuaciones diofánticas lineales')
  ax,g,ln,sol=lattice(2,3,6,-5,5,-3,5);self.form=F(r'2x+3y=6',-2.07,CY,.67);self.note=note(['La recta tiene infinitos puntos reales.','Buscamos coordenadas enteras.']);self.add(g,self.form,self.note);self.scan(ln)
  m=self.reveal(ax,sol,AM,.44);self.say('Sí existen: (0,2) y (3,0), por ejemplo.','MCD(2,3)=1 y 1 divide a 6.');self.wait(1.2)
  self.title('Otro ejemplo','2x − 5y = 1');self.play(FadeOut(VGroup(g,m)),run_time=.26)
  ax,g,ln,sol=lattice(2,-5,1,-5,15,-3,7,5,2);self.play(FadeIn(g),run_time=.38);self.eq(r'2x-5y=1');m=self.reveal(ax,sol,AM,.48)
  self.say('Soluciones: (−2,−1), (3,1), (13,5).','También aparece (8,3). Todas son enteras.',n=30);self.wait(1.35)
  self.title('¿Y si no toca la retícula?','Mismo plano, cero soluciones enteras');self.play(FadeOut(VGroup(g,m)),run_time=.30)
  ax,g,ln,sol=lattice(4,6,5,-5,5,-3,5);assert not sol;self.play(FadeIn(g),run_time=.34);self.eq(r'4x+6y=5',c=AM);self.scan(ln)
  self.say('MCD(4,6)=2; 2 no divide a 5.','El lado izquierdo siempre es par.','La recta existe, pero no hay puntos enteros.');self.wait(1.5)
  self.title('El MCD resuelve la duda','Dos casos, distinta resolubilidad');self.play(FadeOut(g),run_time=.30)
  examples=VGroup()
  for y,expr,ver,c in [(3.50,'6x − 9y = 8','MCD(6,9)=3  ·  3 ∤ 8',RED),(1.55,'6x − 9y = −30','MCD(6,9)=3  ·  3 | −30',CY)]:
   card=VGroup(RoundedRectangle(width=7,height=1.55,corner_radius=.16,stroke_color=c,stroke_width=2,fill_color='#102B3D',fill_opacity=.7).move_to([0,y,0]),L(expr,y+.28,41,c,b=True),L(ver,y-.38,29,WH));examples.add(card);self.play(FadeIn(card),run_time=.45)
  self.eq(r'6x-9y=-30\Longleftrightarrow2x-3y=-10',h=.58);self.say('Dividir a, b y c por un divisor común','conserva todas las soluciones. Por ejemplo (10,10).',n=30);self.wait(1.6)
  self.title('La condición exacta','Necesaria y suficiente');self.play(FadeOut(examples),run_time=.3)
  f1=F(r'ax+by=c,\quad x,y\in\mathbb{Z}',3.45,WH,.62);f2=F(r'd=\mathrm{MCD}(a,b)>0',2.02,CY,.69);f3=F(r'\exists\,(x,y)\ \Longleftrightarrow\ d\mid c',.58,AM,.72)
  for x in(f1,f2,f3):self.play(FadeIn(x),run_time=.35)
  self.eq(r'au+bv=d\ \Rightarrow\ a(ku)+b(kv)=c',h=.59);self.say('a,b,c enteros; a,b no ambos cero.','Si c=kd, Bézout proporciona u,v enteros.','Multiplicar por k construye una solución.',n=30);self.wait(1.8)
  self.title('Sin ensayo y error','Ejemplo que continúa en Euclides extendido');self.play(FadeOut(Group(f1,f2,f3)),run_time=.25)
  v=F(r'84x+60y=12',3.4,WH,.74);q=F(r'd=12,\quad12\mid12',1.8,CY,.68);r=F(r'84(-2)+60(3)=12',.3,AM,.70)
  self.play(FadeIn(v),FadeIn(q),run_time=.55);self.play(FadeIn(r),run_time=.5);self.eq(r'(x_0,y_0)=(-2,3)',h=.57);self.say('Ya sabemos que existe.','El siguiente paso es encontrar los coeficientes','de forma sistemática.');self.wait(2.9)
class EP122(Base):
 def show_table(self,a,b):
  rows=euclid(a,b);h,rr=table(rows);self.play(FadeIn(h),FadeIn(rr[0]),FadeIn(rr[1]),run_time=.5);eq=None
  for i in range(2,len(rows)):
   r,x,y,q=rows[i]
   if eq:self.play(FadeOut(eq),run_time=.12)
   eq=L(f'{rows[i-2][0]} = {q}·{rows[i-1][0]} + {r}',-1.05,32,AM,b=True)
   self.play(*[z[0].animate.set_stroke(AM,width=3)for z in rr[i-2]],*[z[0].animate.set_stroke(CY,width=3)for z in rr[i-1]],FadeIn(eq),run_time=.38);self.play(FadeIn(rr[i]),run_time=.4)
   self.play(*[z[0].animate.set_stroke(GRID,width=1.5)for z in rr[i-2]],*[z[0].animate.set_stroke(GRID,width=1.5)for z in rr[i-1]],run_time=.17)
  self.play(*[z[0].animate.set_stroke(AM,width=3.5)for z in rr[-2]],run_time=.35);self.wait(.5);return VGroup(h,*rr,eq)
 def construct(self):
  self.begin('EP122','¿De dónde salen −2 y 3?','Euclides extendido e identidad de Bézout')
  self.form=F(r'84(-2)+60(3)=12',-2.07,CY,.70);self.note=note(['El máximo común divisor se escribe','como combinación lineal entera.'])
  initial=VGroup(L('84 y 60',3.85,44,WH,b=True),L('MCD = 12',2.4,51,CY,b=True))
  bar1=Rectangle(width=6.3,height=.45,stroke_width=0,fill_color=CY,fill_opacity=1).move_to([0,1.05,0]);bar2=Rectangle(width=4.5,height=.45,stroke_width=0,fill_color=AM,fill_opacity=1).move_to([-.9,.38,0])
  barslab=VGroup(T('84',25,BG,b=True).move_to(bar1.get_center()),T('60',25,BG,b=True).move_to(bar2.get_center()));self.add(initial,bar1,bar2,barslab,self.form,self.note)
  cut=Rectangle(width=1.8,height=.45,stroke_width=0,fill_color=MUT,fill_opacity=1).move_to([2.25,1.05,0]);self.play(FadeIn(cut),run_time=.45);rem=L('84 − 60 = 24',-.34,33,AM);self.play(FadeIn(rem),run_time=.3);self.wait(.8)
  self.title('Las divisiones sucesivas','Cociente entero y resto');self.play(FadeOut(VGroup(initial,bar1,bar2,barslab,cut,rem)),run_time=.3)
  self.eq(r'r_i=ax_i+by_i',h=.65);self.say('Inicializar (r,x,y)=(84,1,0) y (60,0,1).','En cada fila: anterior menos q·última.');tm=self.show_table(84,60)
  self.eq(r'12=84(-2)+60(3)',h=.67);self.say('Último resto no nulo: 12.','Los coeficientes son (−2,3), no únicos.');self.wait(1.1)
  self.title('Retrosustitución','Despejá los restos y reemplazá');self.play(FadeOut(tm),run_time=.3)
  a=F(r'12=60-2\cdot24',3.65,WH,.65);b=F(r'24=84-60',2.5,AM,.65);c=F(r'12=60-2(84-60)',1.35,CY,.65);f=F(r'12=-2\cdot84+3\cdot60',.10,AM,.65)
  self.play(FadeIn(a),FadeIn(b),run_time=.55);self.play(FadeIn(c),run_time=.55);self.play(FadeIn(f),run_time=.55);self.say('Comprobación: −168 + 180 = 12.','Se obtienen los mismos coeficientes que por tabla.',n=30);self.wait(1.35)
  self.title('Probemos números mayores','1820x + 231y = 7');self.play(FadeOut(Group(a,b,c,f)),run_time=.30)
  self.eq(r'r_i=1820x_i+231y_i',h=.60);self.say('Las divisiones usan q = cociente entero.','Los restos son menores que el divisor.',n=30);tm=self.show_table(1820,231)
  self.eq(r'7=8\cdot1820-63\cdot231',h=.64);self.say('MCD=7 y (x,y)=(8,−63).','En cada fila se conserva la identidad.');self.wait(1.7)
  self.title('Retrosustitución','1820x + 231y = 7');self.play(FadeOut(tm),run_time=.3)
  c1=F(r'203=1820-7\cdot231',3.4,WH,.59);c2=F(r'28=231-203',2.2,WH,.59);c3=F(r'7=203-7\cdot28',1.0,AM,.59)
  for c in(c1,c2,c3):self.play(FadeIn(c),run_time=.3)
  self.say('Reemplazando 28 y 203 se llega a','7=8·1820−63·231, exacto.');self.wait(1.2);self.play(FadeOut(Group(c1,c2,c3)),run_time=.25)
  self.title('¿Si cambia el lado derecho?','Escalar los coeficientes por c/d')
  f0=F(r'84(-2)+60(3)=12',3.50,WH,.61);f1=F(r'3[84(-2)+60(3)]=36',2.05,CY,.66);f2=F(r'84(-6)+60(9)=36',.55,AM,.67)
  for f in(f0,f1,f2):self.play(FadeIn(f),run_time=.4)
  self.eq(r'x_0=(c/d)u_0,\quad y_0=(c/d)v_0',h=.59);self.say('Otro caso: 5400u+97v=1.','Bézout: (3,−167). Para c=2,','la solución particular es (6,−334).');self.wait(2)
  self.title('Una solución no es la única','El MCD certifica y los coeficientes construyen');self.say('SageMath: d, x, y = xgcd(a,b).','El escalado genera una solución particular.','En el próximo video obtenemos la familia completa.',n=30);self.wait(2.6)
class EP123(Base):
 def construct(self):
  self.begin('EP123','¿Una solución genera infinitas?','Familia de soluciones enteras')
  ax,g,ln,sol=lattice(84,60,12,-8,5,-5,11,2,2);self.form=F(r'84x+60y=12',-2.07,CY,.65);self.note=note(['Una solución particular: (−2,3).','¿Cómo generar todas las demás?']);self.add(g,self.form,self.note)
  m=marks(ax,[(-2,3)],AM);self.add(m);more=VGroup()
  for a,b in [((-2,3),(3,-4)),((-2,3),(-7,10))]:
   ar=Arrow(ax.c2p(*a),ax.c2p(*b),buff=.12,color=AM,stroke_width=5,max_tip_length_to_length_ratio=.10).set_z_index(3);marker=Dot(ax.c2p(*a),radius=.10,color=WH).set_z_index(9);self.add(marker);self.play(GrowArrow(ar),marker.animate.move_to(ax.c2p(*b)),run_time=1.0,rate_func=linear);self.remove(marker);d=marks(ax,[b],AM);self.play(FadeIn(d),run_time=.3);more.add(ar,d)
  self.say('Para k=1: (3,−4); k=−1: (−7,10).','Desplazamiento (+5,−7) para avanzar un paso.');self.wait(.9)
  self.title('El secreto: el vector mínimo','Conserva exactamente la ecuación');self.eq(r'x=-2+5k,\quad y=3-7k',h=.67);self.say('84·5−60·7=0. Los cambios se cancelan.','k es cualquier entero.',n=32);self.wait(1.4)
  self.title('Todas las soluciones','No solo algunas');self.eq(r'x=x_0+\frac{b}{d} k,\quad y=y_0-\frac{a}{d} k',h=.77);self.say('d=MCD(a,b)>0 y d divide a c.','a,b no ambos cero.','Cada k entero produce una solución,','y todas se obtienen así.',n=30);self.wait(1.6)
  self.title('Cambiemos el signo','−2x + 5y = 11');self.play(FadeOut(VGroup(g,m,more)),run_time=.28)
  ax,g,ln,sol=lattice(-2,5,11,10,32,5,16,5,2);self.play(FadeIn(g),run_time=.35);m=self.reveal(ax,sol,AM,.46);self.eq(r'x=22+5k,\quad y=11+2k',h=.66);self.say('Particular (22,11), d=1.','Ahora el paso es (+5,+2), porque a=−2.','Se conserva −2·5+5·2=0.',n=30);self.wait(1.6)
  self.title('Presupuesto y cantidades','15x + 10y = 65');self.play(FadeOut(VGroup(g,m)),run_time=.28)
  ax,g,ln,sol=lattice(3,2,13,-2,6,-3,9,1,2);self.play(FadeIn(g),run_time=.35);self.eq(r'15x+10y=65\Longleftrightarrow3x+2y=13',h=.59);self.say('Un paquete cuesta 15; otro cuesta 10.','La compra usa cantidades enteras no negativas.')
  m=VGroup()
  for p in sol:
   d=marks(ax,[p],CY if p[0]>=0 and p[1]>=0 else RED);m.add(d);self.play(FadeIn(d),run_time=.42)
  self.wait(.7);self.title('El contexto filtra soluciones','Solo x≥0, y≥0')
  p1=ax.c2p(0,0);p2=ax.c2p(6,9);mask=Rectangle(width=p2[0]-p1[0],height=p2[1]-p1[1],stroke_color=CY,stroke_width=2,fill_color=CY,fill_opacity=.10).move_to((p1+p2)/2).set_z_index(0);self.play(FadeIn(mask),run_time=.5)
  self.eq(r'x=1+2k,\quad y=5-3k',h=.62);self.say('x≥0 y y≥0 implican k=0 o k=1.','Las únicas soluciones físicas: (1,5) y (3,2).');self.wait(1.2)
  self.title('Dos compras exactas','La matemática también depende del dominio');self.play(FadeOut(VGroup(g,m,mask)),run_time=.3)
  def packages(x,y,top):
   a=VGroup(*[RoundedRectangle(width=.62,height=.63,corner_radius=.08,fill_color=CY,fill_opacity=.85,stroke_color=CY) for _ in range(x)]).arrange(RIGHT,buff=.10)
   b=VGroup(*[RoundedRectangle(width=.62,height=.63,corner_radius=.08,fill_color=AM,fill_opacity=.85,stroke_color=AM) for _ in range(y)]).arrange(RIGHT,buff=.10)
   group=VGroup(a,b).arrange(RIGHT,buff=.28).move_to([0,top,0]);legend=L(f'{x} × 15 + {y} × 10 = 65',top-.72,34,WH,b=True);self.play(LaggedStart(*[GrowFromCenter(p)for p in list(a)+list(b)],lag_ratio=.12),FadeIn(legend),run_time=.9)
  packages(1,5,3.45);packages(3,2,1.3);self.eq(r'(x,y)=(1,5)\ \mathrm{o}\ (3,2)',h=.66);self.say('15 + 50 = 65; 45 + 20 = 65.','Los otros pares enteros quedan fuera del dominio.');self.wait(3)
