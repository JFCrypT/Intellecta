"""RSA matemático: exact course parameters and complete residue audit. All scenes silent and pedagogical."""
from manim import *
from math import gcd,lcm
import numpy as np,io
from PIL import Image
import matplotlib
matplotlib.use('Agg')
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
config.background_color="#071A28";config.frame_width=8;config.frame_height=128/9;config.pixel_width=540;config.pixel_height=960;config.frame_rate=24
BG="#071A28";CY="#35E4DE";AM="#FFC66D";WH="#F5FAFF";MUT="#A8BCCB";GRID="#365B6B";RED="#FB8794";BLUE="#83CFFF";FONT="DejaVu Sans"
P,Q,N,E,D,PHI=13,19,247,17,89,216
MSG='CRIPTO';ASCII=list(map(ord,MSG));C=[pow(m,E,N)for m in ASCII];FIX=[m for m in range(N)if pow(m,E,N)==m]
def T(s,n=33,c=WH,w=7.35,b=False):
 t=Text(str(s),font=FONT,font_size=n,color=c,weight=BOLD if b else NORMAL)
 if t.width>w:t.scale_to_fit_width(w)
 return t
def L(s,y,n=33,c=WH,w=7.35,b=False):return T(s,n,c,w,b).move_to([0,y,0])
def F(s,y,c=WH,h=.59,w=7.25,x=0):
 q=io.BytesIO();math_to_image('$'+s+'$',q,prop=FontProperties(size=33),dpi=170,format='png',color=c);q.seek(0);a=np.array(Image.open(q).convert('RGBA'));rgb=np.array(tuple(bytes.fromhex(c[1:])));j=int(np.argmin(rgb));al=np.clip((255-a[:,:,j].astype(float))/(255-rgb[j]),0,1);a[:,:,:3]=rgb;a[:,:,3]=(255*al).astype(np.uint8);im=ImageMobject(a).set_height(h)
 if im.width>w:im.set_width(w)
 return im.move_to([x,y,0])
def heading(a,b):return VGroup(L(a,6.08,44,WH,b=True),L(b,5.25,28,MUT))
def note(lines,y=-5.5,n=31,c=WH):return VGroup(*[T(s,n,c)for s in lines]).arrange(DOWN,buff=.21).move_to([0,y,0])
def card(x,y,w,h,t,sub='',col=CY):
 box=RoundedRectangle(width=w,height=h,corner_radius=.13,stroke_color=col,stroke_width=1.7,fill_color='#102B3D',fill_opacity=.86).move_to([x,y,0])
 label=T(t,31,col,w=w-.22,b=True).move_to([x,y+.14 if sub else y,0])
 return VGroup(box,label,T(sub,22,WH,w=w-.20).move_to([x,y-.25,0])) if sub else VGroup(box,label)
def arr(a,b,c=CY):return Arrow(a,b,buff=.07,color=c,stroke_width=4,max_tip_length_to_length_ratio=.22)
def grid():
 dx=.352;g=VGroup()
 for v in range(N):
  r,c=divmod(v,Q);p=[(c-(Q-1)/2)*dx,2.48+((P-1)/2-r)*dx,0]
  g.add(Square(side_length=dx-.024,fill_color=GRID,fill_opacity=.47,stroke_width=.45,stroke_color=MUT).move_to(p))
 return g
def table(data,cols,top=4.15,dx=1.7,dy=.58):
 h=VGroup(*[T(c,23,MUT,w=dx-.1,b=True).move_to([(j-(len(cols)-1)/2)*dx,top,0])for j,c in enumerate(cols)]);rr=[]
 for i,row in enumerate(data):
  vals=[]
  for j,v in enumerate(row):
   box=RoundedRectangle(width=dx-.07,height=dy-.05,corner_radius=.06,stroke_width=1.2,stroke_color=GRID,fill_opacity=.7,fill_color=BG)
   vals.append(VGroup(box,T(str(v).replace('-','−'),27,WH,w=dx-.16)).move_to([(j-(len(cols)-1)/2)*dx,top-(i+1)*dy,0]))
  rr.append(VGroup(*vals))
 return h,rr
def ee(a,b):
 rows=[(a,1,0,'—'),(b,0,1,'—')]
 while rows[-1][0]:
  r0,x0,y0,_=rows[-2];r1,x1,y1,_=rows[-1];q,r=divmod(r0,r1);rows.append((r,x0-q*x1,y0-q*y1,q))
 return rows
class Base(Scene):
 def begin(self,ep,a,b):
  self.add(T('INTELLECTA',24,CY,b=True).move_to([-2.68,6.77,0]),T(ep+'  •  RSA',22,MUT).move_to([0,6.77,0]).to_edge(RIGHT,buff=.20));self.h=heading(a,b);self.add(self.h);self.note=None;self.form=None
 def title(self,a,b):
  new=heading(a,b);self.play(FadeOut(self.h),run_time=.13);self.play(FadeIn(new),run_time=.22);self.h=new
 def say(self,*lines,y=-5.5,n=31,c=WH):
  t=note(lines,y,n,c)
  if self.note is not None:self.play(FadeOut(self.note),run_time=.13)
  self.play(FadeIn(t),run_time=.28);self.note=t
 def eq(self,s,y=-2.10,c=CY,h=.63):
  n=F(s,y,c,h)
  if self.form is not None:self.play(FadeOut(self.form),run_time=.13)
  self.play(FadeIn(n),run_time=.28);self.form=n
 def math_table(self,rows,cols,top=4.30,dx=1.72,dy=.53):
  h,rr=table(rows,cols,top,dx,dy);self.play(FadeIn(h),run_time=.3)
  for i,r in enumerate(rr):self.play(FadeIn(r),run_time=.27)
  return VGroup(h,*rr),rr
class EP130(Base):
 def construct(self):
  self.begin('EP130','¿Dos primos, dos claves?','RSA · función de Euler e inverso modular')
  g=grid();self.form=F(r'13\times19=247',-1.78,CY,.72);self.note=note(['Dos primos distintos.','Cada casilla representa un residuo de 0 a 246.']);self.add(g,self.form,self.note)
  # Grouped coloring by factors, overlapping zero counted once.
  multiples13=[v for v in range(N)if v%13==0];multiples19=[v for v in range(N)if v%19==0];bad=set(multiples13)|set(multiples19)
  self.play(LaggedStart(*[g[v].animate.set_fill(RED,opacity=.86)for v in multiples13],lag_ratio=.035),run_time=.9)
  self.play(LaggedStart(*[g[v].animate.set_fill(RED,opacity=.86)for v in multiples19 if v not in multiples13],lag_ratio=.035),run_time=.8)
  good=[v for v in range(N)if v not in bad]
  self.play(LaggedStart(*[g[v].animate.set_fill(CY,opacity=.72)for v in good],lag_ratio=.009),run_time=1.45)
  self.title('Contemos los coprimos','Función φ de Euler');self.eq(r'\varphi(247)=(13-1)(19-1)=216',y=-1.78,h=.59)
  leg=VGroup(T('216 coprimos',31,CY,b=True),T('31 no coprimos',31,RED,b=True)).arrange(RIGHT,buff=.5).move_to([0,-.35,0]);self.play(FadeIn(leg),run_time=.32)
  self.say('φ(n) cuenta los residuos coprimos con n.','La fórmula (p−1)(q−1) requiere p,q primos distintos.',n=30);self.wait(1.5)
  self.title('Elegimos el exponente e','Necesita un inverso módulo φ(n)');self.play(FadeOut(VGroup(g,leg)),run_time=.32)
  cond=F(r'1<e<\varphi(n),\quad \mathrm{MCD}(e,\varphi(n))=1',3.4,WH,.63);choose=F(r'e=17,\quad \mathrm{MCD}(17,216)=1',1.9,CY,.65);self.play(FadeIn(cond),run_time=.4);self.play(FadeIn(choose),run_time=.45)
  self.eq(r'ed\equiv1\ (\mathrm{mod}\ 216)',y=-1.78,h=.67);self.say('e y n son públicos.','En claves reales es habitual e=65537.','Pedir coprimalidad garantiza un inverso.');self.wait(1.6)
  self.title('Encontrar d sin probar','Euclides extendido, no división decimal');self.play(FadeOut(Group(cond,choose)),run_time=.24)
  rows=ee(216,17);h,rr=table(rows,['r','coef. de 216','coef. de 17','q usado'],top=4.25,dx=1.77,dy=.55)
  self.play(FadeIn(h),FadeIn(rr[0]),FadeIn(rr[1]),run_time=.42)
  for i in range(2,len(rows)):
   self.play(*[z[0].animate.set_stroke(AM,3)for z in rr[i-2]],*[z[0].animate.set_stroke(CY,3)for z in rr[i-1]],run_time=.25);self.play(FadeIn(rr[i]),run_time=.33);self.play(*[z[0].animate.set_stroke(GRID,1.2)for z in rr[i-2]],*[z[0].animate.set_stroke(GRID,1.2)for z in rr[i-1]],run_time=.14)
  self.play(*[z[0].animate.set_stroke(AM,3.4)for z in rr[-2]],run_time=.4)
  self.eq(r'1=89\cdot17-7\cdot216',y=-1.78,h=.63);self.say('d=89 porque 17·89=7·216+1.','También puede usarse λ(n)=mcm(p−1,q−1).',n=30);self.wait(1.7)
  self.title('Tenemos las dos claves','Pública para cifrar, privada para descifrar');self.play(FadeOut(VGroup(h,*rr)),run_time=.3)
  a=card(-1.85,3.4,3.15,1.14,'PÚBLICA','e=17, n=247',CY);b=card(1.85,3.4,3.15,1.14,'PRIVADA','d=89, n=247',AM);self.play(FadeIn(a),FadeIn(b),run_time=.45)
  fact=F(r'k_{\mathrm{priv}}=(d,p,q)=(89,13,19)',1.65,AM,.65);self.play(FadeIn(fact),run_time=.33);self.eq(r'k_{\mathrm{pub}}=(17,247)',y=-1.78,h=.67)
  self.say('p,q,d deben permanecer secretos en un uso real.','Estos primos son deliberadamente inseguros.','RSA real usa generación y codificación estandarizadas.',n=30);self.wait(2.7)
class EP131(Base):
 def message_grid(self,decrypt=False):
  tops=C if decrypt else ASCII;bottom=ASCII if decrypt else C
  xs=np.linspace(-3.1,3.1,6);g=VGroup()
  for x,ch,a,b in zip(xs,MSG,tops,bottom):
   t=card(x,3.0,.95,.72,str(a),col=AM if decrypt else CY);bo=card(x,.8,.95,.72,str(b),col=CY if decrypt else AM)
   letter=T(ch,32,WH,b=True).move_to([x,4.03 if not decrypt else -.17,0])
   ar=arr(t.get_bottom(),bo.get_top(),CY);g.add(t,bo,letter,ar);self.play(FadeIn(t),run_time=.16);self.play(GrowArrow(ar),FadeIn(bo),FadeIn(letter),run_time=.23)
  return g
 def powers(self,b,e):
  vals=[];i=1
  while i<=e:vals.append((i,pow(b,i,N),'sí' if i&e else '—'));i*=2
  h,rr=table([(str(b)+str(i).translate(str.maketrans('0123456789','⁰¹²³⁴⁵⁶⁷⁸⁹')),r,s)for i,r,s in vals],['potencia','resto mod 247','se usa'],top=4.35,dx=2.22,dy=.60)
  self.play(FadeIn(h),run_time=.30)
  selected=[]
  for r,(k,rval,sel) in zip(rr,vals):
   self.play(FadeIn(r),run_time=.27)
   if sel=='sí':
    self.play(*[x[0].animate.set_stroke(AM,width=3)for x in r],run_time=.22);selected.append(rval)
  self.play(*[rr[i][1][1].animate.set_color(AM)for i,(_,_,sel)in enumerate(vals)if sel=='sí'],run_time=.28)
  return VGroup(h,*rr),selected
 def construct(self):
  self.begin('EP131','¿Cómo vuelve 97 a ser 67?','RSA · cifrado y descifrado de juguete')
  self.form=F(r'67^{17}\ \mathrm{mod}\ 247=97',-2.10,CY,.68);self.note=note(['La letra C en ASCII es 67.','La operación es reversible con el exponente privado.'])
  c1=card(-2,3.4,2.7,1.2,'C','67 (ASCII)',CY);c2=card(2,3.4,2.7,1.2,'97','criptograma',AM);ar=arr(c1.get_right(),c2.get_left(),CY);self.add(c1,c2,self.form,self.note);self.play(GrowArrow(ar),run_time=.7)
  back=card(0,1.15,3.0,1.12,'C · 67','descifrar con d=89',CY);down=arr(c2.get_bottom(),back.get_top(),AM);self.play(GrowArrow(down),FadeIn(back),run_time=.7);self.wait(.75)
  self.title('Mensaje como enteros','CRIPTO · ejemplo exacto ASCII');self.play(FadeOut(VGroup(c1,c2,ar,back,down)),run_time=.30)
  self.eq(r'0\leq m<n,\qquad c=m^e\ \mathrm{mod}\ n',h=.60);mgrid=self.message_grid()
  self.say('Cada letra es menor que n=247.','e=17. Esta operación determinista, sin padding,','NO constituye cifrado seguro.',n=30);self.wait(1.5)
  self.title('No hace falta una potencia gigante','Cuadrados sucesivos y reducción modular');self.play(FadeOut(mgrid),run_time=.3)
  self.eq(r'17=16+1',h=.67);g,sel=self.powers(67,17);self.eq(r'42\cdot67\equiv97\ (\mathrm{mod}\ 247)',h=.62);self.say('67²→43, 67⁴→120, 67⁸→74, 67¹⁶→42.','Se seleccionan las potencias 16 y 1.',n=30);self.wait(1.4)
  self.title('Descifrar: cuadrados otra vez','97 elevado a 89');self.play(FadeOut(g),run_time=.3)
  self.eq(r'89=64+16+8+1',h=.60);g,sel=self.powers(97,89);self.eq(r'74\cdot100\cdot237\cdot97\equiv67\ (\mathrm{mod}\ 247)',h=.58)
  self.say('Se seleccionan 64,16,8 y 1.','El residuo final 67 recupera la C.',n=31);self.wait(1.3)
  self.title('Recuperemos toda la palabra','c elevado a d, módulo n');self.play(FadeOut(g),run_time=.3)
  self.eq(r'm=c^d\ \mathrm{mod}\ n',h=.67);mgrid=self.message_grid(True)
  self.say('97, 244, 177, 214, 145, 222 → CRIPTO.','Los seis caracteres vuelven exactamente.',n=30);self.wait(1.2)
  self.title('¿Y si m no es coprimo?','Correctitud para los 247 residuos');self.play(FadeOut(mgrid),run_time=.3)
  p=card(-1.9,3.35,3.1,1.2,'MÓDULO 13','primo p',CY);q=card(1.9,3.35,3.1,1.2,'MÓDULO 19','primo q',AM);self.play(FadeIn(p),FadeIn(q),run_time=.4)
  a=F(r'm^{ed}\equiv m\ (\mathrm{mod}\ 13)',1.8,CY,.51,w=3.40,x=-1.9);b=F(r'm^{ed}\equiv m\ (\mathrm{mod}\ 19)',1.8,AM,.51,w=3.40,x=1.9);self.play(FadeIn(a),FadeIn(b),run_time=.45)
  out=card(0,.45,4.1,.88,'CRT','único residuo módulo 247',CY);self.play(GrowArrow(arr([ -1.9,1.39,0],out.get_top(),CY)),GrowArrow(arr([1.9,1.39,0],out.get_top(),AM)),FadeIn(out),run_time=.6)
  self.eq(r'ed=1+7\varphi(n),\quad(m^e)^d\equiv m\ (\mathrm{mod}\ n)',h=.60)
  self.say('Euler para unidades; en cada primo,','Fermat si m≠0, trivial si m=0. CRT une ambos.','Verificados los 247 residuos, incluso no coprimos.',n=30);self.wait(2.8)
class EP132(Base):
 def construct(self):
  self.begin('EP132','¿RSA devuelve algunos mensajes?','Puntos fijos del RSA elemental')
  g=grid();self.form=F(r'm^{17}\equiv m\ (\mathrm{mod}\ 247)',-1.78,CY,.62);self.note=note(['Algunos residuos quedan iguales al cifrarlos.','Son entradas válidas, no errores.']);self.add(g,self.form,self.note)
  for v in [0,1,246]:
   self.play(g[v].animate.set_fill(AM,opacity=.95),run_time=.35);self.play(Indicate(g[v],color=WH,scale_factor=1.13),run_time=.29)
  self.say('0, 1 y n−1 (si e es impar) son puntos fijos.','Pero hay más.',n=32);self.wait(.6)
  self.title('Quince, no solo tres','Enumeración de 0 a 246');self.play(LaggedStart(*[g[v].animate.set_fill(AM,opacity=.92)for v in FIX if v not in (0,1,246)],lag_ratio=.09),run_time=1.6)
  self.eq(r'|\{m:m^{17}\equiv m\}|=15',y=-1.78,h=.65)
  self.say('El tablero identifica exactamente 15 puntos fijos.','Los otros 232 residuos sí cambian.',n=31);self.wait(1.6)
  self.title('¿Por qué son quince?','Contemos por módulo primo y CRT');self.play(FadeOut(g),run_time=.3)
  u=[0,1,5,8,12];v=[0,1,18]
  data=[[x]+[next(m for m in range(N)if m%13==x and m%19==y)for y in v]for x in u];h,rr=table(data,['r mod 13','mod19 = 0','mod19 = 1','mod19 =18'],top=4.35,dx=1.75,dy=.64);self.play(FadeIn(h),run_time=.3)
  for row in rr:self.play(FadeIn(row),run_time=.4)
  self.play(LaggedStart(*[cell[0].animate.set_stroke(AM,width=2.8)for row in rr for cell in row[1:]],lag_ratio=.06),run_time=1.2)
  self.eq(r'(1+\mathrm{MCD}(16,12))(1+\mathrm{MCD}(16,18))=15',y=-1.78,h=.55)
  self.say('No cero módulo primo: x¹⁶=1.','5 opciones módulo 13; 3 módulo 19.','Cada par da un único residuo por CRT.',n=31);self.wait(1.8)
  self.title('No son números prohibidos','RSAEP es una primitiva, no un esquema seguro');self.play(FadeOut(VGroup(h,*rr)),run_time=.3)
  x=card(-2,3.4,2.6,1.10,'m=67','entrada 1',CY);y=card(-2,1.65,2.6,1.10,'m=67','entrada 2',CY);a=card(2,3.4,2.6,1.10,'c=97','misma salida',AM);b=card(2,1.65,2.6,1.10,'c=97','misma salida',AM)
  self.play(FadeIn(x),FadeIn(y),run_time=.4);aa=arr(x.get_right(),a.get_left());bb=arr(y.get_right(),b.get_left());self.play(GrowArrow(aa),FadeIn(a),GrowArrow(bb),FadeIn(b),run_time=.65)
  self.eq(r'\mathrm{RSAEP}:\quad c=m^e\ \mathrm{mod}\ n',y=-1.78,h=.62)
  self.say('Determinista: el mismo m produce el mismo c.','Factorizar n permite hallar d. No se afirma','equivalencia general entre invertir RSA y factorizar.',n=30);self.wait(1.65)
  self.title('RSA en la práctica','RSAES-OAEP · codificación aleatorizada');self.play(FadeOut(VGroup(x,y,a,b,aa,bb)),run_time=.3)
  msg=card(-2.05,4.0,3.15,.88,'Mensaje M',col=CY);seed=card(2.05,4.0,3.15,.88,'Semilla aleatoria',col=AM);enc=card(0,2.55,4.3,.94,'EME-OAEP',col=CY);rep=card(0,1.12,4.3,.94,'Representante m',col=CY);out=card(0,-.24,4.3,.94,'RSAEP → c',col=AM)
  self.play(FadeIn(msg),FadeIn(seed),run_time=.35)
  self.play(GrowArrow(arr(msg.get_bottom(),enc.get_top(),CY)),GrowArrow(arr(seed.get_bottom(),enc.get_top(),AM)),FadeIn(enc),run_time=.6)
  self.play(GrowArrow(arr(enc.get_bottom(),rep.get_top())),FadeIn(rep),run_time=.52);self.play(GrowArrow(arr(rep.get_bottom(),out.get_top())),FadeIn(out),run_time=.52)
  self.eq(r'\mathrm{RSAES-OAEP}:\quad\mathrm{EME-OAEP}\to\mathrm{RSAEP}',y=-1.78,h=.54)
  self.say('La semilla aleatoria cambia el representante.','El ejemplo n=247 es demasiado pequeño para OAEP.','Usá bibliotecas y estándares. PSS es para firma.',n=30);self.wait(2.7)
