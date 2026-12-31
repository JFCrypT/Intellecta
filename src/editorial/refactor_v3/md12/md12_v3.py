from manim import *
import math,numpy as np
import models as md
config.frame_width=9;config.frame_height=16;config.background_color="#071A28"
BG="#071A28";C="#35E4DE";A="#FFC66D";FG="#F5F8FA";M="#9CB8C6";G="#9DEB75";P="#F687BE";E="#315568";PN="#102B3B"
def T(s,size=36,col=FG,w=7.85):
 o=Text(str(s),font="DejaVu Sans",font_size=size,color=col,line_spacing=.9)
 if o.width>w:o.scale_to_fit_width(w)
 return o
def title(a,b):return VGroup(T(a,49),T(b,44,C)).arrange(DOWN,buff=.1).move_to([0,6.2,0])
def block(lines,y=-4.5,size=35,col=FG):
 return VGroup(*[T(i,size,col)for i in lines]).arrange(DOWN,buff=.2).move_to([0,y,0])
def box(s,x,y,w=6.8,h=.82,col=C,size=35):
 r=RoundedRectangle(width=w,height=h,corner_radius=.15,stroke_width=2.5,stroke_color=col,fill_color=PN,fill_opacity=1).move_to([x,y,0])
 return VGroup(r,T(s,size,FG,w-.12).move_to(r))
def head(s,ep,a,b):
 s.add(T("INTELLECTA",22,M).move_to([-2.9,7.38,0]),T(ep,22,M,w=3.1).move_to([2.6,7.38,0]));h=title(a,b);s.add(h);return h
def swap(s,h,r,a,b):
 nh=title(a,b);s.play(FadeOut(h),FadeOut(r),run_time=.18);s.play(FadeIn(nh),run_time=.2);return nh
def labels(s,lines,y=-4.5,size=35,col=FG,rt=.4):
 b=block(lines,y,size,col);s.play(FadeIn(b,shift=UP*.16),run_time=rt);return b
def arrow(a,b,col=A):return Arrow(a,b,buff=.03,color=col,stroke_width=3,tip_length=.17)
def cards(s,strings,y=3.2,step=1.25):
 r=VGroup(*[box(x,0,y-i*step,7.65,.95,[C,A,G,P][i%4],35)for i,x in enumerate(strings)])
 s.play(LaggedStart(*[FadeIn(x,shift=UP*.2)for x in r],lag_ratio=.35),run_time=1.15);return r
def bitsrow(bits,y,col=C,w=.79,h=.66):
 xs=np.linspace(-3.13,3.13,len(bits));return VGroup(*[box(b,x,y,w,h,col,34)for b,x in zip(bits,xs)])
class EP133(Scene):
 def construct(self):
  h=head(self,"EP133 • CIFRADORES","¿Cifrar bloques iguales","produce un patrón?")
  inputs=VGroup(*[box(v,-2.65,3.15-i*1.55,1.65,.94,C,44)for i,v in enumerate(["A","B","A"])]);self.add(inputs)
  outputs=VGroup(*[box(v,2.65,3.15-i*1.55,1.65,.94,A,44)for i,v in enumerate(["X","Y","X"])])
  r=VGroup(inputs,outputs)
  for i,(b,c)in enumerate(zip(inputs,outputs)):
   core=box("Eₖ",0,b[0].get_y(),1.5,.77,E,35);r.add(core);a1=arrow(b.get_right(),core.get_left());a2=arrow(core.get_right(),c.get_left());r.add(a1,a2)
   d=Dot(b.get_right(),color=C,radius=.12);self.add(d);self.play(FadeIn(core),GrowArrow(a1),d.animate.move_to(core.get_left()),run_time=.32);self.play(d.animate.move_to(c.get_left()).set_color(A),GrowArrow(a2),FadeIn(c),run_time=.42);self.remove(d)
  self.play(outputs[0][0].animate.set_stroke(G,4),outputs[2][0].animate.set_stroke(G,4),run_time=.32)
  a=labels(self,["ECB: igual bloque y clave → igual salida.","Símbolos A/B/X/Y: ejemplo conceptual.","No usarlo para proteger datos estructurados."],-3.6,34,A);self.wait(1)
  h=swap(self,h,VGroup(r,a),"Un cifrador de bloque","AES: tamaño fijo")
  inp=VGroup(*[box("128 bits",-2.5+i*2.5,3.55,2.3,.84,C,33)for i in range(3)]);core=box("AESₖ",0,1.55,4.2,1.12,A,46);out=box("128 bits",0,-.55,4.2,1.12,C,39)
  self.play(FadeIn(inp),FadeIn(core),run_time=.65);r=VGroup(inp,core,out)
  for b in inp:
   d=Dot(b.get_bottom(),radius=.12,color=C);self.add(d);self.play(d.animate.move_to(core.get_top()),run_time=.33);self.remove(d)
  ar=arrow(core.get_bottom(),out.get_top());self.play(GrowArrow(ar),FadeIn(out),run_time=.6);r.add(ar)
  a=labels(self,["Eₖ: {0,1}¹²⁸ → {0,1}¹²⁸","Cada clave define una permutación.","Clave AES: 128, 192 o 256 bits."],-4.3,37);self.wait(1.1)
  h=swap(self,h,VGroup(r,a),"Cifrador de flujo","combinar keystream y mensaje")
  top=VGroup(box("Clave + nonce",-2.05,3.85,3.5,.85,C,33),box("Generador",2.05,3.85,3.5,.85,A,35));ar=arrow(top[0].get_right(),top[1].get_left());self.play(FadeIn(top),GrowArrow(ar),run_time=.55)
  m="10110010";k="11001100";c=''.join(str(int(a)^int(b))for a,b in zip(m,k));rows=[bitsrow(m,1.85,C),bitsrow(k,.4,M),bitsrow(c,-1.05,A)]
  noms=VGroup(*[T(s,32,col).move_to([-3.93,y,0])for s,col,y in zip(["m","k","c"],[C,M,A],[1.85,.4,-1.05])]);self.add(noms)
  for i in range(8):
   self.play(FadeIn(rows[0][i]),FadeIn(rows[1][i]),FadeIn(rows[2][i],shift=DOWN*.12),run_time=.20)
  a=labels(self,["cᵢ=mᵢ⊕kᵢ; ejemplo XOR ilustrativo.","ChaCha20: flujo de claves moderno.","Genera bloques internos, no bloque de 1 bit."],-4.35,35);self.wait(1)
  h=swap(self,h,VGroup(top,ar,*rows,noms,a),"Un cifrador de bloque","también puede crear flujo")
  r=VGroup()
  for i in range(3):
   y=3.5-i*1.2;b=box(f"CTR {i}",-2.8,y,2.1,.78,C,32);cc=box("Eₖ",-.3,y,1.65,.78,A,32);z=box(f"k{i}",2.45,y,2.1,.78,G,32)
   ar1=arrow(b.get_right(),cc.get_left());ar2=arrow(cc.get_right(),z.get_left());r.add(b,cc,z,ar1,ar2);self.play(FadeIn(b),GrowArrow(ar1),FadeIn(cc),GrowArrow(ar2),FadeIn(z),run_time=.65)
  a=labels(self,["kᵢ=Eₖ(contadorᵢ); cᵢ=mᵢ⊕kᵢ","No repetir entradas de contador con igual clave.","CTR solo no autentica."],-3.6,35,A);self.wait(1.4)
  h=swap(self,h,VGroup(r,a),"Confidencialidad","no es autenticación")
  r=cards(self,["AES-GCM: bloque + autenticación","ChaCha20-Poly1305: flujo + autenticación","AEAD: cifrado autenticado + tag"])
  labels(self,["Respetar gestión de claves y nonces.","Un cifrador solo no garantiza integridad."],-3.2,37);self.wait(1.8)
class EP134(Scene):
 def construct(self):
  h=head(self,"EP134 • VERNAM","¿Puede XOR ocultar","toda información?")
  rows=[("0","0","0"),("0","1","1"),("1","0","1"),("1","1","0")];g=VGroup(*[T(z,33,col).move_to([x,3.7,0])for z,x,col in zip(["m","k","m⊕k"],[-2.45,0,2.45],[C,M,A])]);self.add(g)
  for i,row in enumerate(rows):
   rr=VGroup(*[box(z,x,2.8-i*.93,1.6,.76,col,36)for z,x,col in zip(row,[-2.45,0,2.45],[C,M,A])]);self.play(FadeIn(rr,shift=UP*.12),run_time=.35);g.add(rr)
  a=labels(self,["XOR: es su propia inversa.","(m⊕k)⊕k = m"],-3.1,41,A);self.wait(1)
  h=swap(self,h,VGroup(g,a),"Ejemplo exacto en HEX","BECA ⊕ FE12")
  def vernam(m,k,y):
   c=m^k;data=[m,k,c];row=[];group=VGroup()
   for j,v in enumerate(data):
    yy=3.25-j*1.8;x=np.linspace(-2.75,2.75,4)
    z=T(f'{v:04X}',42,[C,M,A][j]).move_to([0,yy+.55,0]);group.add(z);self.add(z)
    q=VGroup(*[box(f'{v:016b}'[i*4:i*4+4],xx,yy-.3,1.72,.72,[C,M,A][j],33)for i,xx in enumerate(x)]);row.append(q);group.add(q)
   lab=VGroup(*[T(s,31,[C,M,A][i]).move_to([-3.98,2.95-i*1.8,0])for i,s in enumerate(y)]);self.add(lab);group.add(lab)
   for i in range(4):
    self.play(FadeIn(row[0][i]),FadeIn(row[1][i]),FadeIn(row[2][i],shift=DOWN*.12),run_time=.35)
   z=labels(self,[f'{m:04X} ⊕ {k:04X} = {c:04X}',"Cada dígito representa cuatro bits."],-3.9,40,A);group.add(z);return group
  group=vernam(md.M,md.K,["m","k","c"]);self.wait(1.1)
  h=swap(self,h,group,"Descifrar es aplicar","la misma operación")
  group=vernam(md.C,md.K,["c","k","m"]);self.wait(1)
  h=swap(self,h,group,"¿Cuándo hay","secreto perfecto?")
  vals=['00','01','10','11'];grid=VGroup()
  for i in range(5):
   for j in range(5):
    st='m/k'if i==j==0 else vals[j-1]if i==0 else vals[i-1]if j==0 else f'{(i-1)^(j-1):02b}'
    b=box(st,-3.05+j*1.53,3.55-i*.78,1.38,.66,M if i==0 or j==0 else E,29);grid.add(b)
  self.play(LaggedStart(*[FadeIn(z)for z in grid],lag_ratio=.025),run_time=1.05)
  for i in range(1,5):
   j=1+((i-1)^2);self.play(grid[i*5+j][0].animate.set_stroke(G,4).set_fill("#22463B",1),run_time=.28)
  a=labels(self,["P(C=10 | M=m)=1/4 para todo m.","P(C=c | M=m)=2⁻ᵗ; P(M|C)=P(M).","Clave uniforme, independiente, secreta,","longitud del mensaje y un solo uso."],-3.8,35,A);self.wait(1.8)
  h=swap(self,h,VGroup(grid,a),"Si se reutiliza la clave","la seguridad cambia")
  rows=[("m₁","1011"),("m₂","0110"),("k","1100"),("c₁","0111"),("c₂","1010")];r=VGroup()
  for i,(z,value)in enumerate(rows):
   yy=3.8-i*.95;lab=T(z,37,C if i<3 else A).move_to([-2.7,yy,0]);bb=box(value,.45,yy,3.65,.74,C if i<3 else A,42);r.add(lab,bb);self.play(FadeIn(lab),FadeIn(bb,shift=RIGHT*.15),run_time=.35)
  z=labels(self,["c₁⊕c₂ = m₁⊕m₂ = 1101","Se filtra una relación entre mensajes.","No implica recuperar siempre ambos.","OTP tampoco autentica."],-3.65,35,A);self.wait(2)
class EP135(Scene):
 def construct(self):
  h=head(self,"EP135 • LFSR","¿Cuatro bits pueden","recorrer quince estados?")
  xs=[-2.7,-.9,.9,2.7];y=.8;state=md.SEED
  regs=VGroup(*[box(v,x,y,1.38,1.06,C,50)for x,v in zip(xs,state)]);lab=VGroup(*[T(f'D{3-i}',33,M).move_to([x,y-.86,0])for i,x in enumerate(xs)])
  dirs=VGroup(*[arrow([x+.72,y,0],[xs[i+1]-.72,y,0])for i,x in enumerate(xs[:-1])],arrow([3.42,y,0],[4.10,y,0]))
  xor=VGroup(Circle(.39,color=A,stroke_width=3).move_to([0,3.25,0]),T("⊕",33,A).move_to([0,3.25,0]))
  feed=VGroup(Line([-2.7,1.33,0],[-2.7,3.25,0],color=A,stroke_width=3),arrow([-2.7,3.25,0],xor.get_left()),Line([2.7,1.33,0],[2.7,3.25,0],color=A,stroke_width=3),arrow([2.7,3.25,0],xor.get_right()),Line([0,3.65,0],[0,4.15,0],color=A),Line([0,4.15,0],[-3.9,4.15,0],color=A),Line([-3.9,4.15,0],[-3.9,.8,0],color=A),arrow([-3.9,.8,0],regs[0].get_left()))
  self.add(regs,lab,dirs,xor,feed)
  note=T("S₀ = 0110; nuevo bit D₃⊕D₀",36,A).move_to([0,-1.3,0]);self.add(note);out=VGroup()
  for i in range(5):
   new=md.step(state)
   movers=VGroup(*[Dot([xs[j],y,0],color=G,radius=.12)for j in range(3)],Dot([xs[-1],y,0],color=A,radius=.12));self.add(movers)
   self.play(*[movers[j].animate.move_to([xs[j+1],y,0])for j in range(3)],movers[3].animate.move_to([4.05,y,0]),run_time=.40);self.remove(movers)
   bit=Dot(xor.get_center(),color=A,radius=.12);self.add(bit)
   path=VMobject().set_points_as_corners([xor.get_center(),[0,4.15,0],[-3.9,4.15,0],[-3.9,.8,0],regs[0].get_center()]);self.play(MoveAlongPath(bit,path),run_time=.43);self.remove(bit)
   nxt=VGroup(*[box(v,x,y,1.38,1.06,C,50)for x,v in zip(xs,new)])
   self.play(FadeOut(regs),FadeOut(note),FadeIn(nxt),run_time=.16);regs=nxt
   note=T(f"t={i+1}: S={''.join(map(str,new))}; salida {state[-1]}",35,A).move_to([0,-1.3,0]);self.add(note)
   b=box(state[-1],-1.8+i*.9,-2.65,.74,.65,A,32);out.add(b);self.add(b);state=new
  a=labels(self,["(a,b,c,d) → (a⊕d,a,b,c)","C(D)=1+D+D⁴; L=4, semilla no nula."],-4.55,35);self.wait(1)
  r=VGroup(regs,lab,dirs,xor,feed,note,out,a,*[z for z in self.mobjects if isinstance(z,Text) and z.get_center()[0]>3 and abs(z.get_center()[1]+.03)<.1])
  h=swap(self,h,r,"Período máximo","los 15 estados no nulos")
  center=np.array([0,1,0]);p=lambda i:center+2.95*np.array([math.sin(TAU*i/15),math.cos(TAU*i/15),0]);circle=Circle(2.95,color=E,stroke_width=2).move_to(center)
  nodes=VGroup(*[box(''.join(map(str,a)),*p(i)[:2],1.04,.6,C,28)for i,a in enumerate(md.ST)])
  self.play(Create(circle),FadeIn(nodes),run_time=.65);m=Dot(p(0),color=A,radius=.12);self.add(m);r=VGroup(circle,nodes,m)
  for i in range(1,16):self.play(m.animate.move_to(p(i%15)),run_time=.16,rate_func=linear)
  a=labels(self,["0110 → … → 0110; T=15=2⁴−1.","Polinomio primitivo y semilla no nula.","0000 es estado fijo."],-4.25,35,A);self.wait(1.3)
  h=swap(self,h,VGroup(r,a),"Golomb: balance y rachas","un período de salida D₀")
  bits=VGroup()
  for i,b in enumerate(md.SEQ):
   c=box(b,-3.5+(i%8)*1,3.2-(i//8)*.95,.81,.72,A if b else C,38);bits.add(c);self.play(FadeIn(c),run_time=.12)
  a=labels(self,["011001000111101","8 unos y 7 ceros; 8 rachas cíclicas."],.1,34,A)
  r=cards(self,["Longitud 1: 4 rachas","Longitud 2: 2 rachas","Longitud 3: una de ceros","Longitud 4: una de unos"],-1.25,.92);self.wait(1.35)
  h=swap(self,h,VGroup(bits,a,r),"Golomb: autocorrelación","periódica y no normalizada")
  ax=Axes(x_range=[0,14,2],y_range=[-2,16,4],x_length=6.7,y_length=5,tips=False,axis_config={"color":M,"stroke_width":2,"include_ticks":False}).move_to([0,1.35,0]);self.add(ax)
  labs=VGroup()
  for x in [0,2,4,6,8,10,12,14]:labs.add(T(x,24,M).next_to(ax.c2p(x,-2),DOWN,buff=.08))
  for y in [-1,5,10,15]:labs.add(T(y,24,M).next_to(ax.c2p(0,y),LEFT,buff=.07))
  self.add(labs,T("τ",28,M).move_to([0,-1.95,0]));r=VGroup(ax,labs)
  for i,z in enumerate(md.AC):
   ln=Line(ax.c2p(i,0),ax.c2p(i,z),color=A if i==0 else C,stroke_width=4);d=Dot(ax.c2p(i,z),color=A if i==0 else C,radius=.075);r.add(ln,d);self.play(Create(ln),FadeIn(d),run_time=.13)
  labels(self,["Coincidencias menos diferencias.","C(0)=15; C(τ)=−1 si τ=1,…,14.","Período máximo ≠ seguridad criptográfica.","LFSR lineal solo: predecible."],-4.55,35,A);self.wait(2)
