from manim import *
import itertools
from graphs import *
config.frame_width=9;config.frame_height=16
BG='#071A28';CY='#36E4DD';A='#FFC66D';WH='#F1FAFF';MU='#9CBBCB';RED='#FF7A90'
def tx(s,size=40,color=WH,weight='NORMAL'):
 t=Text(str(s),font='DejaVu Sans',font_size=size,color=color,weight=weight)
 if t.width>8.1:t.scale_to_fit_width(8.1)
 return t
def graph(pos,edges,prefix='v',directed=False,scale=1.,cy=.5):
 P={k:np.array([x*scale,y*scale+cy,0]) for k,(x,y) in pos.items()}
 D={k:Dot(p,radius=.105,color=CY) for k,p in P.items()}
 L={k:tx((prefix+str(k)) if prefix else str(k),24,MU).next_to(d,({2:DOWN,3:LEFT,4:LEFT,5:RIGHT,1:LEFT}.get(k,UP) if pos is direct else {5:DOWN,7:LEFT,8:RIGHT,6:LEFT}.get(k,UP) if pos is walk else DOWN if pos is multi and k==4 else UP),buff=(.57 if pos is walk and k==5 else .13)) for k,d in D.items()}
 lines={};ls=[];counter={}
 for i,(a,b) in enumerate(edges):
  key=tuple(sorted((a,b)));n=counter.get(key,0);counter[key]=n+1
  total=sum(tuple(sorted(e))==key for e in edges)
  p,q=P[a],P[b]
  if a==b:
   l=(CubicBezier(p,p+RIGHT*1.35+UP*.8,p+RIGHT*1.35+DOWN*.8,p+DOWN*.06,color=MU,stroke_width=3) if pos is multi else CubicBezier(p,p+LEFT*.9+UP*1.35,p+RIGHT*.9+UP*1.35,p+RIGHT*.06,color=MU,stroke_width=3))
   if directed:
    tip=Triangle(color=MU,fill_color=MU,fill_opacity=1,stroke_width=0).scale(.12).rotate(PI*.8).move_to(p+RIGHT*.16+UP*.16);l=VGroup(l,tip)
  elif total>1:
   ang= (0.55 if n==0 else -0.55 if n==1 else 0)
   if directed and a>b:ang=-ang
   l=ArcBetweenPoints(p,q,angle=ang,color=MU,stroke_width=3)
   if directed:l.add_tip(tip_length=.16)
  elif pos is multi and key==(5,7):
   l=ArcBetweenPoints(p,q,angle=1.15,color=MU,stroke_width=3)
  elif pos is walk and key in [(1,5),(4,6)]:
   l=ArcBetweenPoints(p,q,angle=(1.2 if key==(1,5) else -1.65),color=MU,stroke_width=3)
  else:
   l=Arrow(p,q,buff=.16,stroke_width=4,color=MU,max_tip_length_to_length_ratio=.14) if directed else Line(p,q,color=MU,stroke_width=3)
  # Edge paths must remain open, unfilled strokes. Directed tip subobjects keep
  # their solid arrowheads; only the path itself has zero fill.
  if isinstance(l,VGroup):l[0].set_fill(opacity=0,family=False)
  else:l.set_fill(opacity=0,family=False)
  lines[(a,b,i)]=l;ls.append(l)
 return VGroup(*ls,*D.values(),*L.values()),P,D,lines
class Base(Scene):
 def setup(self):
  self.camera.background_color=BG
  self.brand=tx('INTELLECTA  /  MATEMÁTICA DISCRETA',20,MU).move_to([0,7.42,0])
  self.add(self.brand,Line([-4,7.05,0],[4,7.05,0],color=CY,stroke_width=2))
 def header(self,title,question):
  self.head=tx(title,51,CY,'BOLD').move_to([0,6.35,0]); self.q=tx(question,34,WH).move_to([0,5.48,0]);self.add(self.head,self.q)
 def change(self,question):
  q=tx(question,34,WH).move_to(self.q);self.play(FadeOut(self.q),run_time=.12);self.play(FadeIn(q),run_time=.18);self.q=q
 def caption(self,*s,color=WH):
  cap=VGroup(*[tx(line,36 if i==0 else 29,color if i==0 else MU,'BOLD' if i==0 else 'NORMAL') for i,line in enumerate(s)]).arrange(DOWN,buff=.24).move_to([0,-5.7,0])
  if hasattr(self,'cap'):
   self.play(FadeOut(self.cap),run_time=.12);self.play(FadeIn(cap),run_time=.2)
  else:self.play(FadeIn(cap,shift=UP*.12),run_time=.32)
  self.cap=cap
 def showg(self,pos,E,prefix='v',directed=False,scale=1,cy=.3):
  self.g,self.P,self.D,self.L=graph(pos,E,prefix,directed,scale,cy)
  extras=list(self.g)[len(self.L):]
  # The complete graph is visible from frame zero. Its muted edges illuminate
  # progressively before the exact routes and incidence highlighting begin.
  for l in self.L.values():l.set_stroke(opacity=.62)
  self.add(*self.L.values(),*extras)
  self.play(LaggedStart(*[l.animate.set_stroke(opacity=1) for l in self.L.values()],lag_ratio=.045),run_time=.85)
 def clear_graph(self,*extras):
  self.play(FadeOut(self.g),*[FadeOut(x) for x in extras],*([FadeOut(self.cap)] if hasattr(self,'cap') else []),run_time=.4)
  if hasattr(self,'cap'):del self.cap
 def travel(self,route,dt=.28):
  tracer=Dot(self.P[route[0]],radius=.18,color=A);self.add(tracer);self.D[route[0]].set_color(A)
  used=set()
  for a,b in zip(route,route[1:]):
   key=tuple(sorted((a,b)));matches=[l for (x,y,_),l in self.L.items() if tuple(sorted((x,y)))==key];l=matches[0]
   c=RED if key in used else A
   # Follow actual drawn line geometry, not a straight cut through arc.
   trajectory=l.copy();trajectory.reverse_direction() if np.linalg.norm(trajectory.get_start()-self.P[a])>np.linalg.norm(trajectory.get_end()-self.P[a]) else None
   self.play(l.animate.set_color(c).set_stroke(width=6),MoveAlongPath(tracer,trajectory),self.D[b].animate.set_color(A),run_time=dt,rate_func=linear);used.add(key)
  self.remove(tracer)
 def reset(self):
  self.play(*[l.animate.set_color(MU).set_stroke(width=3) for l in self.L.values()],*[d.animate.set_color(CY) for d in self.D.values()],run_time=.4)
class EP100(Base):
 def construct(self):
  self.header('GRAFOS','¿Qué cuenta realmente un grado?')
  self.showg(simple,SE,scale=1.12)
  self.caption('10 vértices · 13 aristas','Grafo simple: sin lazos ni aristas paralelas')
  hot=[l for (a,b,_),l in self.L.items() if 1 in (a,b)]
  self.play(*[l.animate.set_color(A).set_stroke(width=6) for l in hot],self.D[1].animate.set_color(A),run_time=.9)
  self.caption('gr(v1) = 5','Cinco incidencias · v10 queda aislado');self.wait(.5)
  self.reset()
  for i,l in enumerate(self.L.values()):
   self.play(l.animate.set_color(A).set_stroke(width=4),run_time=.11)
  self.caption('Σ gr(v) = 2|E| = 26','Cada arista aporta dos incidencias');self.wait(1)
  self.clear_graph();self.change('¿Y si dos vértices se unen varias veces?')
  self.showg(multi,ME,'u',scale=1.12)
  self.caption('Multigrafo: 7 vértices · 12 aristas','Aristas paralelas y un lazo')
  self.play(*[l.animate.set_color(A).set_stroke(width=6) for (a,b,_),l in self.L.items() if 4 in (a,b)],self.D[4].animate.set_color(A),run_time=.7)
  self.caption('gr(u4) = 5','El lazo aporta dos incidencias');self.wait(1)
  self.clear_graph();self.change('La dirección cambia lo que contamos')
  self.showg(direct,DE,directed=True,scale=1.1)
  self.caption('Digrafo: 6 vértices · 9 arcos','gs = grado de salida · ge = grado de entrada')
  self.play(*[l.animate.set_color(A).set_stroke(width=5) for (a,b,_),l in self.L.items() if a==1],self.D[1].animate.set_color(A),run_time=.6)
  self.caption('gs(v1)=2 · ge(v1)=0','Σ gs(v) = Σ ge(v) = |E|');self.wait(1.2)
  self.clear_graph();self.change('¿Tener igual grado implica conectividad?')
  self.showg(reg,RE,scale=1.03)
  self.play(*[l.animate.set_color(A).set_stroke(width=5) for l in self.L.values()],run_time=.7)
  self.caption('2-regular: todos los grados son 2','Puede no ser conexo: dos componentes');self.wait(1.25)
  self.clear_graph();self.change('Todos conectados: ¿cuántas aristas?')
  pos=complete
  self.showg(pos,list(itertools.combinations(pos,2)),scale=1.)
  self.caption('K5: 10 aristas · 4-regular','Kn: |E| = n(n−1)/2');self.wait(1.2)
  self.clear_graph();self.change('Dos grupos: conexiones cruzadas')
  pos=bipart
  self.showg(pos,list(itertools.product(range(1,5),range(5,8))))
  self.play(*[self.D[i].animate.set_color(A) for i in range(5,8)],run_time=.5)
  self.caption('K4,3: 7 vértices · 12 aristas','Bipartito completo: |E| = n1 · n2');self.wait(2)
class EP101(Base):
 def construct(self):
  self.header('CAMINOS Y EULER','¿Podés recorrer sin repetir una arista?')
  self.showg(euler,EE,scale=1.05)
  self.caption('Seis aristas, un único trazo','Repetir vértices sí está permitido')
  self.travel(ER,.31)
  self.caption('¡6 de 6 aristas recorridas!','v5 → v1 → v2 → v3 → v4 → v1 → v3');self.wait(.7)
  self.clear_graph();self.change('Camino, recorrido y camino simple')
  self.showg(walk,WE,scale=1.08)
  for route,txt,sub in zip(routes[:3],['C1: camino simple','C2: NO es recorrido','C3: recorrido, no camino simple'],['No repite vértices ni aristas','Repite la arista {v7,v8}','Repite v5, pero no aristas']):
   self.caption(txt,sub);self.travel(route,.24);self.wait(.6);self.reset()
  self.caption('C4: circuito, no ciclo','Cierra y no repite aristas; repite v5');self.travel(routes[3],.25);self.wait(.6);self.reset()
  self.caption('C5: ciclo','Camino simple cerrado');self.travel(routes[4],.25);self.wait(.6);self.reset()
  self.change('¿Cuál es el camino más corto?')
  self.caption('d(v1,v3) = 3','Una ruta mínima: v1 → v5 → v4 → v3');self.travel([1,5,4,3],.43);self.wait(.9)
  self.clear_graph();self.change('La clave de Euler: el grado impar')
  self.showg(euler,EE,scale=1.05)
  self.play(*[self.D[i].animate.set_color(A).scale(1.6) for i in [3,5]],run_time=.6);self.caption('2 impares: camino euleriano abierto','Grafo conexo sin vértices aislados');self.wait(1)
  self.clear_graph();self.showg(bad,BE,scale=1.05)
  self.play(*[self.D[i].animate.set_color(RED).scale(1.5) for i in [1,2,3,4]],run_time=.6)
  self.caption('4 impares: no existe camino euleriano','Tampoco circuito euleriano');self.wait(1)
  self.clear_graph();self.change('¿Cuándo es posible regresar al inicio?')
  self.showg(walk,WE,scale=1.08)
  # Extract actual course cycle C5 as an explicit subgraph, not a new example.
  c5=set(tuple(sorted(e)) for e in zip(routes[4],routes[4][1:]))
  self.play(*[l.animate.set_stroke(opacity=.08) for (a,b,_),l in self.L.items() if tuple(sorted((a,b))) not in c5],*[d.animate.set_opacity(.08) for i,d in self.D.items() if i not in routes[4]],run_time=.5)
  self.caption('0 impares: circuito euleriano','En el subgrafo C5, todos tienen grado 2');self.travel(routes[4],.32);self.caption('Regla: conectividad + paridad','Los vértices no aislados deben estar conectados');self.wait(2)
class EP102(Base):
 def construct(self):
  self.header('HAMILTON','¿Podés visitar todos los vértices una vez?')
  self.showg(ham,HE,prefix='',scale=1.05)
  self.caption('Dodecaedro: 20 vértices · 30 aristas','No hace falta usar todas las aristas')
  self.travel(HC,.19)
  self.caption('20 vértices visitados; vuelta al origen','Ciclo hamiltoniano: 20 aristas usadas');self.wait(1)
  self.reset();self.change('¿Y si no regresamos al primer vértice?')
  self.travel(HP,.19)
  self.caption('Camino hamiltoniano: 19 aristas','20 vértices distintos, sin cerrar');self.wait(1.2)
  self.clear_graph();self.change('Euler recorre aristas; Hamilton vértices')
  self.showg(euler,EE,scale=1.04);self.caption('Euler: seis aristas','Se repite v1');self.travel(ER,.3);self.wait(.5);self.reset()
  self.caption('Hamilton: cinco vértices','Ruta: v5 → v1 → v2 → v3 → v4');self.travel([5,1,2,3,4],.3);self.wait(1)
  self.clear_graph();self.change('¿Alcanza con que todos tengan grado ≥ 2?')
  self.showg(bad,BE,scale=1.05)
  # This course graph has a Hamilton cycle: show actual path and compare dodecahedron.
  self.caption('Este ejemplo sí tiene ciclo','v1 → v5 → v2 → v6 → v3 → v4 → v1')
  self.travel([1,5,2,6,3,4,1],.29);self.wait(.5)
  self.clear_graph();self.change('No alcanza en general: un cuello de botella')
  # The general counterexample is labelled as theorem illustration, not course worked example.
  bow={1:(-3,2),2:(-3,-1.7),3:(0,0),4:(3,2),5:(3,-1.7)}
  self.showg(bow,[(1,2),(1,3),(2,3),(3,4),(4,5),(3,5)],scale=1)
  self.caption('Todos tienen grado ≥ 2','Pero v3 es articulación: al quitarlo se separan')
  self.play(self.D[3].animate.set_color(RED).scale(2),*[l.animate.set_stroke(opacity=.15) for (a,b,_),l in self.L.items() if 3 in (a,b)],run_time=.8)
  self.caption('Sin ciclo hamiltoniano','Para cerrar tendría que repetirse v3');self.wait(1)
  self.clear_graph();self.change('Una garantía suficiente: teorema de Dirac')
  pos=complete
  self.showg(pos,list(itertools.combinations(pos,2)))
  self.caption('δ(G) ≥ n/2 ⇒ hay ciclo hamiltoniano','Grafo simple con n ≥ 3: condición suficiente')
  self.travel([1,2,3,4,5,1],.27)
  self.caption('No es condición necesaria','El dodecaedro tiene δ=3 < 10 y sí tiene ciclo');self.wait(2)
