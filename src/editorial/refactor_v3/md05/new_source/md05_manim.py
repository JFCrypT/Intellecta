from manim import *
from model import *
config.frame_width=9;config.frame_height=16
BG='#071A28';CY='#36E4DD';A='#FFC66D';WH='#F1FAFF';MU='#9CBBCB';RED='#FF7A90';GREEN='#8BEC9E'
def tx(s,size=36,color=WH,b=False):
 t=Text(str(s),font='DejaVu Sans',font_size=size,color=color,weight='BOLD' if b else 'NORMAL')
 if t.width>8.05:t.scale_to_fit_width(8.05)
 return t
def graph(pos,edges,prefix='v',directed=False,scale=1.,cy=.8):
 P={k:np.array([x*scale,y*scale+cy,0]) for k,(x,y) in pos.items()}
 dots={k:Dot(p,radius=.105,color=CY) for k,p in P.items()};labs={}
 for k,d in dots.items():
  # Small explicit labels; avoid vertical edges/parent labels in ordered tree.
  off=RIGHT if pos in (B,DFS,BFS) and k in (3,4,6,7,8,9,10,11) else UP
  labs[k]=tx(prefix+str(k),23,MU).next_to(d,off,buff=.10)
 ls={}
 for u,v in edges:
  l=Arrow(P[u],P[v],buff=.13,stroke_width=3.4,color=MU,max_tip_length_to_length_ratio=.13) if directed else Line(P[u],P[v],color=MU,stroke_width=3.2)
  l.set_fill(opacity=0,family=False);ls[frozenset([u,v])]=l
 return P,dots,labs,ls
class Base(Scene):
 def setup(self):
  self.camera.background_color=BG
  self.add(tx('INTELLECTA  /  MATEMÁTICA DISCRETA',20,MU).move_to([0,7.42,0]),Line([-4,7.05,0],[4,7.05,0],color=CY,stroke_width=2))
 def header(self,title,q):
  self.h=tx(title,50,CY,True).move_to([0,6.35,0]);self.q=tx(q,34,WH).move_to([0,5.48,0]);self.add(self.h,self.q)
 def change(self,q):
  n=tx(q,34,WH).move_to(self.q);self.play(FadeOut(self.q),run_time=.12);self.play(FadeIn(n),run_time=.18);self.q=n
 def cap(self,*rows):
  a=VGroup(*[tx(row,36 if i==0 else 27,WH if i==0 else MU,i==0) for i,row in enumerate(rows)]).arrange(DOWN,buff=.2).move_to([0,-5.81,0])
  if hasattr(self,'cv'):self.play(FadeOut(self.cv),run_time=.12)
  self.play(FadeIn(a),run_time=.20);self.cv=a
 def setnote(self,s,y=-3.65,color=A):
  a=tx(s,28,color,True).move_to([0,y,0]);old=getattr(self,'note',None)
  if old:self.remove(old)
  self.add(a);self.note=a
 def setorder(self,s,y=-4.36,color=MU):
  a=tx(s,26,color).move_to([0,y,0]);old=getattr(self,'orderline',None)
  if old:self.remove(old)
  self.add(a);self.orderline=a
 def showg(self,pos,E,prefix='v',directed=False,scale=1.,cy=.8):
  self.P,self.D,self.LA,self.L=graph(pos,E,prefix,directed,scale,cy)
  self.g=VGroup(*self.L.values(),*self.D.values(),*self.LA.values())
  for l in self.L.values():l.set_stroke(opacity=.66)
  self.add(self.g)
  self.play(LaggedStart(*[l.animate.set_stroke(opacity=1) for l in self.L.values()],lag_ratio=.05),run_time=.65)
 def clear(self):
  extra=[getattr(self,k) for k in ('cv','note','orderline') if hasattr(self,k)]
  self.play(FadeOut(self.g),*[FadeOut(x) for x in extra],run_time=.32)
  for k in ('cv','note','orderline'):
   if hasattr(self,k):delattr(self,k)
 def highlight(self,ed,color=A,op=1,width=5):
  keys=set(frozenset(e) for e in ed)
  self.play(*[l.animate.set_color(color).set_stroke(width=width,opacity=op) for k,l in self.L.items() if k in keys],run_time=.48)
 def travel(self,rt,dt=.25,color=A,paint=True):
  m=Dot(self.P[rt[0]],radius=.15,color=color);self.add(m)
  for u,v in zip(rt,rt[1:]):
   es=self.L[frozenset((u,v))];an=[m.animate.move_to(self.P[v])]
   if paint:an.append(es.animate.set_color(color).set_stroke(width=5,opacity=1))
   self.play(*an,run_time=dt,rate_func=linear)
  self.remove(m)
 def selecttree(self,ed):
  keys=set(frozenset(e) for e in ed)
  self.play(*[l.animate.set_color(A if k in keys else MU).set_stroke(width=5 if k in keys else 3,opacity=1 if k in keys else .1) for k,l in self.L.items()],run_time=.62)
class EP112(Base):
 def construct(self):
  self.header('ÁRBOLES Y BOSQUES','¿Cómo conectás todo con lo mínimo?')
  self.showg(T,TE,scale=1.0,cy=.9)
  self.cap('8 vértices, 7 aristas','Conexo y sin ciclos: es un árbol')
  self.travel([5,4,7,8,1,6],.31)
  self.cap('Un único camino simple','Entre cualquier par de vértices');self.wait(.5)
  self.change('¿Qué pasa si cortamos una sola arista?')
  k=frozenset((4,7));self.play(self.L[k].animate.set_color(RED).set_stroke(width=6),run_time=.35);self.play(self.L[k].animate.set_stroke(opacity=0),run_time=.4)
  self.play(*[self.D[v].animate.set_color(RED) for v in (2,4,5)],*[self.D[v].animate.set_color(A) for v in (1,3,6,7,8)],run_time=.5)
  self.cap('Dos componentes: 8 − 2 = 6 aristas','Cada arista de un árbol es un puente');self.wait(.7)
  self.change('Ahora restauramos y agregamos una conexión')
  self.play(self.L[k].animate.set_color(MU).set_stroke(width=3.2,opacity=1),*[d.animate.set_color(CY) for d in self.D.values()],run_time=.35)
  l=Line(self.P[5],self.P[6],color=RED,stroke_width=5).set_fill(opacity=0);self.L[frozenset((5,6))]=l;self.g.add(l);self.play(Create(l),run_time=.4)
  self.travel(CYCLE,.24)
  self.cap('Aparece exactamente un ciclo','v4 → v5 → v6 → v1 → v8 → v7 → v4');self.wait(.9)
  self.clear();self.change('¿Alcanza con tener n − 1 aristas?')
  self.showg(N,NE,scale=1.0,cy=.85);self.travel([7,5,8,3,7],.25,color=RED)
  self.cap('9 vértices, 8 aristas: NO es árbol','No es conexo y contiene un ciclo');self.wait(.9)
  self.clear();self.change('Un bosque: varias componentes sin ciclos')
  self.showg(F,FE,scale=.99,cy=.65)
  self.play(*[self.D[v].animate.set_color(A) for v in range(1,9)],*[self.D[v].animate.set_color(GREEN) for v in range(9,16)],run_time=.55)
  self.cap('15 vértices, 13 aristas, 2 componentes','Cada componente es un árbol: m = n − c');self.wait(.7)
  self.clear();self.change('Elegí v8 como raíz: aparecen los niveles')
  self.showg(R,RE,directed=True,scale=1.02,cy=.9)
  for d,layer in enumerate([[8],[1,7],[3,6,4],[5,2]]):
   self.setnote('Nivel '+str(d),-3.1)
   self.play(*[self.D[v].animate.set_color(A).scale(1.35) for v in layer],run_time=.45)
  self.cap('Altura = 3 · raíz v8','Hojas: v3, v6, v5, v2 · los demás son internos');self.wait(.8)
  self.clear();self.change('Un grafo conexo admite árbol recubridor')
  self.showg(G,GE,prefix='',scale=.97,cy=.8)
  self.cap('Grafo original: 10 vértices y 16 aristas','El recubridor conecta todos, sin ciclos')
  self.selecttree(GT1);self.cap('Árbol recubridor 1: 9 aristas','Conserva todos los vértices');self.wait(.65)
  self.selecttree(GT2);self.cap('Árbol recubridor 2: 9 aristas','Puede haber más de un árbol recubridor');self.wait(1.5)
class EP113(Base):
 def construct(self):
  self.header('ÁRBOLES M-ARIOS','¿Cuánto crece un árbol por nivel?')
  self.showg(M,ME,prefix='',scale=1.,cy=.9)
  self.cap('3-ario lleno: 13 vértices, 9 hojas','Cada nodo interno tiene exactamente tres hijos')
  for u in [1,4,3,2]:
   es=[(a,b) for a,b in ME if a==u];self.highlight(es)
  self.cap('V = mR + 1 = 3·4 + 1 = 13','H = (m−1)R + 1 = 9 hojas');self.wait(.85)
  self.clear();self.change('M-ario no significa necesariamente lleno')
  self.showg(M11,ME11,prefix='',scale=1.,cy=.9)
  self.highlight([(4,11)],RED)
  self.cap('3-ario, pero no lleno','El nodo 4 tiene un único hijo; como máximo m=3');self.wait(1.1)
  self.clear();self.change('Caso binario: como máximo 2 hijos')
  self.showg(B,BE,prefix='',scale=.97,cy=.9)
  self.highlight([(3,6)]);self.cap('10 vértices · altura h=3','Nodo 3 tiene un hijo y sigue siendo binario');self.wait(.9)
  self.clear();self.change('¿Cuántas hojas caben en altura h?')
  self.showg(PER,PERE,scale=1.,cy=.7)
  self.play(*[self.D[k].animate.set_color(A).scale(1.2) for k in range(8,16)],run_time=.65)
  self.cap('Binario completo: 8 hojas y h=3','H ≤ mʰ; h ≥ ⌈logₘ(H)⌉');self.wait(1.1)
  self.clear();self.change('Balanceado según la convención de clase')
  self.showg(U,UE,scale=1.,cy=.7)
  self.play(self.D[3].animate.set_color(RED).scale(1.4),self.D[8].animate.set_color(A).scale(1.4),self.D[9].animate.set_color(A).scale(1.4),run_time=.5)
  self.cap('NO balanceado: hojas en niveles 2 y 4','h=4; exige todas las hojas en h o h−1');self.wait(1)
  self.clear();self.showg(V,VE,scale=1.,cy=.7)
  self.play(*[self.D[k].animate.set_color(A).scale(1.23) for k in [8,9,10,11,12]],run_time=.5)
  self.cap('Sí balanceado: hojas en nivel 4','No necesariamente lleno (ni criterio AVL)');self.wait(.85)
  self.clear();self.showg(M,ME,prefix='',scale=1.,cy=.8)
  self.play(*[self.D[k].animate.set_color(A).scale(1.2) for k in range(5,14)],run_time=.55)
  self.cap('Lleno y balanceado: h=⌈logₘ H⌉','m=3; H=9 ⇒ h=2');self.wait(1.8)
class EP114(Base):
 def fmt(self,ls):return ' '.join(str(v) for v in ls) if ls else 'vacía'
 def search(self,pos,E,method,first=False):
  self.showg(pos,E,scale=1.,cy=1.3);self.D[1].set_color(A)
  self.setnote(('Cola FIFO' if method=='BFS' else 'Pila')+': 1')
  self.setorder('Descubiertos: 1')
  seen,p,events=(bfs if method=='BFS' else dfs)(pos,E,1)
  self.cap('BFS: explorar vecinos por niveles' if method=='BFS' else 'DFS: profundizar y retroceder','Vecinos ordenados por número · raíz v1')
  for typ,u,v,front,visited in events:
   self.setnote(('Cola: ' if method=='BFS' else 'Pila: ')+self.fmt(front))
   self.setorder('Descubiertos: '+self.fmt(visited))
   if typ=='discover':
    k=frozenset((u,v));cursor=Dot(self.P[u],radius=.15,color=A);self.add(cursor)
    self.play(cursor.animate.move_to(self.P[v]),self.L[k].animate.set_color(A).set_stroke(width=5),self.D[v].animate.set_color(A),run_time=.26,rate_func=linear);self.remove(cursor)
   elif typ=='pop':self.play(Indicate(self.D[u],color=GREEN,scale_factor=1.5),run_time=.18)
   elif v is not None:self.travel([u,v],.18,color=RED,paint=False)
  self.selecttree([(u,v) for v,u in p.items() if u is not None])
  self.cap('11 vértices · 10 aristas recubridoras','BFS: distancias mínimas sin pesos' if method=='BFS' else 'DFS no garantiza la ruta de menor longitud');self.wait(.7)
  return p
 def traverse(self,method,caption):
  self.showg(B,BE,prefix='',scale=.98,cy=1.0)
  self.cap(caption,'Binario ordenado: 6 es hijo izquierdo de 3')
  seq=order(1,method);vis=[];cur=1
  self.setnote('Cursor: 1')
  for target in seq:
   r=route(B,BE,cur,target)
   if len(r)>1:self.travel(r,.145,color=CY,paint=False)
   self.play(self.D[target].animate.set_color(A).scale(1.15),run_time=.17)
   vis.append(target);self.setorder('Procesados: '+self.fmt(vis));self.setnote('Procesar: '+str(target));cur=target
  self.wait(.75)
 def construct(self):
  self.header('BFS Y DFS','¿Explorar por niveles o hasta el fondo?')
  p=self.search(BFS,BFSE,'BFS')
  self.clear();self.change('Profundidad: grafo del segundo ejemplo de clase')
  self.search(DFS,DFSE,'DFS')
  self.clear();self.change('Mismo grafo BFS: ¿mismo árbol?')
  self.showg(BFS,BFSE,scale=1.,cy=1.15)
  self.selecttree([(u,v) for v,u in p.items() if u is not None]);self.cap('Recubridor de BFS','En el grafo original del ejemplo de anchura');self.wait(.5)
  _,p2,_=dfs(BFS,BFSE,1);self.selecttree([(u,v) for v,u in p2.items() if u is not None])
  self.cap('Recubridor DFS diferente','El orden de vecinos también puede alterar el árbol');self.wait(.6)
  self.clear();self.change('Tres formas de procesar un árbol binario')
  self.traverse('pre','Preorden: raíz → izquierda → derecha')
  self.clear();self.traverse('in','Inorden: izquierda → raíz → derecha')
  self.clear();self.traverse('post','Postorden: izquierda → derecha → raíz')
  self.cap('BFS y DFS: O(V + E)','Con listas de adyacencia; sin contar ordenamiento');self.wait(1.5)
