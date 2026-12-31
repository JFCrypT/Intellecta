from manim import *
from model import *
config.frame_width=9;config.frame_height=16
BG='#071A28';CY='#36E4DD';A='#FFC66D';WH='#F1FAFF';MU='#9CBBCB';R='#FF7A90';G='#88E8AD'
def tx(s,size=36,color=WH,b=False):
 t=Text(str(s),font='DejaVu Sans',font_size=size,color=color,weight='BOLD' if b else 'NORMAL')
 if t.width>8.05:t.scale_to_fit_width(8.05)
 return t
def card(s,p,col=CY,w=1.03,h=.85,sz=35):
 return VGroup(RoundedRectangle(width=w,height=h,corner_radius=.1,stroke_color=col,stroke_width=2,fill_color=BG,fill_opacity=.96).move_to(p),tx(s,sz,col,True).move_to(p))
class Base(Scene):
 def setup(self):
  self.camera.background_color=BG;self.body=VGroup()
  self.add(tx('INTELLECTA  /  MATEMÁTICA DISCRETA',20,MU).move_to([0,7.42,0]),Line([-4,7.05,0],[4,7.05,0],color=CY,stroke_width=2))
 def header(self,title,q):
  self.add(tx(title,49,CY,True).move_to([0,6.35,0]));self.q=tx(q,33,WH).move_to([0,5.48,0]);self.add(self.q)
 def question(self,s):
  n=tx(s,32,WH).move_to(self.q);self.play(FadeOut(self.q),FadeIn(n),run_time=.22);self.q=n
 def cap(self,*rows):
  g=VGroup(*[tx(s,35 if i==0 else 26,WH if i==0 else MU,i==0)for i,s in enumerate(rows)]).arrange(DOWN,buff=.19).move_to([0,-6.08,0])
  if hasattr(self,'caption'):self.remove(self.caption)
  self.add(g);self.caption=g
 def bodyadd(self,*m):self.body.add(*m);self.add(*m)
 def clean(self):
  self.play(FadeOut(self.body),*([FadeOut(self.caption)] if hasattr(self,'caption')else []),run_time=.24);self.body=VGroup()
  if hasattr(self,'caption'):del self.caption
 def note(self,s,y=-3.8,c=A,sz=35):
  t=tx(s,sz,c,True).move_to([0,y,0]);self.bodyadd(t);return t
 def replace(self,old,new):
  self.remove(old);self.body.remove(old);self.bodyadd(new);return new
 def stems(self,values,title,formula,detail,colors=None,full=False,yr=None,start=0,labels=None):
  vals=list(map(float,values));lo=min(0,min(vals));hi=max(0,max(vals));span=hi-lo or 1
  if yr:lo,hi=yr;span=hi-lo
  x=np.linspace(-3.42,3.4,len(vals));scale=5.05/span
  y0=3.5-hi*scale
  axis=Line([-3.83,y0,0],[3.83,y0,0],color=MU,stroke_width=2)
  self.bodyadd(axis,tx(title,34,WH,True).move_to([0,4.55,0]))
  self.bodyadd(tx('n',25,MU).move_to([3.95,y0-.38,0]))
  for i,px in enumerate(x):self.bodyadd(tx(str(i+start),24,MU).move_to([px,-2.02,0]))
  self.bodyadd(tx('Índice n',23,MU).move_to([0,-2.50,0]))
  marks=[]
  for i,v in enumerate(vals):
   col=colors[i]if colors else (CY if v>=0 else R)
   p=np.array([x[i],y0+v*scale,0]);base=np.array([x[i],y0,0]);l=Line(base,p if abs(v)>1e-10 else base+UP*.001,color=col,stroke_width=4).set_fill(opacity=0)
   dot=Dot(p,radius=.105,color=col);label=tx(labels[i] if labels else fmt(values[i]),24,col,True)
   label.move_to(p+UP*.31 if v>=0 else p+DOWN*.31)
   if label.get_bottom()[1]<-1.95:label.move_to(p+UP*.34)
   marks.append((l,dot,label))
   if full or i==0:self.bodyadd(l,dot,label)
  self.cap(formula,detail)
  if full:
   marker=Circle(radius=.22,color=A,stroke_width=3).set_fill(opacity=0).move_to(marks[0][1]);self.add(marker)
   for i in range(1,len(marks)):
    self.play(marker.animate.move_to(marks[i][1]),run_time=.44,rate_func=linear)
   self.remove(marker)
  else:
   for i,(l,dot,label) in enumerate(marks[1:],1):
    self.body.add(l,dot,label);self.play(Create(l),GrowFromCenter(dot),FadeIn(label,shift=UP*.1),run_time=.37)
  self.wait(.35)
 def fibflow(self,a,b):
  vals=fib(a,b,8);xs=np.linspace(-3.55,3.55,8);y=1.16
  self.bodyadd(tx('Dos valores iniciales fijan todos los siguientes',32,WH,True).move_to([0,4.45,0]))
  cells=[card(fmt(v)if i<2 else'·',[x,y,0],A if i<2 else MU,w=.86,sz=28)for i,(x,v)in enumerate(zip(xs,vals))]
  self.bodyadd(*cells)
  for i,x in enumerate(xs):self.bodyadd(tx(str(i),22,MU).move_to([x,y-.76,0]))
  self.cap('aₙ = aₙ₋₁ + aₙ₋₂','n ≥ 2; datos iniciales a₀ y a₁')
  for i in range(2,8):
   left,right=cells[i-2],cells[i-1]
   p=[xs[i],y+1.7,0]
   k1=card(fmt(vals[i-2]),left.get_center(),CY,w=.66,h=.6,sz=25);k2=card(fmt(vals[i-1]),right.get_center(),G,w=.66,h=.6,sz=25);self.add(k1,k2)
   self.play(k1.animate.move_to(np.array(p)+LEFT*.42),k2.animate.move_to(np.array(p)+RIGHT*.42),run_time=.32)
   r=tx(f'{fmt(vals[i-2])} + {fmt(vals[i-1])} = {fmt(vals[i])}',29,A,True).move_to([0,-1.4,0]);self.add(r)
   z=card(fmt(vals[i]),p,A,w=.80,h=.64,sz=28);self.remove(k1,k2);self.add(z)
   self.play(z.animate.move_to(cells[i].get_center()),run_time=.28)
   self.body.remove(cells[i]);self.remove(cells[i],z,r);cells[i]=card(fmt(vals[i]),[xs[i],y,0],CY,w=.86,sz=28);self.bodyadd(cells[i])
  self.wait(.4)
 def sequence_rows(self,rows):
  for i,(expr,lab,col) in enumerate(rows):
   y=3.6-i*1.65
   c=card(expr,[0,y,0],col,w=7.3,h=.80,sz=30);self.body.add(c);self.play(FadeIn(c,shift=RIGHT*.2),run_time=.25);self.bodyadd(tx(lab,24,MU).move_to([0,y-.69,0]))
  self.wait(.5)
class EP136(Base):
 def construct(self):
  self.header('SUCESIONES','¿Una regla puede generar infinitos términos?')
  self.stems(ARITH,'n = 0, 1, 2, 3, 4, 5','aₙ = 7 + 2n','a: ℕ₀ → ℝ · puntos discretos, no una curva',full=True)
  self.clean();self.question('¿Cómo se construyen los términos?')
  self.fibflow(1,1)
  self.clean();self.question('¿La misma regla siempre da la misma lista?');self.fibflow(1,0)
  self.clean();self.question('Misma regla, otras condiciones iniciales');self.fibflow(1,-1)
  self.clean();self.question('Una fórmula explícita evita iterar')
  self.stems(ARITH,'7, 9, 11, 13, 15, 17','a₀=7; aₙ=aₙ₋₁+2','n≥1; forma explícita aₙ=7+2n')
  self.clean();self.question('¿Qué significa orden?')
  self.sequence_rows([('aₙ = 2aₙ₋₁','Orden 1 · lineal homogénea',CY),('aₙ = aₙ₋₁·aₙ₋₃','Orden 3 · no lineal',A),('aₙ = 2aₙ₋₁+1','Orden 1 · no homogénea',G),('aₙ = n·aₙ₋₁','Orden 1 · coeficiente variable',R)])
  self.cap('Orden: mayor retardo efectivo','No es solo la cantidad de términos que aparecen')
  self.wait(.9)
  self.clean();self.question('¿Qué hace única a la solución?')
  self.sequence_rows([('aₙ = 2aₙ₋₁; a₀=1','1, 2, 4, 8, 16, 32',CY),('aₙ = 2aₙ₋₁; a₀=3','3, 6, 12, 24, 48, 96',A),('aₙ = c₁aₙ₋₁ + … + cₖaₙ₋ₖ + g(n)','RLCC · c constantes, cₖ≠0',G)])
  self.cap('Orden k: k datos iniciales consecutivos','Homogénea si g(n)=0; no homogénea si no');self.wait(1.4)
class EP137(Base):
 def construct(self):
  self.header('PRIMER ORDEN','¿Por qué una sucesión crece o se apaga?')
  self.stems([2**n for n in range(7)],'Duplicación ideal de bacterias','aₙ = 2aₙ₋₁ → aₙ = a₀·2ⁿ','Si a₀=1: número de bacterias por hora',full=True)
  self.clean();self.question('Cambiar el multiplicador cambia la evolución')
  self.stems(DEC,'a₀=1; c=1/2','aₙ = (1/2)ⁿ','n≥0 · cada término es la mitad del anterior')
  self.clean();self.question('¿Qué sucede si c es negativo?')
  self.stems(ALT[:6],'10aₙ + 4aₙ₋₁ = 0; a₀=3','aₙ = 3(−2/5)ⁿ','n≥0 · a₄=48/625=0,0768')
  self.clean();self.question('Los cinco casos del factor c')
  for i,(c,lab, col) in enumerate([(2,'c=2 · crece',A),(.5,'c=1/2 · decae',CY),(-.4,'c=−2/5 · alterna y decae',G),(1,'c=1 · constante',MU),(-1,'c=−1 · alterna',R)]):
   base=3.3-i*1.35;xs=np.linspace(-3.45,3.45,8);vals=[c**n for n in range(8)];scale=.38/max(map(abs,vals));self.bodyadd(tx(lab,25,col,True).move_to([0,base+.77,0]),Line([-3.65,base,0],[3.65,base,0],color=MU,stroke_width=1.5))
   for x,v in zip(xs,vals):
    p=[x,base+scale*v,0];l=Line([x,base,0],p,color=col,stroke_width=3);d=Dot(p,radius=.075,color=col);self.body.add(l,d);self.play(Create(l),GrowFromCenter(d),run_time=.10)
  self.cap('aₙ = a₀cⁿ para c≠0','a₀≠0: |c|<1 → 0; |c|>1 → magnitud sin cota','Cada fila usa su propia escala');self.wait(.7)
  self.clean();self.question('El caso c=0 también tiene solución')
  self.stems([1,0,0,0,0,0],'a₀=1; c=0','aₙ=0 desde n=1','No requiere definir 0⁰; se conserva el dato a₀')
  self.clean();self.question('Aplicación: capitalización periódica')
  self.stems([float(x-1000) for x in CAPITAL],'Incremento sobre C₀=1000; tasa 2%','Cₙ = 1000(1,02)ⁿ','Incrementos redondeados; C₅≈1104,08',labels=[str(round(float(x-1000))) for x in CAPITAL])
  self.note("Sin aportes, retiros ni costos.",-3.7,MU,28);self.wait(1.0)
class EP138(Base):
 def construct(self):
  self.header('SEGUNDO ORDEN','¿Cómo determinan las raíces la solución?')
  self.rootplot(3,-2,'aₙ = 3aₙ₋₁ − 2aₙ₋₂','(r−1)(r−2)=0',DIST,'a₀=1; a₁=0 → A=2, B=−1','aₙ=2−2ⁿ',full=True)
  self.clean();self.question('Sustituir rⁿ revela la ecuación característica')
  self.sequence_rows([('aₙ = p aₙ₋₁ + q aₙ₋₂','n≥2 · q≠0',CY),('rⁿ = p rⁿ⁻¹ + q rⁿ⁻²','Modo elemental no nulo',A),('r² − pr − q = 0','Dos raíces r₁ y r₂',G)])
  self.cap('Raíces distintas: A r₁ⁿ + B r₂ⁿ','Los dos datos iniciales fijan A y B');self.wait(.6)
  self.clean();self.question('¿Qué cambia cuando la raíz se repite?')
  self.rootplot(2,-1,'2aₙ₊₂−4aₙ₊₁+2aₙ=0','(r−1)²=0',DOUBLE,'a₀=11; a₁=7 → A=11, B=−4','aₙ=(A+Bn)rⁿ=11−4n')
  self.clean();self.question('¿Y si aparecen raíces complejas?')
  self.complex_path()
  self.clean();self.question('La solución real satisface exactamente la regla')
  self.stems(COMPLEX[:8],'4aₙ + aₙ₋₂=0; a₀=−1; a₁=1','aₙ = −aₙ₋₂/4','Muestras discretas, módulo decreciente')
  self.wait(1.1)
 def rootplot(self,p,q,eq,poly,vals,init,sol,full=False):
  self.bodyadd(tx(eq,36,WH,True).move_to([0,4.58,0]),tx(poly,35,A,True).move_to([0,3.78,0]))
  y=2.65;line=Line([-3.45,y,0],[3.45,y,0],color=MU,stroke_width=2);self.bodyadd(line)
  for i in range(-2,3):x=i*1.40;self.bodyadd(Line([x,y-.1,0],[x,y+.1,0],color=MU),tx(str(i),22,MU).move_to([x,y-.36,0]))
  roots=np.roots([1,-p,-q])
  for r in sorted(set(round(float(z.real),8)for z in roots)):
   m=Dot([r*1.4,y,0],radius=.14,color=A);self.bodyadd(m)
  if abs(roots[0]-roots[1])<1e-8:self.bodyadd(Circle(radius=.25,color=A,stroke_width=3).set_fill(opacity=0).move_to([roots[0].real*1.4,y,0]))
  self.bodyadd(tx(init,28,WH,True).move_to([0,1.69,0]))
  xs=np.linspace(-3.25,3.25,len(vals));lo=min(0,min(vals));hi=max(0,max(vals));scale=3.5/(hi-lo);base=.91-hi*scale
  self.bodyadd(Line([-3.6,base,0],[3.6,base,0],color=MU,stroke_width=2))
  objs=[]
  for n,(x,v)in enumerate(zip(xs,vals)):
   col=CY if v>=0 else R;pos=np.array([x,base+v*scale,0]);a=Dot(pos,radius=.105,color=col);l=Line([x,base,0],pos if v!=0 else pos+UP*.001,color=col,stroke_width=3);t=tx(fmt(v),29,col,True).move_to(pos+(UP*.3 if v>=0 else DOWN*.3));ix=tx(str(n),22,MU).move_to([x,-3.55,0]);self.bodyadd(ix);objs.append((a,l,t))
   if full:self.bodyadd(a,l,t)
  self.cap(sol,'n≥0 · puntos corresponden a términos de la sucesión')
  if full:
   marker=Circle(radius=.20,color=A,stroke_width=2).set_fill(opacity=0).move_to(objs[0][0]);self.add(marker)
   for a,l,t in objs[1:]:self.play(marker.animate.move_to(a),run_time=.47,rate_func=linear)
   self.remove(marker)
  else:
   for a,l,t in objs:self.body.add(a,l,t);self.play(Create(l),GrowFromCenter(a),FadeIn(t),run_time=.4)
  self.wait(.6)
 def complex_path(self):
  center=np.array([0,1.7,0]);s=2.1
  self.bodyadd(tx('r = ±i/2, módulo 1/2',39,WH,True).move_to([0,4.65,0]))
  for end in [[3.25,0,0],[0,2.5,0]]:
   v=np.array(end);self.bodyadd(Line(center-v,center+v,color=MU,stroke_width=2))
  self.bodyadd(tx('Re',25,MU).move_to(center+RIGHT*3.4),tx('Im',25,MU).move_to(center+UP*2.65))
  for r in [s,s/2,s/4]:self.bodyadd(Circle(radius=r,color='#355363',stroke_width=2).set_fill(opacity=0).move_to(center))
  pts=[center+s*np.array([((.5j)**n).real,((.5j)**n).imag,0]) for n in range(7)]
  for n,pos in enumerate(pts):self.bodyadd(Dot(pos,radius=.10,color=A if n==0 else CY))
  marker=Dot(pts[0],radius=.15,color=A);self.add(marker)
  self.cap('Modo rⁿ: rotación de π/2 y escala 1/2','Los puntos del modo complejo se muestrean en n enteros')
  self.bodyadd(tx('Trazo: guía geométrica entre muestras',25,MU).move_to([0,-1.27,0]))
  for n in range(1,len(pts)):
   a=(.5j)**(n-1);path=ParametricFunction(lambda t: center+s*np.array([(a*(.5**t)*np.exp(1j*PI*t/2)).real,(a*(.5**t)*np.exp(1j*PI*t/2)).imag,0]),t_range=[0,1,.025],color=CY,stroke_width=3)
   self.body.add(path);self.play(Create(path),MoveAlongPath(marker,path),run_time=.58,rate_func=linear)
  self.remove(marker)
  self.bodyadd(tx('aₙ=(1/2)ⁿ[−cos(nπ/2)+2sin(nπ/2)]',33,A,True).move_to([0,-2.57,0]))
  self.wait(1)
