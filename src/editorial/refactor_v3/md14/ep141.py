from md_common import *
class EP141(MD):
 ep='EP141';sub='ORDENAMIENTO POR BURBUJA'
 def sorting(self):
  vals=[5,2,4,1,3];positions=np.linspace(-2.8,2.8,5);state={v:ValueTracker(positions[i]) for i,v in enumerate(vals)};lift={v:ValueTracker(0)for v in vals}
  fixed=set();active=set();base=-1.5
  def draw():
   g=VGroup()
   for v in sorted(state):
    x=state[v].get_value();y=base+lift[v].get_value();col=A if v in active else G if v in fixed else C
    h=.66*v;g.add(Rectangle(width=.94,height=h,color=col,fill_color=col,fill_opacity=.35,stroke_width=2).move_to([x,y+h/2,0]),Lb(str(v),x,y+h+.27,38,W))
   return g
  bars=always_redraw(draw);self.add(bars,Line([-3.45,base,0],[3.45,base,0],color=D))
  cnt=VGroup(line('Comparaciones: 0   Cambios: 0',3.18,37,W),line('Pase 1 de 4',2.46,31,M))
  detail=line('Comparar de derecha a izquierda',-2.7,33,A);self.add(cnt,detail)
  total=swaps=0
  for i in range(4):
   self.play(Transform(cnt[1],line(f'Pase {i+1} de 4',2.46,31,M)),run_time=.25)
   for j in range(4,i,-1):
    a,b=vals[j-1],vals[j];active.update([a,b]);total+=1;changed=b<a
    self.play(Transform(cnt[0],line(f'Comparaciones: {total}   Cambios: {swaps}',3.18,37,W)),Transform(detail,line(f'{b} '+('<' if changed else '≥')+f' {a}  → '+('intercambiar' if changed else 'conservar'),-2.7,33,A)),run_time=.36)
    if changed:
     self.play(lift[b].animate.set_value(.42),run_time=.16)
     self.play(state[a].animate.set_value(positions[j]),state[b].animate.set_value(positions[j-1]),run_time=.60,rate_func=smooth)
     self.play(lift[b].animate.set_value(0),run_time=.16)
     vals[j-1],vals[j]=b,a;swaps+=1
     self.play(Transform(cnt[0],line(f'Comparaciones: {total}   Cambios: {swaps}',3.18,37,W)),run_time=.28)
    else:self.wait(.35)
    active.clear()
   fixed.add(vals[i])
   self.play(Transform(detail,line(f'Posición {i+1} fijada: {vals[i]}',-2.7,34,G)),run_time=.45);self.wait(.5)
  fixed.add(vals[-1]);assert vals==[1,2,3,4,5] and (total,swaps)==(10,7)
  self.play(Transform(detail,line('Ordenado: 10 comparaciones, 7 cambios',-2.7,34,G)),run_time=.45)
  self.add(line('Cian: pendientes · Ámbar: se comparan · Verde: fijos',-4.0,26,M));self.wait(2.5)
 def construct(self):
  self.start()
  self.cut(title('¿Cuánto cuesta ordenar por vecinos?','Mirá cómo el mínimo sube al inicio'),line('5   2   4   1   3',3.6,52,A),line('¿10 comparaciones o 7 intercambios?',2.15,33,W))
  for i,v in enumerate([5,2,4,1,3]):
   x=-2.8+1.4*i;self.add(Rectangle(width=.9,height=.62*v,stroke_color=C,fill_color=C,fill_opacity=.35).move_to([x,-2.2+.31*v,0]),Lb(str(v),x,-2.2+.62*v+.26,35,W))
  self.add(footer('No son la misma operación.',-4.5,A));self.wait(2.8)
  self.cut(title('Burbuja derecha → izquierda','Cada comparación se ve en tiempo real'))
  self.sorting()
  self.cut(title('¿Qué hace cada bucle?','Versión de pases completos'),tag('i = 1,…,n−1   ·   j = n,…,i+1'))
  self.add(line('Si L[j] < L[j−1]: intercambiar',2.75,33,C))
  rows=[(4,'1er pase'),(3,'2º pase'),(2,'3er pase'),(1,'4º pase')]
  for k,(n,l) in enumerate(rows):
   y=1.5-k*1.15;self.add(Lb(l,-2.6,y,30,M))
   boxes=[Square(side_length=.66,color=A,fill_opacity=.25).move_to([-1.2+j*.85,y,0])for j in range(n)]
   self.play(LaggedStart(*[FadeIn(x,scale=.8) for x in boxes],lag_ratio=.20),run_time=.55);self.add(Lb(str(n),3.1,y,34,W))
  self.add(line('T(5)=4+3+2+1=10',-3.6,44,C));self.wait(2.4)
  self.cut(title('Regancho: ¿y para diez datos?','Contá comparaciones, no intercambios'),tag('T(n)=T(n−1)+n−1; T(1)=0'))
  triangle=VGroup()
  for row in range(1,10):
   dots=VGroup(*[Dot([-3.28+col*.70,3.0-row*.52,0],radius=.12,color=C)for col in range(row)])
   self.play(FadeIn(dots,shift=DOWN*.1),run_time=.20);triangle.add(dots)
  self.add(line('1 + 2 + … + 9 = 45',-2.5,39,A),line('T(n)=n(n−1)/2',-3.55,53,C),footer('Pases completos: Θ(n²), también O(n²).',-5,W));self.wait(3.25)
  self.cut(title('¿Y si ya está ordenado?','Comparaciones ≠ intercambios'),tag('Pases fijos: T(n) no cambia.'))
  flow(self,[('Lista ordenada','0 intercambios'),('Lista inversa','n(n−1)/2 intercambios'),('Parada anticipada','Mejor caso Θ(n), si no hay swaps')],ys=(2.1,.5,-1.1))
  self.add(line('Peor caso Θ(n²) en ambas variantes.',-3.8,32,C),footer('Sin parada anticipada: Θ(n²) incluso ordenada.',-4.8,W));self.wait(3.0)
  self.close()
