from manim import *
from model import *
config.frame_width=9;config.frame_height=16
BG='#071A28';CY='#36E4DD';A='#FFC66D';WH='#F1FAFF';MU='#9CBBCB';R='#FF7A90';G='#88E8AD'
def tx(s,size=36,color=WH,b=False):
 t=Text(str(s),font='DejaVu Sans',font_size=size,color=color,weight='BOLD'if b else'NORMAL')
 if t.width>8.08:t.scale_to_fit_width(8.08)
 return t
def box(s,p,w=1.05,h=.8,stroke=CY,filled=.10,sz=34):
 return VGroup(RoundedRectangle(width=w,height=h,corner_radius=.1,stroke_color=stroke,stroke_width=2,fill_color=BG if filled>.50 else stroke,fill_opacity=filled).move_to(p),tx(s,sz,stroke,True).move_to(p))
class Base(Scene):
 def setup(self):
  self.camera.background_color=BG;self.body=VGroup()
  self.add(tx('INTELLECTA  /  MATEMÁTICA DISCRETA',20,MU).move_to([0,7.42,0]),Line([-4,7.05,0],[4,7.05,0],color=CY,stroke_width=2))
 def header(self,title,q):
  self.h=tx(title,51,CY,True).move_to([0,6.35,0]);self.q=tx(q,33,WH).move_to([0,5.48,0]);self.add(self.h,self.q)
 def question(self,s):
  n=tx(s,33,WH).move_to(self.q);self.play(FadeOut(self.q),run_time=.12);self.play(FadeIn(n),run_time=.18);self.q=n
 def cap(self,*rows):
  g=VGroup(*[tx(s,36 if i==0 else 27,WH if i==0 else MU,i==0)for i,s in enumerate(rows)]).arrange(DOWN,buff=.19).move_to([0,-6.08,0])
  if hasattr(self,'caption'):self.play(FadeOut(self.caption),run_time=.12)
  self.play(FadeIn(g),run_time=.20);self.caption=g
 def addbody(self,*objs):self.body.add(*objs);self.add(*objs)
 def clearbody(self):
  self.play(FadeOut(self.body),*([FadeOut(self.caption)]if hasattr(self,'caption')else []),run_time=.3);self.body=VGroup()
  if hasattr(self,'caption'):del self.caption
 def note(self,s,y=-3.30,color=A,size=32):
  new=tx(s,size,color,True).move_to([0,y,0])
  if hasattr(self,'noteobj')and self.noteobj in self.body.submobjects:self.remove(self.noteobj);self.body.remove(self.noteobj)
  self.addbody(new);self.noteobj=new
 def fade_txt(self,s,y,size=36,c=WH,b=False):
  z=tx(s,size,c,b).move_to([0,y,0]);self.body.add(z);self.play(FadeIn(z),run_time=.25);return z
 def wheel(self):
  c=np.array([0,.85,0]);rad=3.0;self.center=c;self.rad=rad;self.angs=[PI/2-i*TAU/27 for i in range(27)]
  self.addbody(Circle(radius=rad+.36,color=MU,stroke_width=2).move_to(c).set_fill(opacity=0),Circle(radius=rad-.2,color='#365560',stroke_width=1.7).move_to(c).set_fill(opacity=0))
  self.letters=[];self.indices=[]
  for i,t in enumerate(AL):
   a=self.angs[i];u=np.array([np.cos(a),np.sin(a),0]);ch=tx(t,29,CY,True).move_to(c+rad*u);ix=tx(i,19,MU).move_to(c+(rad-.55)*u)
   self.letters.append(ch);self.indices.append(ix);self.addbody(ch,ix)
 def dial(self,s,delta):
  i=AL.index(s);j=(i+delta)%27;a0=self.angs[i];a1=-delta*TAU/27;r=self.rad+.4
  self.letters[i].set_color(A);self.indices[i].set_color(A);self.note(f'{s}={i}   {i}{delta:+} ≡ {j}   → {AL[j]}'.replace('-','−'),-3.0,A,34)
  arc=Arc(radius=r,start_angle=a0,angle=a1,arc_center=self.center,color=A,stroke_width=4).set_fill(opacity=0)
  marker=Dot(arc.get_start(),radius=.13,color=G);self.add(marker)
  self.play(Create(arc),MoveAlongPath(marker,arc),run_time=max(.30,min(.70,abs(delta)*.04)),rate_func=linear)
  self.play(self.letters[j].animate.set_color(G),self.indices[j].animate.set_color(G),run_time=.11)
  self.remove(marker,arc);self.letters[i].set_color(CY);self.indices[i].set_color(MU);self.letters[j].set_color(CY);self.indices[j].set_color(MU)
  return AL[j]
 def caesarword(self,word,delta,originalkey):
  self.wheel();self.addbody(tx(word+'  ·  k='+str(originalkey),42,WH,True).move_to([0,4.64,0]))
  n=len(word);xs=np.linspace(-min(3.1,(n-1)*.73),min(3.1,(n-1)*.73),n)
  slots=[box('·',[x,-4.12,0],w=1.0,h=.76,stroke=MU)for x in xs];self.addbody(*slots)
  self.cap('cᵢ = (mᵢ+k) mod 27'if delta>=0 else'mᵢ = (cᵢ−k) mod 27','Alfabeto español de 27 símbolos: A=0, Ñ=14, Z=26')
  for i,ch in enumerate(word):
   out=self.dial(ch,delta);cell=box(out,slots[i].get_center(),w=1.,h=.76,stroke=A)
   self.body.add(cell);self.play(FadeOut(slots[i]),FadeIn(cell,shift=DOWN*.14),run_time=.18);self.body.remove(slots[i])
  self.cap(word+' → '+caesar(word,delta),'Descifrar resta la misma clave'if delta>=0 else'Recuperamos exactamente el texto en claro');self.wait(.6)
class EP127(Base):
 def construct(self):
  self.header('CIFRADO CÉSAR','¿Cómo se transforma CALCO en RPARE?');self.caesarword('CALCO',16,16)
  self.clearbody();self.question('Para descifrar, recorremos en sentido inverso');self.caesarword('RPARE',-16,16)
  self.clearbody();self.question('El caso histórico: desplazamiento de tres');self.caesarword('HOLA',3,3)
  self.clearbody();self.question('La inversa devuelve HOLA');self.caesarword('KRÑD',-3,3)
  self.clearbody();self.question('¿Qué pasa cuando superamos la letra Z?');self.wheel();self.addbody(tx('Z  ·  k=3',43,WH,True).move_to([0,4.64,0]));self.dial('Z',3);self.cap('26+3 = 29 ≡ 2 (mod 27)','Z → C; el alfabeto vuelve a empezar');self.wait(.75)
  self.clearbody();self.question('¿Basta con ocultar la clave?')
  for i in range(5):
   row=box(f'k={i}   →   {caesar("HOLA",i)}',[0,3.3-i*1.05,0],w=6.7,h=.82,stroke=A if i==3 else CY,sz=35);self.body.add(row);self.play(FadeIn(row,shift=RIGHT*.25),run_time=.22)
  self.cap('Solo 27 desplazamientos distintos','Incluido k=0; no protege información moderna');self.wait(.8)
  self.clearbody();self.question('¿Reversibilidad significa seguridad?')
  self.addbody(box('Texto plano',[0,3.2,0],w=5,h=1,stroke=CY,sz=36),box('Criptograma',[0,.6,0],w=5,h=1,stroke=A,sz=36))
  e=Arrow([-.7,2.65,0],[-.7,1.2,0],buff=0,color=CY,stroke_width=4);d=Arrow([.7,1.2,0],[.7,2.65,0],buff=0,color=A,stroke_width=4);self.body.add(e,d);self.play(Create(e),Create(d),run_time=.55);self.fade_txt('Eₖ(m)=c   ·   Dₖ(c)=m',-1.15,43,WH,True)
  self.cap('Kerckhoffs: el algoritmo puede ser público','Reversibilidad y secreto son propiedades diferentes');self.wait(1.4)
class EP128(Base):
 def vigword(self,word,key,dec=False):
  n=len(word);K=repeatkey(key,n);xs=np.linspace(-(n-1)*.72,(n-1)*.72,n);cols=[CY,A,G]
  self.addbody(tx('CRIPTOGRAMA'if dec else'TEXTO PLANO',24,MU,True).move_to([0,4.43,0]),tx('CLAVE '+key+' REPETIDA',24,MU,True).move_to([0,2.40,0]),tx('RESULTADO',24,MU,True).move_to([0,-2.75,0]))
  ms=[box(ch,[x,3.77,0],w=1.05,h=.84,stroke=CY)for ch,x in zip(word,xs)];ks=[box(ch,[x,1.76,0],w=1.05,h=.84,stroke=cols[i%len(key)])for i,(ch,x)in enumerate(zip(K,xs))];os=[box('·',[x,-3.46,0],w=1.05,h=.84,stroke=MU)for x in xs]
  self.addbody(*ms,*ks,*os,box('− mod 27'if dec else'+ mod 27',[0,-.32,0],w=3.3,h=.86,stroke=WH,sz=31))
  self.cap('Restamos los índices de clave'if dec else'Sumamos los índices de clave','Una misma posición usa la misma letra de la clave')
  for i,(m,k) in enumerate(zip(word,K)):
   a=AL.index(m);b=AL.index(k);z=(a-b if dec else a+b)%27
   self.note(f'{a} {"−" if dec else "+"} {b} ≡ {z} (mod 27)',-1.25,A,31)
   mark=VGroup(SurroundingRectangle(ms[i],buff=.09,color=A,stroke_width=3).set_fill(opacity=0),SurroundingRectangle(ks[i],buff=.09,color=A,stroke_width=3).set_fill(opacity=0));self.add(mark)
   n1=box(str(a),ms[i].get_center()+DOWN*.62,w=.67,h=.44,stroke=CY,filled=.92,sz=27);n2=box(str(b),ks[i].get_center()+DOWN*.62,w=.67,h=.44,stroke=cols[i%len(key)],filled=.92,sz=27);self.add(n1,n2);self.play(n1.animate.move_to([-.75,.40,0]),n2.animate.move_to([.75,.40,0]),run_time=.30)
   out=box(AL[z],[0,-1.88,0],w=.67,h=.47,stroke=A,filled=.92,sz=29);self.add(out);p=os[i].get_center();self.play(out.animate.move_to([3.65,-1.88,0]),run_time=.16);self.play(out.animate.move_to([3.65,p[1],0]),run_time=.15);self.play(out.animate.move_to(p),run_time=.19)
   cell=box(AL[z],os[i].get_center(),w=1.05,h=.84,stroke=A);self.body.add(cell);self.remove(n1,n2,out,mark,os[i]);self.add(cell);self.body.remove(os[i])
  self.cap(word+' → '+vig(word,key,dec),'Clave original: '+key+' · repetición '+K);self.wait(.65)
 def construct(self):
  self.header('VIGENÈRE','¿Y si cada posición cambia de desplazamiento?');self.vigword('CALCO','DOS')
  self.clearbody();self.question('La misma clave permite recuperar CALCO');self.vigword('FODFD','DOS',True)
  self.clearbody();self.question('Otro ejemplo: mensaje HOLA, clave SOL');self.vigword('HOLA','SOL')
  self.clearbody();self.question('La inversa devuelve HOLA');self.vigword('ZDVS','SOL',True)
  self.clearbody();self.question('¿Por qué la repetición deja una pista?')
  key='SOLSOLSOL';xs=np.linspace(-3.65,3.65,9);cols=[CY,A,G];boxes=[box(k,[x,2.0,0],w=.74,h=.8,stroke=cols[i%3],sz=30)for i,(k,x)in enumerate(zip(key,xs))];self.addbody(*boxes)
  for i,x in enumerate(xs):self.addbody(tx(i+1,24,MU).move_to([x,1.24,0]))
  for j in range(3):
   selected=[boxes[i]for i in range(j,9,3)];line=Line(selected[0].get_bottom()+DOWN*.35,selected[-1].get_bottom()+DOWN*.35,color=cols[j],stroke_width=3);self.body.add(line);self.play(*[v[0].animate.set_fill(cols[j],opacity=.37)for v in selected],Create(line),run_time=.50);self.note('Misma letra de clave: '+', '.join(str(i+1)for i in range(j,9,3)),.2,cols[j],32)
  self.cap('Período t=3: posiciones separadas por 3','La periodicidad permite análisis de frecuencia por grupos');self.wait(.75)
  self.clearbody();self.question('Una clave repetida no es un OTP')
  for i,(t,sub,col)in enumerate([('César','un solo desplazamiento',CY),('Vigenère','palabra clave periódica',A),('OTP','clave uniforme, independiente',G)]):self.addbody(box(t,[0,3.5-i*1.65,0],w=6.6,h=.85,stroke=col,sz=38),tx(sub,26,MU).move_to([0,2.82-i*1.65,0]))
  self.fade_txt('OTP: longitud del mensaje y un único uso',-2.5,30,G,True);self.cap('Vigenère histórico ≠ seguridad moderna','Una clave periódica no proporciona secreto perfecto');self.wait(1.5)
class EP129(Base):
 def grid(self):
  w=.88;self.gridcells={};self.rows={};self.cols={}
  for r in range(1,6):
   y=3.30-(r-1)*w;self.rows[r]=tx(r,33,CY,True).move_to([-2.67,y,0]);self.addbody(self.rows[r])
   for c in range(1,6):
    x=(c-3)*w;ch=PGRID[r-1][c-1];ch='I/J'if ch=='I'else ch;b=box(ch,[x,y,0],w=.83,h=.83,stroke=CY,sz=29 if ch=='I/J'else 35);self.gridcells[(r,c)]=b;self.addbody(b)
  for c in range(1,6):
   x=(c-3)*w;self.cols[c]=tx(c,33,CY,True).move_to([x,4.00,0]);self.addbody(self.cols[c])
  self.addbody(tx('FILA ↓',21,MU).move_to([-3.25,4,0]),tx('COLUMNA →',21,MU).move_to([0,4.46,0]))
 def locate(self,pair,letter,target,reverse=False):
  r,c=map(int,pair);cell=self.gridcells[(r,c)];p=cell.get_center();row=self.rows[r];col=self.cols[c]
  self.note(f'{pair} → {letter}'if reverse else f'{letter} → fila {r}, columna {c}',-1.14,A,29)
  line1=Line(row.get_center()+RIGHT*.17,p,color=A,stroke_width=4).set_fill(opacity=0);line2=Line(col.get_center()+DOWN*.17,p,color=A,stroke_width=4).set_fill(opacity=0)
  a=Dot(line1.get_start(),radius=.092,color=A);b=Dot(line2.get_start(),radius=.092,color=A);self.add(a,b)
  self.play(Create(line1),Create(line2),MoveAlongPath(a,line1),MoveAlongPath(b,line2),cell[0].animate.set_fill(A,opacity=.42),run_time=.27,rate_func=linear)
  self.remove(a,b,line1,line2)
  v=box(letter if reverse else pair,p,w=.68,h=.44,stroke=A,filled=.90,sz=26);self.add(v)
  # Dedicated right-side transit corridor keeps already placed numbers readable.
  self.play(v.animate.move_to([3.5,p[1],0]),cell[0].animate.set_fill(CY,opacity=.10),run_time=.17,rate_func=linear)
  self.play(v.animate.move_to([3.5,target[1],0]),run_time=.18,rate_func=linear);self.play(v.animate.move_to(target),run_time=.18,rate_func=linear);self.body.add(v)
 def polyword(self,words,reverse=False,show_original=''):
  self.grid();chunks=words if reverse else poly(' '.join(words));letters=polydec(chunks)if reverse else list(words)
  txtword='  '.join(' '.join(w)for w in chunks)if reverse else' '.join(words);self.addbody(tx(('C: 'if reverse else'M: ')+txtword,28 if reverse else 33,WH,True).move_to([0,4.94,0]))
  self.cap('Coordenadas: fila, luego columna','Tabla 5×5 sin Ñ; I y J comparten celda')
  if len(chunks)==1:
   for i,(pair,ch)in enumerate(zip(chunks[0],letters[0])):self.locate(pair,ch,np.array([-(len(chunks[0])-1)*.59+i*1.18,-3.28,0]),reverse)
  else:
   for j,(chunk,w)in enumerate(zip(chunks,letters)):
    for i,(pair,ch)in enumerate(zip(chunk,w)):self.locate(pair,ch,np.array([-(len(chunk)-1)*.43+i*.86,-2.15-j*.73,0]),reverse)
  self.cap(show_original or(' → '.join(letters)),'El par señala una celda; 24 admite I/J'if reverse else'Un par por letra; espacios como separadores');self.wait(.9)
 def construct(self):
  self.header('POLYBIUS','¿Cómo enviar letras usando solo números?');self.polyword(['SE','ACERCA','EL','ENEMIGO'],show_original='SE ACERCA EL ENEMIGO → coordenadas')
  self.clearbody();self.question('Otro ejemplo: HOLA');self.polyword(['HOLA'],show_original='HOLA → 23 34 31 11')
  self.clearbody();self.question('Para invertir: localizamos cada par');self.polyword([['23','34','31','11']],True,show_original='23 34 31 11 → HOLA')
  self.clearbody();self.question('Dos letras comparten una celda');self.grid();self.locate('24','I/J',np.array([0,-3.0,0]),True);self.cap('24 representa I o J','Sin una convención o contexto, no hay recuperación única');self.wait(.8)
  self.clearbody();self.question('¿Codificar equivale a cifrar con seguridad?');self.grid();self.fade_txt('Tabla pública: no hay secreto',-2.1,37,A,True);self.fade_txt('Permutada: sustitución clásica',-3.0,33,WH);self.cap('Codificación ≠ seguridad','No brinda protección criptográfica moderna');self.wait(1.5)
