from manim import *
from model import *
from gates import gate_symbol,gate_value
config.frame_width=9;config.frame_height=16
BG='#071A28';CY='#36E4DD';A='#FFC66D';WH='#F1FAFF';MU='#9CBBCB';R='#FF7A90';G='#88E8AD'
def tx(s,size=36,color=WH,b=False):
 t=Text(str(s),font='DejaVu Sans',font_size=size,color=color,weight='BOLD' if b else 'NORMAL')
 if t.width>8.05:t.scale_to_fit_width(8.05)
 return t
def card(s,p,col=CY,w=1.03,h=.8,sz=33):
 return VGroup(RoundedRectangle(width=w,height=h,corner_radius=.10,stroke_color=col,stroke_width=2,fill_color=BG,fill_opacity=.95).move_to(p),tx(s,sz,col,True).move_to(p))
class Base(Scene):
 def setup(self):
  self.camera.background_color=BG;self.body=VGroup()
  self.add(tx('INTELLECTA  /  MATEMÁTICA DISCRETA',20,MU).move_to([0,7.42,0]),Line([-4,7.05,0],[4,7.05,0],color=CY,stroke_width=2))
 def header(self,title,q):
  self.add(tx(title,49,CY,True).move_to([0,6.35,0]));self.q=tx(q,32,WH).move_to([0,5.48,0]);self.add(self.q)
 def question(self,s):
  n=tx(s,32,WH).move_to(self.q);self.play(FadeOut(self.q),FadeIn(n),run_time=.24);self.q=n
 def cap(self,*rows):
  g=VGroup(*[tx(s,35 if i==0 else 26,WH if i==0 else MU,i==0)for i,s in enumerate(rows)]).arrange(DOWN,buff=.19).move_to([0,-6.08,0])
  if hasattr(self,'caption'):self.remove(self.caption)
  self.add(g);self.caption=g
 def bodyadd(self,*m):self.body.add(*m);self.add(*m)
 def clean(self):
  self.play(FadeOut(self.body),*([FadeOut(self.caption)] if hasattr(self,'caption')else []),run_time=.25);self.body=VGroup()
  if hasattr(self,'caption'):del self.caption
 def note(self,s,y=-3.7,c=A,sz=32):
  n=tx(s,sz,c,True).move_to([0,y,0]);self.bodyadd(n);return n
 def replace(self,old,new):
  self.remove(old);self.body.remove(old);self.bodyadd(new);return new
 def gate(self,kind,formula,desc):
  sym,ins,out=gate_symbol(kind,0,1.85,1.57,CY)
  self.bodyadd(sym,tx(kind,42,A,True).move_to([0,4.25,0]))
  for ch,p in zip('AB',ins):self.bodyadd(tx(ch,29,MU).move_to(p+UP*.48))
  self.bodyadd(tx('Y',28,MU).move_to(out+UP*.49))
  seq=[(0,),(1,)]if kind=='NOT'else BIN2
  self.cap(formula,desc)
  xs=[-1.5,0,1.55] if len(seq)==4 else [-.9,.9]
  h=['A','B','Y'] if len(seq)==4 else ['A','Y'];y=-.18
  for x,l in zip(xs,h):self.bodyadd(tx(l,26,MU,True).move_to([x,y,0]))
  lines=[]
  for i,row in enumerate(seq):
   yy=-.78-i*.65;v=gate_value(kind,*row);t=VGroup(*[tx(a,29,CY if a else MU,True).move_to([x,yy,0])for x,a in zip(xs,(*row,v))]);lines.append(t);self.bodyadd(t)
  for i,row in enumerate(seq):
   val=gate_value(kind,*row)
   mark=SurroundingRectangle(lines[i],buff=.10,color=A,stroke_width=2.5).set_fill(opacity=0)
   cells=[card(str(a),p+LEFT*.52,CY if a else MU,w=.58,h=.57,sz=30)for a,p in zip(row,ins)]
   oc=card(str(val),out+RIGHT*.48,A if val else MU,w=.58,h=.57,sz=30)
   self.add(mark,*cells,oc)
   signals=[Dot(p,radius=.13,color=G if v else MU)for p,v in zip(ins,row)];self.add(*signals)
   self.play(*[d.animate.move_to(sym[0][j].get_end())for j,d in enumerate(signals)],run_time=.20,rate_func=linear)
   self.remove(*signals);s=Dot(sym[0][-1].get_start(),radius=.13,color=A if val else MU);self.add(s);self.play(s.animate.move_to(out),run_time=.20,rate_func=linear)
   self.remove(s,mark,*cells,oc)
  self.wait(.3)
 def venn(self,op,first=False):
  centers=[np.array([-.98,1.35,0]),np.array([.98,1.35,0])]
  universe=RoundedRectangle(width=7.1,height=5.6,corner_radius=.16,stroke_color=MU,stroke_width=2,fill_opacity=0).move_to([0,1.35,0]);self.bodyadd(universe)
  c=[Circle(radius=1.83,color=CY,stroke_width=3,fill_opacity=0).move_to(p)for p in centers]
  areas=[Difference(universe,Union(*c)),Difference(c[0],c[1]),Difference(c[1],c[0]),Intersection(*c)]
  f={'or':lambda a,b:a|b,'and':lambda a,b:a&b,'nor':lambda a,b:1-(a|b),'nand':lambda a,b:1-(a&b),'xor':lambda a,b:a^b}[op]
  combos=[(0,0),(1,0),(0,1),(1,1)]; fills=[]
  for region,(a,b)in zip(areas,combos):
   region.set_stroke(width=0).set_fill(A,opacity=.53 if f(a,b)else 0);fills.append(region);self.bodyadd(region)
  self.bodyadd(*c,tx('A',34,CY,True).move_to([-1.75,3.44,0]),tx('B',34,CY,True).move_to([1.75,3.44,0]),tx('U',26,MU).move_to([-3.1,3.75,0]))
  positions=[[-2.8,-.68,0],[-1.93,1.25,0],[1.93,1.25,0],[0,1.25,0]]
  for p,(a,b)in zip(positions,combos):self.bodyadd(tx(bitstr((a,b)),29,WH,True).move_to(p))
  notes={'or':('A+B ↔ A∪B','Unión inclusiva: 10, 01, 11'),'and':('AB ↔ A∩B','Intersección: solo 11'),'nor':('¬(A+B) = ¬A·¬B','Fuera de ambos conjuntos: 00'),'nand':('¬(AB) = ¬A+¬B','Todo salvo la intersección: 00, 01, 10'),'xor':('A⊕B = A¬B+¬AB','Exactamente uno pertenece: 10, 01')}
  self.cap(*notes[op])
  dot=Dot(np.array(positions[0])+DOWN*(.50 if first else 0),radius=.19,color=G);self.add(dot)
  for j,p in enumerate(positions):
   self.play(dot.animate.move_to(np.array(p)+DOWN*.50),run_time=.40,rate_func=linear)
   n=tx(f'{bitstr(combos[j])} → {f(*combos[j])}',31,A,True).move_to([0,-2.22,0]);self.add(n);self.wait(.20);self.remove(n)
  self.remove(dot);self.wait(.35)
 def lawrows(self,rows):
  for i,(expr,lab,c)in enumerate(rows):
   y=3.75-i*1.53;g=card(expr,[0,y,0],c,w=7.45,h=.77,sz=31);self.body.add(g);self.play(FadeIn(g,shift=RIGHT*.25),run_time=.26)
   self.bodyadd(tx(lab,24,MU).move_to([0,y-.64,0]))
  self.wait(.5)
 def truth(self,inputs,heads,funcs,title,desc,full=True):
  xs=np.linspace(-3.55,3.55,len(heads));top=3.96;dy=min(.72,6.1/(len(inputs)+1))
  self.bodyadd(tx(title,34,WH,True).move_to([0,4.63,0]))
  for x,l in zip(xs,heads):
   t=tx(l,26,MU,True);maxw=7.1/(len(heads)-1)*.94
   if t.width>maxw:t.scale_to_fit_width(maxw)
   self.bodyadd(t.move_to([x,top,0]))
  self.bodyadd(Line([-3.88,top-.37,0],[3.88,top-.37,0],color=CY,stroke_width=2))
  groups=[]
  for n,row in enumerate(inputs):
   vals=list(row)+[int(f(*row))for f in funcs];y=top-(n+1)*dy
   t=VGroup(*[tx(v,29,CY if v else MU,True).move_to([x,y,0])for x,v in zip(xs,vals)]);groups.append(t)
   if full:self.bodyadd(t)
  self.cap(*desc)
  if full:
   marker=SurroundingRectangle(groups[0],buff=.13,color=A,stroke_width=2.4).set_fill(opacity=0);self.add(marker)
   for t in groups[1:]:self.play(marker.animate.move_to(t),run_time=.32,rate_func=linear)
   self.remove(marker)
  else:
   for t in groups:self.body.add(t);self.play(FadeIn(t,shift=UP*.12),run_time=.25)
  self.wait(.7)
 def cube(self,fn,formula):
  # True orthographic projection of all 8 vertices from a rotating 3D unit cube.
  p=np.array(BIN3,dtype=float)*2-1
  edges=[(i,j)for i in range(8)for j in range(i+1,8)if sum(a!=b for a,b in zip(BIN3[i],BIN3[j]))==1]
  center=np.array([0,1.18,0]);theta=ValueTracker(.42)
  def coords():
   a=theta.get_value();cz=np.cos(a);sz=np.sin(a);b=.42;cb=np.cos(b);sb=np.sin(b)
   Rz=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]]);Rx=np.array([[1,0,0],[0,cb,-sb],[0,sb,cb]])
   # Rotate about z and then x; screen x/y with nonzero z component, depth omitted.
   pp=(Rx@Rz@p.T).T
   # use x and z as screen axes, depth is y
   return [center+1.72*np.array([q[0],q[2],0]) for q in pp]
  def graph():
   pts=coords();es=VGroup(*[Line(pts[i],pts[j],color=MU,stroke_width=2).set_fill(opacity=0)for i,j in edges]);dots=VGroup();labels=VGroup()
   for i,row in enumerate(BIN3):
    color=A if fn(*row) else CY
    dots.add(Dot(pts[i],radius=.12,color=color))
    v=pts[i]-center;offset=.34*v/(np.linalg.norm(v)+1e-9)
    labels.add(tx(bitstr(row),23,color,True).move_to(pts[i]+offset))
   return VGroup(es,dots,labels)
  g=always_redraw(graph);self.bodyadd(g);self.bodyadd(tx(formula,36,WH,True).move_to([0,4.58,0]))
  self.cap('8 vértices · '+str(sum(fn(*v)for v in BIN3))+' estados con salida 1','Ámbar=1 · cian=0 · aristas cambian un bit','Proyección de un cubo en 3D')
  self.play(theta.animate.set_value(1.23),run_time=2.2,rate_func=linear)
  self.play(theta.animate.set_value(.52),run_time=1.65,rate_func=linear)
  g.clear_updaters();self.wait(.35)
 def simplify(self,steps,desc):
  self.cap(*desc)
  y=2.3;old=tx(steps[0][0],35,CY,True).move_to([0,y,0]);self.bodyadd(old)
  for expr,law in steps[1:]:
   new=tx(expr,35,A,True).move_to([0,y-1.22,0]);lawt=tx(law,23,MU).move_to([0,y-.58,0]);self.add(lawt)
   self.play(FadeIn(new,shift=UP*.2),run_time=.40);self.wait(.38)
   self.remove(old,lawt);self.body.remove(old);self.body.add(new);self.play(new.animate.move_to([0,y,0]).set_color(CY),run_time=.25);old=new
  self.wait(.7)
class EP142(Base):
 def construct(self):
  self.header('ÁLGEBRA DE BOOLE','¿Por qué 1+1 puede ser 1?')
  self.gate('OR','Y=A+B  ·  B={0,1}','La suma booleana NO es suma de enteros')
  self.clean();self.question('¿Cuándo vale 1 el producto?');self.gate('AND','Y=AB','Solo vale 1 si A=B=1')
  self.clean();self.question('OR no es lo mismo que XOR');self.gate('XOR','Y=A⊕B = A¬B+¬AB','Vale 1 si las entradas son distintas')
  self.clean();self.question('La misma regla en teoría de conjuntos');self.venn('or')
  self.clean();self.question('El producto es la intersección');self.venn('and')
  self.clean();self.question('La negación tiene una sola entrada');self.gate('NOT','Y=¬A','La burbuja indica complemento: 0↔1')
  self.clean();self.question('XNOR detecta igualdad');self.gate('XNOR','Y=¬(A⊕B)','Vale 1 si A=B')
  self.clean();self.question('Las leyes de los dos valores')
  self.lawrows([('A+0=A ; A·1=A','Elementos neutros',CY),('A+1=1 ; A·0=0','Dominancia',A),('A+A=A ; AA=A','Idempotencia',G),('A+¬A=1 ; A¬A=0','Complemento · doble negación ¬¬A=A',R)])
  self.cap('No es aritmética ordinaria','Las operaciones conservan los valores 0 y 1');self.wait(.8)
  self.clean();self.question('La dualidad intercambia operación y constante')
  self.lawrows([('x·(y+1) = x','Ejemplo de clase · A·1=A',CY),('x+(y·0)=x','Dual · A+0=A',A),('A+AB=A','Absorción',G),('A(A+B)=A','Su dual',R)])
  self.cap('+ ↔ ·   y   0 ↔ 1','Los complementos se conservan');self.wait(1)
class EP143(Base):
 def construct(self):
  self.header('FUNCIONES BOOLEANAS','¿Cuántos casos describen tres entradas?')
  self.cube(fclass,'f(x,y,z)=xy+¬z')
  self.clean();self.question('La tabla exacta: una fila por combinación')
  self.truth(BIN3,['x','y','z','xy','¬z','f'],[lambda x,y,z:x&y,lambda x,y,z:1-z,fclass],'f(x,y,z)=xy+¬z',('1 en 000,010,100,110,111','f:B³→B · 2³=8 combinaciones'))
  self.clean();self.question('Negar z cambia la función')
  self.truth(BIN3,['x','y','z','xy+¬z','xy+z'],[fclass,fplus],'Dos ejemplos, dos funciones distintas',('Las cinco salidas 1 no son las mismas','No se debe perder la barra de complemento'))
  self.clean();self.question('La misma tabla para expresiones equivalentes')
  self.truth(BIN3,['A','B','C','AB+C','(A+C)(B+C)'],[fplus,lambda a,b,c:(a|c)&(b|c)],'Ejemplo adicional: distributividad dual',('AB+C = (A+C)(B+C)','Iguales en las ocho filas'))
  self.clean();self.question('XOR y XNOR: dos funciones complementarias')
  self.truth(BIN2,['A','B','XOR','XNOR'],[lambda a,b:a^b,lambda a,b:1-(a^b)],'A⊕B = A¬B+¬AB',('XNOR = ¬(A⊕B)','n entradas: 2ⁿ filas; n=5 → 32'))
  self.wait(1.0)
class EP144(Base):
 def construct(self):
  self.header('DE MORGAN Y SIMPLIFICACIÓN','¿Cómo negar una unión sin cambiar la salida?')
  self.venn('nor',first=True)
  self.clean();self.question('La otra ley niega la intersección');self.venn('nand')
  self.clean();self.question('NAND: salida cero solo con 11');self.gate('NAND','¬(AB)=¬A+¬B','Ambos lados tienen la misma tabla de verdad')
  self.clean();self.question('Factorizar sin cambiar el resultado')
  self.simplify([('AB+A¬B',''),('A(B+¬B)','Distributividad'),('A·1','Complemento'),('A','Neutro del producto')],('Ejemplo: AB+A¬B=A','Absorción: A+AB=A; A(A+B)=A'))
  self.clean();self.question('Ejemplo exacto de clase: tres variables')
  self.simplify([('(x+¬z)·y·z+¬(x+y)',''),('xyz+¬z·y·z+¬x¬y','Distributividad y De Morgan'),('xyz+y·(z¬z)+¬x¬y','Conmutativa y asociativa'),('xyz+y·0+¬x¬y','Complemento'),('xyz+¬x¬y','Dominancia y elemento neutro')],('f(x,y,z)=xyz+¬x¬y','La función no cambia'))
  self.clean();self.question('Ejemplo exacto de dos variables')
  self.simplify([('[x+¬(¬x·y)·y]·¬[(¬x+y)·x]',''),('[x+(x+¬y)·y]·(x¬y+¬x)','De Morgan y doble complemento'),('(x+xy+¬y·y)·(x¬y+¬x)','Distributividad'),('x·(x¬y+¬x)','Absorción y complemento'),('xx¬y+x¬x','Distributividad'),('x¬y','Idempotencia y complemento')],('h(x,y)=x¬y','Se verifica en las cuatro combinaciones'))
  self.clean();self.question('¿Cómo sabemos que realmente es equivalente?')
  self.truth(BIN2,['x','y','h original','x¬y'],[hclass,lambda x,y:x&(1-y)],'Comprobación exhaustiva',('f=g si f(v)=g(v) para todo v∈Bⁿ','Menos operaciones no garantiza menor retardo físico'))
  self.wait(1)
