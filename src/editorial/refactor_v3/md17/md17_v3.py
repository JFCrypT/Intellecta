"""RSA matemático: exact course parameters and complete residue audit. All scenes silent and pedagogical."""
from manim import *
from math import gcd,lcm
import numpy as np,io
from pathlib import Path
from PIL import Image
import matplotlib
matplotlib.use('Agg')
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
config.background_color="#071A28";config.frame_width=8;config.frame_height=128/9;config.pixel_width=540;config.pixel_height=960;config.frame_rate=24
BG="#071A28";CY="#35E4DE";AM="#FFC66D";WH="#F5FAFF";MUT="#A8BCCB";GRID="#365B6B";RED="#FB8794";BLUE="#83CFFF";FONT="DejaVu Sans"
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
class Base(Scene):
 def begin(self,ep,a,b):
  self.add(T('INTELLECTA',24,CY,b=True).move_to([-2.68,6.77,0]),T(ep+'  •  DISCRETA',22,MUT).move_to([0,6.77,0]).to_edge(RIGHT,buff=.20));self.h=heading(a,b);self.add(self.h);self.body=None
 def change(self,a,b):
  h=heading(a,b)
  if self.body:self.play(FadeOut(self.body),FadeOut(self.h),run_time=.22)
  else:self.play(FadeOut(self.h),run_time=.16)
  self.h=h;self.play(FadeIn(h),run_time=.22);self.body=None
 def show(self,*mobs,rt=.45):
  self.play(*[FadeIn(m) for m in mobs],run_time=rt);self.addgroup(*mobs)
 def addgroup(self,*mobs):
  if self.body is None:self.body=Group(*mobs)
  else:self.body.add(*mobs)
 def note(self,*s,y=-5.5,n=29,c=WH):return note(s,y,n,c)
def tile(c,x,y,col=CY,s=.61):return card(x,y,s,s,c,col=col)
def tiles(word,y=0,cols=None,side=.64):
 return VGroup(*[tile(c,(i-(len(word)-1)/2)*(side+.08),y,cols[i] if cols else CY,side)for i,c in enumerate(word or 'ε')])
def binarytree():
 levels=[];edges=[]
 for k in range(4):
  if k==0:ws=['ε']
  else:ws=[format(i,f'0{k}b').replace('0','a').replace('1','b') for i in range(2**k)]
  xs=np.linspace(-3.15,3.15,len(ws)) if k else [0]
  lv=VGroup(*[card(float(x),4.0-1.4*k,.75 if k==3 else 1.17,.60,w,col=CY if k%2==0 else AM)for x,w in zip(xs,ws)])
  if k:edges.append(VGroup(*[Line(levels[-1][i//2].get_bottom(),ch.get_top(),color=GRID,stroke_width=2.5)for i,ch in enumerate(lv)]))
  levels.append(lv)
 return levels,edges
def evalrow(word,good,y):
 a=tiles(word,y,side=min(.60,5.7/max(1,len(word))));a.shift(LEFT*.49);lab=T('ACEPTA' if good else 'RECHAZA',21,CY if good else RED,b=True).move_to([2.7,y,0]);return VGroup(a,lab)
class EP148(Base):
 def construct(self):
  self.begin('EP148','¿Dos símbolos, infinitas palabras?','Alfabetos, cadenas y lenguajes')
  levels,edges=binarytree();f=F(r'|\Sigma^k|=|\Sigma|^k',-1.5,CY,.8);n=self.note('Σ={a,b}: alfabeto finito no vacío.','Cada camino forma una cadena; cada nivel tiene 2ᵏ.')
  self.add(levels[0],levels[1],edges[0],f,n);self.addgroup(*levels,*edges,f,n)
  for k in (2,3):self.play(LaggedStart(*[AnimationGroup(Create(e),GrowFromCenter(v))for e,v in zip(edges[k-1],levels[k])],lag_ratio=.16),run_time=1.15)
  self.wait(1.4)
  self.change('Cadena = secuencia de símbolos','Ejemplos del material: binario, letras, ASCII')
  for w,lab,c,y in [('1110011','|w| = 7 · binario',CY,3.55),('discreta','|w| = 8 · minúsculas',AM,1.6),('alumno@univ.edu','|w| = 15 · ASCII',CY,-.35)]:
   ts=tiles(w,y,side=min(.61,6.55/len(w)-.08));self.play(LaggedStart(*[FadeIn(t,shift=UP*.15)for t in ts],lag_ratio=.06),run_time=.75);self.addgroup(ts);self.show(L(lab,y-.62,28,c),rt=.2)
  self.show(self.note('Alfabetos: {0,1}, dígitos, a … z, ASCII.','La longitud cuenta símbolos, no bytes.'));self.wait(1.4)
  self.change('Regancho: ¿vacío o espacio?','No son lo mismo')
  for y,a,b,c in [(3.5,'ε','cadena de longitud 0',CY),(1.75,'{ε}','conjunto de cardinal 1',AM),(0,'∅','conjunto de cardinal 0',RED),(-1.75,'“ ”','espacio: longitud 1, si pertenece a Σ',WH)]:
   self.show(card(0,y,6.8,1.3,a,b,col=c),rt=.42)
  self.show(F(r'\Sigma^0=\{\epsilon\}',-3.3,CY,.8),self.note('La cadena vacía tiene cero símbolos.','Σ* incluye ε; Σ⁺ no la incluye.'));self.wait(1.55)
  self.change('Concatenar: conservar el orden','u=ab · v=baa')
  a=tiles('ab',3.55,[CY]*2);b=tiles('baa',2.1,[AM]*3);c=tiles('abbaa',.5,[CY]*2+[AM]*3)
  self.show(a,b);self.play(TransformFromCopy(a,c[:2]),TransformFromCopy(b,c[2:]),run_time=.95);self.addgroup(c)
  self.show(F(r'uv=\mathrm{abbaa},\quad |uv|=2+3=5',-1.18,CY,.68),L('vu = baaab  ≠  abbaa',-2.3,34,AM),self.note('Ejemplo: pisa + papeles = pisapapeles','|vw|=4+7=11. Asociativa, no conmutativa en general.','εw=wε=w. Potencia: 234²=234234.',n=26));self.wait(2)
  self.change('Entonces, ¿qué es un lenguaje?','Un subconjunto de todas las cadenas')
  for y,w,c in [(3.65,'Σ⁰ = {ε}',CY),(2.5,'Σ¹ = {a,b}',AM),(1.35,'Σ² = {aa,ab,ba,bb}',CY),(.2,'Σ³ = {aaa,aab,…,bbb}',AM)]:
   self.show(card(0,y,6.7,.84,w,col=c),rt=.30)
  self.show(F(r'\Sigma^*=\bigcup_{k\geq0}\Sigma^k,\quad L\subseteq\Sigma^*',-1.35,CY,.8),F(r'\Sigma^+=\Sigma^*\setminus\{\epsilon\}',-2.45,AM,.7),self.note('Ejemplo finito: {0,1,000,110}.','Ejemplo infinito: {0ⁿ1ⁿ : n≥1}.','Todo lenguaje puede ser finito o infinito.',n=29));self.wait(2.3)
class EP149(Base):
 def construct(self):
  self.begin('EP149','¿Una fórmula para infinitas cadenas?','Expresiones regulares · clausura de Kleene')
  f=F(r'(ab)^*',3.75,CY,1.0);levs=VGroup(*[tiles('ab'*k,2.3-k*1.1,[CY,AM]*k if k else [WH],side=.61)for k in range(4)]);lab=L('Cero o más bloques ab',-2.4,34,AM);n=self.note('ε, ab, abab, ababab…','La estrella incluye cero repeticiones.')
  self.add(f,levs[0],levs[1],lab,n);self.addgroup(f,levs,lab,n);self.play(LaggedStart(*[FadeIn(t,shift=LEFT*.3)for t in levs[2:]],lag_ratio=.4),run_time=1.3);self.wait(1.2)
  self.change('Una expresión denota un conjunto','Casos base y unión')
  self.show(F(r'L(\epsilon)=\{\epsilon\},\quad L(\emptyset)=\emptyset',3.8,WH,.68),F(r'L(a)=\{a\},\quad L(a+b)=\{a,b\}',2.6,CY,.72))
  for y,w,g in [(1.3,'a',True),(.35,'b',True),(-.6,'ab',False),(-1.55,'ba',False),(-2.5,'',False)]:self.show(evalrow(w,g,y),rt=.28)
  self.show(self.note('a+b es unión (a|b en otra notación).','Concatenar ab solo acepta la cadena ab.'));self.wait(1.55)
  self.change('Concatenar lenguajes','L={a,ab} · M={b}')
  u=tiles('a',3.45);v=tiles('ab',2.30);m=tiles('b',1.15,[AM]);self.show(u,v,m);p=tiles('ab',-.1,[CY,AM]);q=tiles('abb',-1.15,[CY,CY,AM]);self.play(TransformFromCopy(u,p[:1]),TransformFromCopy(m,p[1:]),run_time=.75);self.play(TransformFromCopy(v,q[:2]),TransformFromCopy(m,q[2:]),run_time=.75);self.addgroup(p,q)
  self.show(F(r'LM=\{uv:u\in L,v\in M\}=\{ab,abb\}',-2.7,CY,.68),self.note('No es el producto cartesiano: son palabras concatenadas.','Cátedra: {a,bb,ab,aa}{c,cc} tiene 8 palabras.',n=27));self.wait(1.55)
  self.change('Regancho: estrella de Kleene','Una repetición puede ser cero')
  f=F(r'L^*=\bigcup_{k\geq0}L^k,\quad L^0=\{\epsilon\}',3.9,CY,.75);self.show(f)
  levs=VGroup(*[tiles('10'*k,2.6-1.0*k,[CY,AM]*k if k else [WH],side=.63)for k in range(4)])
  for t in levs:self.show(t,rt=.35)
  self.show(F(r'L^+=\bigcup_{k\geq1}L^k',-1.85,AM,.75),self.note('(10)* = {ε,10,1010,…} ≠ (1+0)*.','(ab)* funciona igual; L⁺ puede contener ε si ε∈L.','Ejemplo L={0a,b1}: ε, 0a, b1, 0ab1…',n=27));self.wait(1.8)
  self.change('El orden de operadores cambia todo','Estrella → concatenación → unión')
  self.show(F(r'10^*=\{1,10,100,1000,\ldots\}',3.75,CY,.75),F(r'a+bc=\{a,bc\}',2.55,WH,.7),F(r'(a+b)c=\{ac,bc\}',1.35,AM,.7))
  self.show(L('a*b* = aⁱbʲ,  i,j≥0',.1,32,CY),evalrow('aaab',True,-.95),evalrow('ba',False,-1.85),self.note('No exige i=j. No permite a después de b.','(a+b)*ab: acaba en ab. Los motores reales','pueden incorporar extensiones no regulares.',n=27));self.wait(2.4)
class EP150(Base):
 def construct(self):
  self.begin('EP150','¿Puede contar sin límite?','Lenguajes regulares y no regulares')
  self.add(F(r'L=\{a^nb^n:n\geq0\}',4.0,CY,.80));self.addgroup(self.mobjects[-1])
  early=VGroup(evalrow('',True,2.65),evalrow('ab',True,1.65),evalrow('aaab',False,-.35));self.add(early);self.addgroup(early)
  for y,w,g in [(.65,'aabb',True),(-1.35,'abab',False)]:self.show(evalrow(w,g,y),rt=.36)
  self.show(self.note('A diferencia de a*b*, exige igual cantidad de a y b.','Con 0 y 1 y n≥1 es el ejemplo de clase.','Una lista finita no prueba no regularidad.',n=27));self.wait(1.2)
  self.change('Regular: memoria finita','Expresión regular ⇔ autómata finito')
  self.show(F(r'L=\{0^n1^n:1\leq n\leq100\}',3.9,AM,.75))
  for j in range(1,5):self.show(tiles('0'*j+'1'*j,2.9-j*.9,[CY]*j+[AM]*j,side=.6),rt=.3)
  self.show(self.note('Con cota 100 es finito y, por eso, regular.','Sin cota no basta un número finito de estados.','Palíndromos sobre ≥2 símbolos: no regulares sin cota.',n=27));self.wait(1.6)
  self.change('Lema de bombeo','Condición necesaria para regularidad')
  self.show(F(r'\exists p\geq1,\quad\forall w\in L,\ |w|\geq p',3.75,CY,.7),F(r'\exists x,y,z:\ w=xyz',2.3,WH,.79),F(r'|xy|\leq p,\quad|y|\geq1',.9,AM,.75),F(r'\forall i\geq0,\quad xy^iz\in L',-.55,CY,.78),self.note('Si L es regular, existe una división válida','que funciona para toda repetición i.','No es condición suficiente.',n=30));self.wait(2.2)
  self.change('Regancho: cualquier división falla','Supongamos L regular; elegimos w=aᵖbᵖ')
  f=F(r'|w|=2p\geq p,\quad |xy|\leq p',4.1,WH,.72);self.show(f)
  base=tiles('aaaabbbb',2.2,[CY]*4+[AM]*4,side=.70);self.show(base,L('Ejemplo p=4',3.22,29,MUT));first4=SurroundingRectangle(base[:4],color=WH,buff=.12,stroke_width=3);self.play(Create(first4),run_time=.35);self.addgroup(first4)
  for j,k in [(0,1),(1,2),(2,1)]:
   box=SurroundingRectangle(base[j:j+k],color=RED,buff=.06,stroke_width=4);self.play(Create(box),run_time=.28)
   r=tiles('a'*(4-k)+'b'*4,.3,[CY]*(4-k)+[AM]*4,side=.70);self.play(TransformFromCopy(VGroup(*[b for idx,b in enumerate(base)if not j<=idx<j+k]),r),run_time=.6);self.show(L(f'i=0: {4-k} a y 4 b · RECHAZA',-1.0,29,RED),rt=.26);self.wait(.4);self.play(FadeOut(r),FadeOut(box),FadeOut(self.body[-1]),run_time=.2);self.body.remove(self.body[-1])
  self.show(F(r'y=a^k,\ k\geq1\quad\Rightarrow\quad xz=a^{p-k}b^p\notin L',-2.55,AM,.7),self.note('Todas las divisiones válidas tienen y solo de a.','Al quitarla, quedan menos a que b. Contradicción.','p=4 es solo una ilustración; la prueba vale para todo p.',n=26));self.wait(2.5)
  self.change('La conclusión no depende del ejemplo','No existe autómata finito para este lenguaje')
  self.show(F(r'L=\{a^nb^n:n\geq0\}\quad\mathrm{no\ regular}',3.6,AM,.8),F(r'L_1=\{0^n1^n:n\geq1\}\quad\mathrm{no\ regular}',1.85,WH,.72))
  self.show(self.note('El lema refuta regularidad: para cualquier p,','cualquier división válida falla con i=0.','Mostrar un caso que bombea no prueba regularidad.','Regex de software no siempre es expresión regular formal.',y=-2.3,n=29));self.wait(2.8)
