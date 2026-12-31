from manim import *
from model import *
config.frame_width=9;config.frame_height=16
BG='#071A28';CY='#36E4DD';A='#FFC66D';WH='#F1FAFF';MU='#9CBBCB';RED='#FF7A90';GREEN='#88E8AD'
def tx(s,size=36,color=WH,b=False):
 t=Text(str(s),font='DejaVu Sans',font_size=size,color=color,weight='BOLD' if b else 'NORMAL')
 if t.width>8.05:t.scale_to_fit_width(8.05)
 return t
def sq(side=.65,color=CY):
 return Square(side_length=side,stroke_color=color,stroke_width=2.2,fill_color=color,fill_opacity=.20)
def rowgroup(txt,y,size=38,col=WH):
 return tx(txt,size,col,True).move_to([0,y,0])
class Base(Scene):
 def setup(self):
  self.camera.background_color=BG
  self.add(tx('INTELLECTA  /  MATEMÁTICA DISCRETA',20,MU).move_to([0,7.42,0]),Line([-4,7.05,0],[4,7.05,0],stroke_color=CY,stroke_width=2))
  self.body=VGroup()
 def header(self,title,question):
  self.head=tx(title,48,CY,True).move_to([0,6.35,0]);self.q=tx(question,34,WH).move_to([0,5.48,0]);self.add(self.head,self.q)
 def question(self,s):
  q=tx(s,33,WH).move_to(self.q);self.play(FadeOut(self.q),run_time=.12);self.play(FadeIn(q),run_time=.18);self.q=q
 def addbody(self,*objs):
  self.body.add(*objs);self.add(*objs)
 def fadebody(self):
  if len(self.body):self.play(FadeOut(self.body),run_time=.30)
  self.body=VGroup()
  if hasattr(self,'caption'):
   self.play(FadeOut(self.caption),run_time=.13);del self.caption
 def cap(self,*rows):
  g=VGroup(*[tx(row,36 if i==0 else 27,WH if i==0 else MU,i==0)for i,row in enumerate(rows)]).arrange(DOWN,buff=.2).move_to([0,-5.95,0])
  if hasattr(self,'caption'):self.play(FadeOut(self.caption),run_time=.12)
  self.play(FadeIn(g),run_time=.2);self.caption=g
 def line(self,s,y,size=36,color=WH,b=False):
  t=tx(s,size,color,b).move_to([0,y,0]);self.body.add(t);self.play(FadeIn(t,shift=UP*.12),run_time=.26);return t
 def replace(self,old,s,size=36,color=WH,b=False):
  new=tx(s,size,color,b).move_to(old);self.play(FadeOut(old),run_time=.11);self.play(FadeIn(new),run_time=.17);self.body.remove(old);self.body.add(new);return new
 def grid(self,nx,ny,side=.75,center=(0,1)):
  p=np.array([center[0],center[1],0]);return VGroup(*[sq(side).move_to(p+[(x-(nx-1)/2)*side,(y-(ny-1)/2)*side,0])for y in range(ny) for x in range(nx)])
 def factor_tree(self,n,facts):
  p=np.array([0,3.5,0]);root=tx(n,62,A,True).move_to(p);self.addbody(root)
  value=n
  for depth,f in enumerate(facts[:-1]):
   left=np.array([-2.8+depth*.22,2.05-depth*1.65,0]);right=np.array([1.25+depth*.65,2.05-depth*1.65,0])
   left=left+RIGHT*(depth*.6);right=right+LEFT*(depth*.48)
   lf=tx(f,50,CY,True).move_to(left);rf=tx(value//f,54,WH,True).move_to(right)
   l=Line(p+DOWN*.31,left+UP*.30,color=MU,stroke_width=3).set_fill(opacity=0);r=Line(p+DOWN*.31,right+UP*.30,color=MU,stroke_width=3).set_fill(opacity=0)
   self.body.add(l,r,lf,rf);self.play(Create(l),Create(r),FadeIn(lf),FadeIn(rf),run_time=.43)
   p=right;value//=f
 def rectbar(self,n,chunk,scale,y,col=CY):
  w=n*scale;h=.7;rect=Rectangle(width=w,height=h,stroke_color=col,stroke_width=3,fill_color=col,fill_opacity=.10).move_to([0,y,0]);self.addbody(rect)
  cuts=[]
  for x in range(chunk,n,chunk):
   q=Line([-w/2+x*scale,y-h/2,0],[-w/2+x*scale,y+h/2,0],color=A,stroke_width=4);cuts.append(q)
  self.body.add(*cuts);self.play(LaggedStart(*[Create(q)for q in cuts],lag_ratio=.1),run_time=.65)
  return rect
class EP118(Base):
 def construct(self):
  self.header('DIVISIBILIDAD · PRIMOS','¿Cuándo una cantidad se divide exactamente?')
  grid=self.grid(7,5,.79,(0,.8));self.addbody(grid,tx('35 unidades',45,CY,True).move_to([0,3.65,0]))
  self.cap('5 | 35: cinco filas de siete','35 = 5·7, resto cero')
  for i in range(5):
   group=VGroup(*list(grid)[i*7:(i+1)*7]);self.play(*[b.animate.set_fill(A,opacity=.54).set_stroke(A) for b in group],run_time=.24)
  self.cap('a | b ⇔ b = a·k, k ∈ ℤ','a ≠ 0 · también 21 | −84 porque −84=21·(−4)');self.wait(.7)
  self.fadebody();self.question('¿Por qué 13 es primo y 28 no?')
  dots=VGroup(*[sq(.63).move_to([(i-6)*.63,2.0,0]) for i in range(13)]);self.addbody(dots)
  self.play(*[d.animate.move_to([((i//2)-3)*1.07,.9+(i%2)*.72,0]) for i,d in enumerate(dots)],run_time=.55)
  dots[-1].set_fill(RED,opacity=.8).set_stroke(RED)
  self.cap('13 = 6·2 + 1: no divide 2','√13<4; quedan 2 y 3 para probar');self.wait(.5)
  self.play(*[d.animate.move_to([((i//3)-2)*1.45,.1+(i%3)*.72,0]) for i,d in enumerate(dots)],run_time=.55)
  self.cap('13 = 4·3 + 1: tampoco divide 3','13 tiene divisores positivos 1 y 13');self.wait(.55)
  self.fadebody();g=self.grid(7,4,.8,(0,.5));self.addbody(g);self.play(*[d.animate.set_fill(A,opacity=.45)for d in g],run_time=.55)
  self.cap('28 = 4·7: compuesto','7 es primo; 6=2·3 no. El 1 no es primo');self.wait(.65)
  self.fadebody();self.question('La factorización prima separa los bloques')
  self.factor_tree(84,[2,2,3,7]);self.cap('84 = 2²·3·7','Única salvo el orden de los factores');self.wait(.7)
  self.fadebody();self.factor_tree(126,[2,3,3,7]);self.cap('126 = 2·3²·7','Ejemplo de clase: 2·3·2 = 12 divisores positivos');self.wait(.7)
  self.fadebody();self.question('¿Una diferencia de cuadrados revela factores?')
  side=.68;g=self.grid(6,6,side,(-1.15,1.0));self.addbody(g)
  gone=g[-1];self.play(gone.animate.set_fill(RED,opacity=.95).set_stroke(RED),run_time=.32)
  self.cap('35 = 6² − 1²','Quitamos el cuadrado de lado 1')
  self.play(FadeOut(gone),run_time=.25);g.remove(gone)
  strip=VGroup(*list(g)[30:35]);orig=strip.get_center();newcol=np.array([-1.15+3.5*side,1.0-.5*side,0])
  # Move the strip clear of the remaining rectangle, then rotate outside it.
  park=np.array([2.65,orig[1],0]);self.play(strip.animate.move_to(park),run_time=.48)
  self.play(Rotate(strip,PI/2,about_point=park),run_time=.52)
  self.play(strip.animate.move_to([park[0],newcol[1],0]),run_time=.31)
  self.play(strip.animate.move_to(newcol),run_time=.43);self.play(g.animate.move_to([0,.66,0]),run_time=.32)
  self.cap('35 = (6−1)(6+1) = 5·7','Fermat: diferencia de cuadrados');self.wait(.65)
  self.fadebody();self.question('El mismo método, en un número de la clase')
  self.line('836.407.971 = 3³·7·4.425.439',4.45,30,MU);self.line('4.425.439',3.45,63,CY,True);self.line('a = ⌈√n⌉ = 2104',2.43,35,WH)
  rows=fermat(4425439)[2];text=None
  for a,b2,ok in rows:
   s=f'a={a}: a²−n={b2:,}'.replace(',','.')
   if text is None:text=self.line(s,1.25,42,A,True)
   else:text=self.replace(text,s,42,A,True)
   self.wait(.28)
  self.line('18.225 = 135²',-.1,41,GREEN,True)
  self.line('1973 · 2243 = 4.425.439',-1.38,36,WH,True);self.line('Factorización prima: 3³·7·1973·2243',-2.52,27,MU)
  self.cap('Fermat funciona bien con factores cercanos','No garantiza primos ni eficiencia general; RSA real usa otros tamaños');self.wait(1.75)
class EP119(Base):
 def construct(self):
  self.header('MCD Y MCM','¿Qué tamaño divide dos cantidades sin sobrantes?')
  scale=.079;self.addbody(tx('84',53,CY,True).move_to([0,3.5,0]),tx('60',53,CY,True).move_to([0,.3,0]))
  # show complete bars with muted internal divisions at frame 0
  for n,y in [(84,2.35),(60,-.85)]:
   w=n*scale;rect=Rectangle(width=w,height=.7,stroke_color=CY,stroke_width=3,fill_color=CY,fill_opacity=.12).move_to([0,y,0]);self.addbody(rect)
   cuts=[Line([-w/2+x*scale,y-.35,0],[-w/2+x*scale,y+.35,0],color=MU,stroke_width=2)for x in range(12,n,12)];self.addbody(*cuts)
  self.play(*[l.animate.set_color(A).set_stroke(width=4) for l in self.body if isinstance(l,Line)],run_time=.7)
  self.cap('12 divide a ambos: 84/12=7; 60/12=5','¿Por qué es además el mayor divisor común?');self.wait(.65)
  self.fadebody();self.question('Comparemos exponentes de cada primo')
  self.line('84 = 2²·3·7',3.6,46,CY,True);self.line('60 = 2²·3·5',2.6,46,WH,True)
  cols=[-2.25,-.75,.75,2.25];header=[tx(x,39,A,True).move_to([c,1.2,0])for x,c in zip([2,3,5,7],cols)]
  self.addbody(*header);self.addbody(tx('84',32,CY,True).move_to([-3.7,.35,0]),tx('60',32,CY,True).move_to([-3.7,-.65,0]))
  aa=[2,1,0,1];bb=[2,1,1,0]
  arr=[tx(x,39,WH,True).move_to([c,.35,0])for x,c in zip(aa,cols)];brr=[tx(x,39,WH,True).move_to([c,-.65,0])for x,c in zip(bb,cols)]
  self.addbody(*arr,*brr)
  self.cap('Primos ausentes: exponente 0','2, 3, 5, 7 son los únicos primos que intervienen')
  for mode in ['min','max']:
   vals=[(min if mode=='min' else max)(a,b) for a,b in zip(aa,bb)]
   marks=[];self.line('Mínimos' if mode=='min' else 'Máximos',-1.55,30,A,True)
   for i,val in enumerate(vals):
    pick=arr[i] if aa[i]==val else brr[i]
    mark=SurroundingRectangle(pick,color=A,buff=.12,stroke_width=3);out=tx(val,43,A,True).move_to([cols[i],-2.45,0]);self.body.add(mark,out);marks += [mark,out];self.play(Create(mark),FadeIn(out),run_time=.34)
   self.cap('MCD = 2²·3 = 12' if mode=='min' else 'MCM = 2²·3·5·7 = 420','Tomamos el menor exponente por primo' if mode=='min' else 'Tomamos el mayor exponente por primo')
   self.wait(.7)
   if mode=='min':
    m=self.body[-9]
    self.play(*[FadeOut(x)for x in marks],FadeOut(m),run_time=.24)
    self.body.remove(*marks,m)
  self.fadebody();self.question('El múltiplo común más pequeño')
  self.line('84 × 5 = 420',3.25,46,CY,True);self.rectbar(420,84,.0165,2.1)
  self.line('60 × 7 = 420',.3,46,WH,True);self.rectbar(420,60,.0165,-.85,WH)
  self.cap('MCD·MCM = |a·b|','12·420 = 84·60 = 5040');self.wait(1)
  self.fadebody();self.question('Corroboramos con un ejemplo de la clase')
  self.line('45 = 3²·5',3.45,44,CY,True);self.line('20 = 2²·5',2.38,44,WH,True)
  self.line('Divisores de 45: 1, 3, 5, 9, 15, 45',.9,26,MU)
  self.line('Divisores de 20: 1, 2, 4, 5, 10, 20',.0,26,MU)
  self.line('Comunes: 1 y 5',-1.3,40,A,True)
  self.cap('MCD(45,20)=5 · MCM(45,20)=180','MCM = 45·20/5 = 180');self.wait(1.6)
class EP120(Base):
 def construct(self):
  self.header('EUCLIDES','¿Por qué el resto conserva el MCD?')
  s=.082;x0=-84*s/2;y0=-1.9
  def box(x,y,w,h,col=MU,fill=0):
   return Rectangle(width=w*s,height=h*s,stroke_color=col,stroke_width=3.2,fill_color=col,fill_opacity=fill).move_to([x0+(x+w/2)*s,y0+(y+h/2)*s,0])
  frame=box(0,0,84,60,CY,0);self.addbody(frame)
  wlab=tx('84',40,CY,True).next_to(frame,UP,buff=.12);hlab=tx('60',37,CY,True).next_to(frame,LEFT,buff=.10);self.addbody(wlab,hlab)
  # Show the first quotient cut at frame zero; highlight the same geometry.
  cut=DashedLine([x0+60*s,y0,0],[x0+60*s,y0+60*s,0],color=MU,stroke_width=3).set_fill(opacity=0);lab1=tx('60',31,MU).move_to([x0+30*s,y0-.46,0]);lab2=tx('24',31,MU).move_to([x0+72*s,y0-.46,0]);self.addbody(cut,lab1,lab2)
  self.cap('a=bq+r; 0≤r<b, b>0','Rectángulo de lados 84 y 60, escala común')
  colors=[CY,A,GREEN];tiles_all,stages=tiles(84,60);rem=None
  for i,stage in enumerate(stages):
   if i==1:self.play(FadeOut(cut),FadeOut(lab1),FadeOut(lab2),run_time=.18);self.body.remove(cut,lab1,lab2)
   a,b,q,r=stage['a'],stage['b'],stage['q'],stage['r']
   self.cap(f'{a} = {b}·{q} + {r}',f'Par siguiente: ({b}, {r}) · MCD invariante')
   if rem is not None:self.play(FadeOut(rem),run_time=.2);self.body.remove(rem)
   for x,y,side in stage['cells']:
    cell=box(x,y,side,side,colors[i],.18);label=tx(str(side),28 if side>=24 else 20,colors[i],True).move_to(cell);self.body.add(cell,label);self.play(Create(cell),FadeIn(label),run_time=.35)
   rx,ry,rw,rh=stage['remainder']
   if rw and rh:
    rem=box(rx,ry,rw,rh,RED,.06);rem.set_stroke(width=5);self.body.add(rem);self.play(Create(rem),run_time=.28)
   else:rem=None
   self.wait(.35)
  self.cap('MCD(84,60) = 12','84·60 = 60² + 2·24² + 2·12²');self.wait(.85)
  self.fadebody();self.question('La representación geométrica no es otro algoritmo')
  self.line('84 = 60·1 + 24',3.3,45,CY,True)
  self.line('60 = 24·2 + 12',2.15,45,A,True)
  self.line('24 = 12·2 + 0',1.,45,GREEN,True)
  self.line('(84,60) → (60,24) → (24,12) → (12,0)',-.65,30,WH)
  self.cap('Restas repetidas = un paso de división','Los cuadrados agrupan q restas de la misma medida');self.wait(1)
  self.fadebody();self.question('¿Por qué son equivalentes los divisores?')
  self.line('a = bq + r',3.35,54,CY,True);self.line('r = a − bq',1.85,54,A,True)
  self.line('d|a y d|b   ⇒   d|r',.35,39,WH,True)
  self.line('d|b y d|r   ⇒   d|a',-.85,39,WH,True)
  self.cap('MCD(a,b) = MCD(b,r)','Los restos no negativos decrecen hasta llegar a cero');self.wait(.9)
  self.fadebody();self.question('División entera: también con dividendos negativos')
  self.line('−100 = (−15)·7 + 5',3.2,49,CY,True)
  x1=-3.3;x2=3.3;y=.8;self.addbody(Line([x1,y,0],[x2,y,0],color=MU,stroke_width=4))
  for val in [-105,-100,-98]:
   x=x1+(val+105)/7*(x2-x1);l=Line([x,y-.18,0],[x,y+.18,0],color=CY,stroke_width=3);lab=tx(str(val),32,WH).move_to([x,y-.67,0]);self.addbody(l,lab)
  p=np.array([x1,y,0]);target=np.array([x1+5/7*(x2-x1),y,0]);cursor=Dot(p,color=A,radius=.14);arrow=Arrow(p+UP*.45,target+UP*.45,buff=0,color=A,stroke_width=5);self.addbody(cursor);self.body.add(arrow);self.play(Create(arrow),cursor.animate.move_to(target),run_time=.7)
  self.cap('q=−15; resto r=5 (0≤5<7)','−100=(−14)·7−2 no es división euclídea');self.wait(.7)
  self.fadebody();self.question('Aplicación exacta del ejemplo de clase')
  for i,(a,b,q,r) in enumerate(euclid(84,30)[1]):self.line(f'{a} = {b}·{q} + {r}',3.1-i*1.22,45,[CY,A,GREEN][i],True);self.wait(.18)
  self.cap('MCD(84,30)=6','Último divisor no nulo, o último resto no nulo');self.wait(.85)
  self.fadebody();self.question('Euclides extendido: combinación lineal')
  for i,(a,b,q,r) in enumerate(euclid(1820,231)[1]):self.line(f'{a} = {b}·{q} + {r}',3.8-i*.92,35,[CY,A,GREEN,WH][i],True)
  self.line('7 = 203 − 7·28',-.4,32,A,True);self.line('7 = 8·1820 − 63·231',-1.55,39,GREEN,True)
  self.cap('Bézout: MCD = a·x + b·y','Ejemplo de clase: x=8, y=−63, MCD=7');self.wait(1.8)
