from manim import *
from model import *
config.frame_width=9;config.frame_height=16
BG='#071A28';CY='#36E4DD';A='#FFC66D';WH='#F1FAFF';MU='#9CBBCB';R='#FF7A90';G='#88E8AD';EDGE='#7896A4'
def tx(s,size=36,color=WH,b=False):
 t=Text(str(s),font='DejaVu Sans',font_size=size,color=color,weight='BOLD' if b else 'NORMAL')
 if t.width>8.05:t.scale_to_fit_width(8.05)
 return t
def card(s,p,col=CY,w=.95,h=.77,sz=34):
 return VGroup(RoundedRectangle(width=w,height=h,corner_radius=.10,stroke_color=col,stroke_width=2,fill_color=BG,fill_opacity=.95).move_to(p),tx(s,sz,col,True).move_to(p))
class Base(Scene):
 def setup(self):
  self.camera.background_color=BG;self.body=VGroup()
  self.add(tx('INTELLECTA  /  MATEMÁTICA DISCRETA',20,MU).move_to([0,7.42,0]),Line([-4,7.05,0],[4,7.05,0],color=CY,stroke_width=2))
 def header(self,title,q):
  self.add(tx(title,48,CY,True).move_to([0,6.35,0]));self.q=tx(q,32,WH).move_to([0,5.48,0]);self.add(self.q)
 def question(self,s):
  n=tx(s,32,WH).move_to(self.q);self.play(FadeOut(self.q),run_time=.12);self.play(FadeIn(n),run_time=.12);self.q=n
 def cap(self,*rows):
  g=VGroup(*[tx(s,35 if i==0 else 26,WH if i==0 else MU,i==0)for i,s in enumerate(rows)]).arrange(DOWN,buff=.19).move_to([0,-6.08,0])
  if hasattr(self,'caption'):self.remove(self.caption)
  self.add(g);self.caption=g
 def bodyadd(self,*m):self.body.add(*m);self.add(*m)
 def clean(self):
  self.play(FadeOut(self.body),*([FadeOut(self.caption)] if hasattr(self,'caption')else []),run_time=.22);self.body=VGroup()
  if hasattr(self,'caption'):del self.caption
 def edgepath(self,p,q,bidir=False):
  rr=.56
  if np.linalg.norm(p-q)<.01:
   start=p+np.array([-.36,-.43,0]);end=p+np.array([.36,-.43,0]);path=CubicBezier(start,p+[-1.30,-1.92,0],p+[1.30,-1.92,0],end);lab=path.point_from_proportion(.5)+DOWN*.35
  else:
   v=q-p;u=v/np.linalg.norm(v);perp=np.array([-u[1],u[0],0]);bend=.82 if bidir else 0
   w=(u+(.50 if bidir else 0)*perp);w=w/np.linalg.norm(w);z=(-u+(.50 if bidir else 0)*perp);z=z/np.linalg.norm(z)
   start=p+rr*w;end=q+rr*z
   path=CubicBezier(start,start+(end-start)*.33+perp*bend,end-(end-start)*.33+perp*bend,end);lab=path.point_from_proportion(.50)+perp*.31
  path.set_stroke(EDGE,width=3,opacity=.92).set_fill(opacity=0)
  tip=Arrow(path.point_from_proportion(.91),path.get_end(),buff=0,color=EDGE,stroke_width=2,max_tip_length_to_length_ratio=.72,max_stroke_width_to_length_ratio=8)
  return path,tip,lab
 def graph(self,T,start,final,positions=None,output=None,mealy=None,nfa=False,labels=None):
  names=list(T)
  if positions is None:
   xs=np.linspace(-2.65,2.65,len(names));positions={q:np.array([x,1.98,0])for q,x in zip(names,xs)}
  else:positions={q:np.array(v,float)for q,v in positions.items()}
  self.pos=positions;self.edges={};self.nodes={}
  groups={}
  for q in names:
   for sym,to in T[q].items():
    dest=to if nfa else {to}
    for d in dest:groups.setdefault((q,d),[]).append(sym)
  for (q,d),symbols in sorted(groups.items()):
   p,tip,lab=self.edgepath(positions[q],positions[d],q!=d and (d,q)in groups)
   ls=','.join(s+'/'+str(mealy[q,s])if mealy else s for s in symbols)
   # place labels on opaque tabs to avoid line running over text
   t=tx(ls,27,WH,True).move_to(lab)
   pad=RoundedRectangle(width=t.width+.15,height=t.height+.11,corner_radius=.06,stroke_width=0,fill_color=BG,fill_opacity=.94).move_to(t);self.bodyadd(p,tip,pad,t)
   for s in symbols:self.edges[q,s,d]=(p,tip,t)
  for q in names:
   c=Circle(radius=.56,color=CY,stroke_width=3,fill_color=BG,fill_opacity=1).move_to(positions[q]);obj=VGroup(c)
   if q in final:obj.add(Circle(radius=.46,color=CY,stroke_width=2,fill_opacity=0).move_to(positions[q]))
   if output is not None:obj.add(tx(fmt(q),30,WH,True).move_to(positions[q]+UP*.18),Line(positions[q]+LEFT*.40,positions[q]+RIGHT*.40,color=MU,stroke_width=1.5),tx(str(output[q]),27,A,True).move_to(positions[q]+DOWN*.22))
   else:obj.add(tx(fmt(q),31,WH,True).move_to(positions[q]))
   self.bodyadd(obj);self.nodes[q]=obj
  p=positions[start];startarrow=Arrow(p+LEFT*1.27,p+LEFT*.56,buff=0,color=G,stroke_width=3,max_tip_length_to_length_ratio=.28);self.bodyadd(startarrow)
  if p[0]>-2.5:self.bodyadd(tx('inicio',23,G).move_to(p+LEFT*.91+UP*.37))
  if labels:
   for q,s in labels.items():self.bodyadd(tx(s,22,MU).move_to(positions[q]+UP*.78))
 def seq(self,w,output=False):
  xs=np.linspace(-3.4,3.4,len(w)) if len(w)>1 else [0]; cells=[card(c,[x,4.35,0],MU,w=min(.79,6.8/max(1,len(w))),h=.76,sz=34)for x,c in zip(xs,w)]
  self.bodyadd(*cells);self.bodyadd(tx('ENTRADA',22,MU,True).move_to([0,4.98,0]));return cells
 def note(self,s,y=-2.53,c=A,sz=31):
  t=tx(s,sz,c,True).move_to([0,y,0]);self.bodyadd(t);return t
 def update_note(self,old,s,y=-2.53,c=A,sz=31):
  self.remove(old);self.body.remove(old);return self.note(s,y,c,sz)
 def highlight(self,active):
  for q,ob in self.nodes.items():ob[0].set_stroke(A if q in active else CY,width=5 if q in active else 3)
 def travel(self,arcs):
  # Paths from exact transition edges; copy markers for all active branches.
  marks=[];paths=[]
  for q,s,d in arcs:
   p,tip,lab=self.edges[q,s,d];gl=p.copy().set_stroke(A,width=5,opacity=1).set_fill(opacity=0)
   z=Dot(p.get_start(),radius=.115,color=A);self.add(gl,z);marks.append((z,gl));paths.append(p)
  if marks:self.play(*[MoveAlongPath(z,p)for (z,g),p in zip(marks,paths)],run_time=.45,rate_func=linear)
  else:self.wait(.2)
  for z,g in marks:self.remove(z,g)
 def run(self,T,start,final,w,desc,nfa=False,positions=None,labels=None):
  self.graph(T,start,final,positions=positions,nfa=nfa,labels=labels);cells=self.seq(w)
  active={start};self.highlight(active);note=self.note('Estado activo: '+fmtset(active) if nfa else 'Estado: '+fmt(start))
  self.cap(*desc)
  for i,a in enumerate(w):
   cells[i][0].set_stroke(A,width=4);cells[i][1].set_color(A)
   arcs=[(q,a,d)for q in sorted(active)for d in (sorted(T[q][a])if nfa else [T[q][a]])]
   self.travel(arcs)
   active={d for q,s,d in arcs};self.highlight(active)
   note=self.update_note(note,'Estados activos: '+fmtset(active)if nfa else 'Estado: '+fmt(next(iter(active))))
   cells[i][0].set_stroke(G,width=2);cells[i][1].set_color(G);self.wait(.20)
  accepted=bool(active&set(final));self.note('ACEPTA'if accepted else'RECHAZA',-3.49,G if accepted else R,44)
  self.wait(.75)
 def table(self,heads,rows,caption):
  xs=np.linspace(-3.32,3.32,len(heads));top=3.65;dy=.95
  for x,h in zip(xs,heads):self.bodyadd(tx(h,26,MU,True).move_to([x,top,0]))
  self.bodyadd(Line([-3.86,top-.35,0],[3.86,top-.35,0],color=CY,stroke_width=2))
  for i,row in enumerate(rows):
   group=VGroup(*[tx(str(s),29,CY if j<len(row)-1 else A,True).move_to([x,top-(i+1)*dy,0])for j,(x,s)in enumerate(zip(xs,row))]);self.body.add(group);self.play(FadeIn(group,shift=UP*.15),run_time=.30)
  self.cap(*caption);self.wait(.6)
 def transduce(self,T,start,outs,w,mode,desc):
  mealy={(q,a):outs[d]for q,row in T.items()for a,d in row.items()}if mode=='mealy'else None
  self.graph(T,start,set(),output=outs if mode=='moore'else None,mealy=mealy);cells=self.seq(w);q=start;self.highlight({q})
  self.cap(*desc)
  outseq=[outs[start]]if mode=='moore'else []
  self.bodyadd(tx('SALIDA',24,MU,True).move_to([0,-2.45,0]))
  xs=np.linspace(-3.42,3.42,len(w)+(mode=='moore'))
  outcells=[card('·',[x,-3.20,0],MU,w=.78,h=.72,sz=28)for x in xs];self.bodyadd(*outcells)
  if mode=='moore':outcells[0][1].become(tx(str(outs[start]),33,A,True).move_to(outcells[0]))
  for i,a in enumerate(w):
   d=T[q][a];cells[i][0].set_stroke(A,width=4);cells[i][1].set_color(A);self.travel([(q,a,d)]);q=d;self.highlight({q});v=outs[q];index=i+(mode=='moore');target=outcells[index]
   token=card(str(v),[self.pos[q][0],self.pos[q][1]-.73,0],A,w=.68,h=.58,sz=31);self.add(token);self.play(token.animate.move_to(target.get_center()),run_time=.24)
   self.remove(token);target[1].become(tx(str(v),33,A,True).move_to(target));target[0].set_stroke(A,width=3)
   cells[i][0].set_stroke(G,width=2);cells[i][1].set_color(G);self.wait(.13);outseq.append(v)
  self.note(''.join(map(str,outseq)),-4.16,A,39);self.wait(.8)
class EP151(Base):
 def construct(self):
  self.header('AFD','¿Dos estados pueden recordar la paridad?')
  self.run(P,'P',{'P'},'101',('0 conserva; 1 alterna P↔I','Ejemplo binario: reconoce cantidad par de unos'),labels={'P':'par · final','I':'impar'})
  self.clean();self.question('Un prefijo aceptado no alcanza')
  self.run(P,'P',{'P'},'1011',('1011 tiene tres unos: impar','M=(Q,Σ,δ,q₀,F); δ:Q×Σ→Q total y unívoca'),labels={'P':'par · final','I':'impar'})
  self.clean();self.question('Ejemplo de clase: cantidad impar de A')
  self.run(ODD,'q0',{'q1'},'ABAAB',('A alterna; B conserva el estado','Tres A: impar; q₁ final'),labels={'q0':'par','q1':'impar · final'})
  self.clean();self.question('El ejemplo de clase que busca la subcadena 01')
  self.run(CON,'q0',{'q2'},'111101',('L={w01v : w,v∈{0,1}*}','Una vez encontrado 01, q₂ acepta cualquier continuación'))
  self.clean();self.question('¿Y si 01 nunca aparece?')
  self.run(CON,'q0',{'q2'},'111110',('Termina en q₁, no en q₂','No hay una subcadena 01'))
  self.clean();self.question('La tabla representa el mismo AFD')
  self.table(['estado','0','1'],[('→q₀','q₁','q₀'),('q₁','q₁','q₂'),('q₂ final','q₂','q₂')],('Aceptar si δ*(q₀,w)∈F','Después de consumir toda w; ε se acepta si q₀∈F'))
  self.wait(.65)
class EP152(Base):
 def construct(self):
  self.header('AFN','¿Qué pasa si hay dos destinos posibles?')
  self.run(NBA,'q0',{'q2'},'ABBA',('L={wBA : w∈{A,B}*}','δ(q₀,B)={q₀,q₁}; δ(q₁,B)=∅'),nfa=True)
  self.clean();self.question('Visitar q₂ antes del final no basta')
  self.run(NBA,'q0',{'q2'},'BBABAB',('El ejemplo de clase termina en B','S final={q₀,q₁}; ningún estado aceptante'),nfa=True)
  self.clean();self.question('La versión binaria del sufijo 01')
  self.run(N01,'q0',{'q2'},'1001',('L={w01 : w∈{0,1}*}','Un camino aceptante basta; δ:Q×Σ→P(Q)'),nfa=True)
  self.clean();self.question('La última rama también puede morir')
  self.run(N01,'q0',{'q2'},'1000',('S final={q₀,q₁}; F={q₂}','Rechaza porque S final∩F=∅'),nfa=True)
  self.clean();self.question('Convertir un AFN en AFD por subconjuntos')
  self.table(['subconjunto','0','1'],[('{q₀}','{q₀,q₁}','{q₀}'),('{q₀,q₁}','{q₀,q₁}','{q₀,q₂}'),('{q₀,q₂}*','{q₀,q₁}','{q₀}')],('δD(S,a)=unión de δ(q,a), q∈S','Aquí 3 alcanzables de hasta 2³=8; * final'))
  self.note('Sin ε en estos ejemplos; si hay, usar cierre-ε.',-3.8,MU,27);self.wait(.9)
class EP153(Base):
 def construct(self):
  self.header('MEALY Y MOORE','¿La salida vive en una transición o estado?')
  self.transduce(INV,'q0',INVOUT,'0010111','mealy',('Mealy: λ(q,x) · etiquetas entrada/salida','Ejemplo exacto: complemento de cada bit'))
  self.clean();self.question('Moore coloca el valor en el estado')
  self.transduce(INV,'q0',INVOUT,'0010111','moore',('Moore: λ(q) · cuenta salida inicial 0','Complemento de cada bit tras su lectura'))
  self.clean();self.question('La paridad también puede producir salidas')
  self.transduce(P,'P',POUT,'1011','mealy',('Mealy: salida de paridad después de leer x','No es una decisión final de aceptación'))
  self.clean();self.question('La misma paridad, otra convención temporal')
  self.transduce(P,'P',POUT,'1011','moore',('Moore: salida del estado actual','Cuenta salida inicial 0 antes de leer'))
  self.clean();self.question('Comparar las dos secuencias')
  self.table(['entrada','Mealy','Moore'],[('0010111','1101000','01101000'),('1011','1101','01101')],('Mealy: λ:Q×Σ→Γ; Moore: λ:Q→Γ','δ:Q×Σ→Q; Γ es el alfabeto de salida'))
  self.note('Alinear muestreo; no implica un retardo físico fijo.',-3.55,MU,27);self.wait(1.0)
