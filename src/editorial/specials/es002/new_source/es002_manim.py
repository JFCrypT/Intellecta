from manim import *
from model import *
config.frame_width=9;config.frame_height=16
BG='#071A28';CY='#36E4DD';A='#FFC66D';WH='#F1FAFF';MU='#9CBBCB';R='#FF7A90';G='#88E8AD';EDGE='#455D6A'
def tx(s,size=36,color=WH,b=False,maxw=8.05):
 t=Text(str(s),font='DejaVu Sans',font_size=size,color=color,weight='BOLD'if b else'NORMAL')
 if t.width>maxw:t.scale_to_fit_width(maxw)
 return t
def person(p,i,c=CY,scale=1):
 head=Circle(radius=.145*scale,stroke_width=0,fill_color=c,fill_opacity=1).move_to(p+UP*.20*scale)
 body=RoundedRectangle(width=.49*scale,height=.30*scale,corner_radius=.11*scale,stroke_width=0,fill_color=c,fill_opacity=1).move_to(p+DOWN*.06*scale)
 lab=tx(i,20,c,True).scale(scale).move_to(p+DOWN*.42*scale)
 return VGroup(head,body,lab)
class ES002(Scene):
 def setup(self):
  self.camera.background_color=BG;self.body=VGroup()
  self.add(tx('INTELLECTA  /  ESPECIAL 002',20,MU).move_to([0,7.45,0]),Line([-4,7.05,0],[4,7.05,0],color=CY,stroke_width=2))
  self.add(tx('PARADOJA DEL CUMPLEAÑOS',48,CY,True).move_to([0,6.36,0]))
  self.q=tx('¿Cuántas personas para superar el 50%?',34,WH,True).move_to([0,5.49,0]);self.add(self.q)
 def bodyadd(self,*m):self.body.add(*m);self.add(*m)
 def caption(self,*rows):
  g=VGroup(*[tx(s,34 if i==0 else 26,WH if i==0 else MU,i==0)for i,s in enumerate(rows)]).arrange(DOWN,buff=.19).move_to([0,-6.14,0])
  if hasattr(self,'cap'):self.remove(self.cap)
  self.add(g);self.cap=g
 def reset(self,q):
  self.play(FadeOut(self.body),*([FadeOut(self.cap)]if hasattr(self,'cap')else[]),FadeOut(self.q),run_time=.23);self.body=VGroup()
  if hasattr(self,'cap'):del self.cap
  self.q=tx(q,34,WH,True).move_to([0,5.49,0]);self.play(FadeIn(self.q),run_time=.23)
 def note(self,s,y=-3.7,c=A,sz=34):
  z=tx(s,sz,c,True).move_to([0,y,0]);self.bodyadd(z);return z
 def switch(self,old,s,y=-3.7,c=A,sz=32):
  self.remove(old);self.body.remove(old);return self.note(s,y,c,sz)
 def construct(self):
  self.hook()
  self.reset('El truco: cualquiera puede coincidir con cualquiera');self.pairs()
  self.reset('¿Por qué no multiplicar 253 “intentos”?');self.dependency()
  self.reset('Otra pregunta: ¿alguien cumple años contigo?');self.fixed()
  self.reset('Calculamos primero que NO haya coincidencias');self.calendar()
  self.reset('¿Dónde cruzamos el 50%?');self.curve()
  self.reset('¿Puede llegar a ser completamente seguro?');self.pigeon()
 def hook(self):
  ps=[]
  for i in range(23):
   row=i//5;col=i%5;x=(col-2)*1.43 if row<4 else (col-1)*1.43;y=4.22-row*1.31
   p=np.array([x,y,0]);g=person(p,i+1,CY,1.18);ps.append((p,g));self.bodyadd(g)
  self.caption('Cumplir años el mismo día y mes','Supuesto: 365 fechas equiprobables e independientes')
  self.add(tx('23 PERSONAS',60,A,True).move_to([0,-2.27,0]));answer=tx('50,73%',79,A,True).move_to([0,-3.47,0])
  # sample duplicate between positions 4 and 17, no inference from illustration alone
  i,j=3,16
  a,ga=ps[i];b,gb=ps[j];curve=VMobject(stroke_color=A,stroke_width=4).set_points_as_corners([a+LEFT*.31,[.70,a[1],0],[.70,.91,0],[-.70,.91,0],[-.70,b[1],0],b+RIGHT*.31]).set_fill(opacity=0)
  self.body.add(curve,answer)
  self.play(ga.animate.set_color(A),gb.animate.set_color(A),Create(curve),run_time=1.15)
  self.play(FadeIn(answer,scale=1.2),run_time=.75)
  self.note('Personas 4 y 17: 14/05 · ejemplo hipotético',-4.48,MU,25)
  self.wait(2.55)
  # preserve visible headline in body to fade
  for m in self.mobjects:
   if isinstance(m,Text) and m.get_center()[1]<-1.9 and m not in self.body and m is not self.q:self.body.add(m)
 def pairs(self):
  center=np.array([0,1.48,0]);rad=3.02
  pts=[center+rad*np.array([np.cos(PI/2-i*TAU/23),np.sin(PI/2-i*TAU/23),0])for i in range(23)]
  dots=[Dot(p,radius=.118,color=CY)for p in pts];self.bodyadd(*dots)
  for i,p in enumerate(pts):
   v=(p-center)/rad;self.bodyadd(tx(i+1,22,MU).move_to(p+.32*v))
  self.caption('No hay una persona privilegiada','Los pares no ordenados crecen con n(n−1)/2')
  self.play(dots[0].animate.set_color(A).scale(1.30),run_time=.3)
  lines=[Line(pts[0],p,color=A,stroke_width=2.2,stroke_opacity=.65).set_fill(opacity=0)for p in pts[1:]]
  self.play(LaggedStart(*[Create(l)for l in lines],lag_ratio=.09),run_time=2.2)
  note=self.note('Persona 1: 22 pares nuevos',-2.30,A,37);self.wait(.85)
  self.play(*[FadeOut(l)for l in lines],dots[0].animate.set_color(CY).scale(1/1.30),dots[1].animate.set_color(G).scale(1.30),run_time=.55)
  lines=[Line(pts[1],p,color=G,stroke_width=2.2,stroke_opacity=.65).set_fill(opacity=0)for p in pts[2:]]
  note=self.switch(note,'Persona 2: 21 pares nuevos',-2.30,G,37)
  self.play(LaggedStart(*[Create(l)for l in lines],lag_ratio=.09),run_time=1.7);self.wait(.65)
  self.play(*[FadeOut(l)for l in lines],dots[1].animate.set_color(CY).scale(1/1.30),run_time=.35)
  self.switch(note,'22 + 21 + … + 1 = 253',-2.3,A,42);self.note('C(23,2) = 23·22/2',-3.45,WH,36)
  self.wait(2.2)
 def dependency(self):
  pts=[np.array([-2.45,2.0,0]),np.array([0,3.7,0]),np.array([2.45,2.0,0])]
  for p,l in zip(pts,'ABC'):self.bodyadd(person(p,l,CY,1.5))
  self.caption('Los pares no son mutuamente independientes','A, B y C representan los días y meses de nacimiento','A=B y B=C implican A=C')
  edges=[Line(pts[0]+UP*.25+RIGHT*.36,pts[1]+DOWN*.18+LEFT*.37,color=A,stroke_width=5),Line(pts[1]+DOWN*.18+RIGHT*.37,pts[2]+UP*.25+LEFT*.36,color=A,stroke_width=5),Line(pts[0]+RIGHT*.44,pts[2]+LEFT*.44,color=R,stroke_width=5)]
  for e in edges:e.set_fill(opacity=0);self.body.add(e)
  self.play(Create(edges[0]),run_time=.7);self.note('A y B comparten fecha',.67,A,35)
  self.play(Create(edges[1]),run_time=.7);self.note('B y C comparten fecha',-.25,A,35)
  self.play(Create(edges[2]),run_time=.75);self.note('Entonces A y C también',-1.20,R,40)
  self.note('P(A=C | A=B, B=C)=1',-2.75,WH,35);self.note('P(A=C)=1/365',-3.55,MU,29)
  self.wait(3.3)
 def fixed(self):
  center=np.array([0,1.32,0]);rad=2.95
  pts=[center+rad*np.array([np.cos(PI/2-i*TAU/22),np.sin(PI/2-i*TAU/22),0])for i in range(22)]
  self.bodyadd(person(center,'VOS',A,1.5),*[Dot(p,radius=.115,color=CY)for p in pts])
  edges=[Line(center+.40*(p-center)/rad,p,color=MU,stroke_opacity=.5,stroke_width=2).set_fill(opacity=0)for p in pts]
  self.body.add(*edges);self.play(LaggedStart(*[Create(l)for l in edges],lag_ratio=.10),run_time=2.0)
  self.caption('Con una persona fija: solo 22 comparaciones','Probabilidad de coincidencia contigo, no con cualquier par')
  self.note('1 − (364/365)²²',-2.65,WH,39)
  self.note('5,86%',-3.64,A,60)
  self.wait(2.1)
  self.note('50,73% es para cualquier par.',-4.62,G,30);self.wait(1.35)
 def calendar_grid(self,center=np.array([0,1.28,0]),w=.346):
  cells=[]
  for i in range(365):
   r=i//20;c=i%20;p=center+np.array([(c-9.5)*w,(9-r)*w,0])
   s=Square(side_length=w*.90,stroke_color='#375661',stroke_width=1.3,fill_color='#163241',fill_opacity=.9).move_to(p);cells.append(s)
  self.bodyadd(*cells);return cells
 def calendar(self):
  cells=self.calendar_grid(center=np.array([0,1.23,0]),w=.34)
  self.bodyadd(tx('365 fechas posibles',30,WH,True).move_to([0,4.77,0]))
  self.caption('Probabilidad de NO coincidir','Cada factor está condicionado a que los anteriores no coincidieron')
  # hypothetical distinct assignments; exact count of occupied dates in each step
  distinct=list(dict.fromkeys(EX))+[133]
  assert len(distinct)==23
  note=self.note('Persona 1: 365/365',-2.53,A,39)
  for i,d in enumerate(distinct):
   if i==0:pass
   elif i<4:note=self.switch(note,f'Persona {i+1}: {365-i}/365',-2.53,A,39)
   elif i==4:note=self.switch(note,'… cada persona elimina una fecha libre',-2.53,A,30)
   elif i==22:note=self.switch(note,'Persona 23: 343/365',-2.53,A,39)
   n=tx(i+1,18,BG,True,maxw=.22).move_to(cells[d-1]);self.body.add(n)
   self.play(cells[d-1].animate.set_fill(A,opacity=1),FadeIn(n),run_time=.55 if i<4 or i==22 else .15)
   if i<4:self.wait(.55)
  self.wait(.65)
  self.note('P(sin coincidencia)',-3.18,WH,33);self.note('365/365 · 364/365 · … · 343/365',-3.87,CY,35);self.note('= 49,27% para n=23',-4.57,A,35)
  self.wait(2.5)
  self.reset('El complemento responde la pregunta')
  self.note('P(al menos una coincidencia)',3.95,CY,37)
  self.note('= 1 − P(todas las fechas distintas)',2.90,WH,36)
  self.note('= 1 − ∏ (365−i)/365',1.66,A,45)
  self.note('i=0,…,n−1;  n≤365',.72,MU,29)
  bar=RoundedRectangle(width=7.2,height=.65,corner_radius=.08,stroke_color=MU,stroke_width=2,fill_opacity=0).move_to([0,-.62,0]);self.bodyadd(bar)
  a=float(p_any(23));left=Rectangle(width=7.2*(1-a),height=.62,stroke_width=0,fill_color=MU,fill_opacity=.62).move_to([-3.60+3.6*(1-a),-.62,0]);right=Rectangle(width=7.2*a,height=.62,stroke_width=0,fill_color=A,fill_opacity=1).move_to([3.6-3.6*a,-.62,0]);self.body.add(left,right);self.play(GrowFromEdge(left,LEFT),GrowFromEdge(right,RIGHT),run_time=1.0)
  self.note('49,27%  /  50,73%',-1.41,WH,38)
  self.note('n/365 ≠ P(al menos una coincidencia)',-3.24,G,32)
  self.note('Con 23: 23/365≈6,30%, no 50,73%',-4.14,MU,27)
  self.caption('La respuesta se obtiene por el complemento','Multiplicamos probabilidades condicionales, no pares')
  self.wait(3.4)
 def curve(self):
  axes=Axes(x_range=[0,60,10],y_range=[0,1,0.25],x_length=6.65,y_length=6.7,axis_config={'include_tip':False,'color':MU,'stroke_width':2,'include_numbers':False}).move_to([.20,.82,0])
  self.bodyadd(axes)
  for n in [0,10,20,30,40,50,60]:self.bodyadd(tx(n,22,MU).next_to(axes.c2p(n,0),DOWN,buff=.13))
  for n in [0,.25,.5,.75,1]:self.bodyadd(tx(f'{int(100*n)}%',22,MU).next_to(axes.c2p(0,n),LEFT,buff=.10))
  self.bodyadd(tx('Personas n',25,WH,True).move_to([0,-3.25,0]))
  self.bodyadd(DashedLine(axes.c2p(0,.5),axes.c2p(60,.5),color=MU,stroke_width=2))
  self.caption('Probabilidad de al menos una coincidencia','La gráfica conecta valores de n enteros como guía')
  pts=[axes.c2p(n,float(p_any(n)))for n in range(1,61)]
  path=VMobject(stroke_color=CY,stroke_width=4).set_points_as_corners(pts).set_fill(opacity=0);self.body.add(path)
  marker=Dot(pts[0],radius=.13,color=A);self.add(marker)
  self.play(Create(path),MoveAlongPath(marker,path),run_time=3.4,rate_func=linear);self.remove(marker)
  for n,col in [(22,MU),(23,A),(57,G)]:
   p=axes.c2p(n,float(p_any(n)));self.bodyadd(Dot(p,radius=.13,color=col))
  p22=axes.c2p(22,float(p_any(22)));p23=axes.c2p(23,float(p_any(23)));p57=axes.c2p(57,float(p_any(57)))
  for n,p,col,dy in [(22,p22,MU,-.63),(23,p23,A,.71),(57,p57,G,-.65)]:
   label=tx(f'{n}: {pct(p_any(n))}',28,col,True).move_to(p+np.array([-1.05 if n==57 else 1.13,dy,0]));line=Line(p,label.get_center(),color=col,stroke_width=1.6);self.bodyadd(line, label)
   self.wait(.75)
  self.note('23 es el mínimo entero que supera 50%',-4.20,A,34);self.wait(2.0)
 def pigeon(self):
  grid=self.calendar_grid(center=np.array([0,1.34,0]),w=.34)
  self.bodyadd(tx('365 fechas posibles',34,WH,True).move_to([0,4.79,0]))
  self.caption('Principio del palomar','Si las primeras 365 fechas fueran distintas, la siguiente debe repetirse')
  # hypothetical all distinct case, fill entire real set of cells
  self.play(LaggedStart(*[s.animate.set_fill(CY,opacity=.82)for s in grid],lag_ratio=.006),run_time=2.0)
  self.note('365 personas: pueden ser todas distintas',-2.44,WH,31)
  p=grid[133].get_center();mark=RoundedRectangle(width=.57,height=.57,corner_radius=.07,stroke_width=4,stroke_color=R,fill_opacity=0).move_to(p)
  token=person(np.array([0,-3.40,0]),366,R,1.10);self.add(token);self.play(token.animate.move_to(p+DOWN*.24).scale(.34),run_time=1.0);self.remove(token);self.bodyadd(mark)
  self.play(grid[133].animate.set_fill(R,opacity=1),run_time=.4)
  self.note('366 personas: coincidencia segura',-3.50,A,37);self.note('100%',-4.51,A,60)
  self.wait(2.2)
  self.caption('23 → 50,73% · 57 → 99,01% · 366 → 100%','Modelo ideal: las probabilidades reales pueden cambiar','Cumpleaños equiprobables e independientes, sin 29/02')
  self.wait(3.25)
