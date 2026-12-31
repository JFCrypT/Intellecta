from semi_common import *
def geom(kind):
 substrate=prism(3.4,3.8,.32,0,0,-1.34,SUB);ch=VGroup();di=VGroup();ga=VGroup()
 if kind=="planar":
  w=1.6;h=.35;z=-1.005;ch.add(prism(w,3.6,h,0,0,z,SI));di.add(prism(w+.08,1.24,.10,0,0,z+h/2+.05,INS));ga.add(prism(w+.15,1.18,.35,0,0,z+h/2+.10+.175,GATE))
 elif kind=="fin":
  w=.58;h=1.70;z=-.33;ch.add(prism(w,3.6,h,0,0,z,SI))
  for sign in [-1,1]:
   di.add(prism(.08,1.24,h,sign*(w/2+.04),0,z,INS));ga.add(prism(.26,1.18,h+.08,sign*(w/2+.08+.13),0,z+.04,GATE))
  di.add(prism(w+.16,1.24,.08,0,0,z+h/2+.04,INS));ga.add(prism(w+.16+.52,1.18,.28,0,0,z+h/2+.08+.14,GATE))
 else:
  w=1.45;h=.23
  for z in [-.67,.10,.87]:
   ch.add(prism(w,3.6,h,0,0,z,SI))
   for sign in [-1,1]:
    di.add(prism(.075,1.24,h,sign*(w/2+.0375),0,z,INS))
    ga.add(prism(.19,1.18,h+.15,sign*(w/2+.075+.095),0,z,GATE))
    di.add(prism(w+.15,1.24,.075,0,0,z+sign*(h/2+.0375),INS))
    ga.add(prism(w+.15+.38,1.18,.19,0,0,z+sign*(h/2+.075+.095),GATE))
 return substrate,ch,di,ga
def cross(k,x=0,y=-3.4,sc=.55):
 rr=lambda w,h,xx,yy,col,fill:rect(w*sc,h*sc,x+xx*sc,y+yy*sc,col,fill,1,1.5)
 sub=rr(3.60,.44,0,-1.25,SUB,SUB)
 if k=='planar':return VGroup(sub,rr(2.3,.62,0,-.72,C,SI),rr(2.51,.14,0,-.34,W,INS),rr(2.51,.70,0,.08,A,GATE))
 if k=='fin':
  return VGroup(sub,rr(2.55,2.74,0,.12,A,GATE),rr(1.65,2.48,0,-.01,W,INS),rr(1.38,2.36,0,-.07,C,SI))
 out=[sub,rr(2.65,2.82,0,.20,A,GATE)]
 for dy in [-.65,.20,1.05]:out.extend([rr(1.95,.53,0,dy,W,INS),rr(1.64,.30,0,dy,C,SI)])
 return VGroup(*out)
class EP084(FixedBase):
 ep="EP084";sub="MOSFET PLANAR, FINFET Y GAAFET"
 def construct(self):
  self.start();self.set_camera_orientation(phi=65*DEGREES,theta=-65*DEGREES,zoom=1.02)
  g=VGroup(*geom('gaa')).scale(1.20)
  self.cut(title("¿Por qué rodear el canal de un transistor?","Planar → FinFET → GAAFET"),line("Gate ámbar · dieléctrico claro · canal cian",-4.42,33,M),line("La geometría modifica el control electrostático.",-5.45,36,C),line("Modelos esquemáticos 3D · no a escala",-6.23,29,W))
  self.add(g);self.begin_ambient_camera_rotation(rate=.16);self.wait(4.8);self.stop_ambient_camera_rotation()
  # cross section along channel in original linear nMOS
  substrate=rect(6.7,2.15,0,-.27,SUB,SUB);s=rect(1.45,.77,-2.18,.48,C,SI);d=rect(1.45,.77,2.18,.48,C,SI);gate=rect(2.8,.68,0,1.58,A,GATE);ins=rect(2.8,.16,0,1.15,W,INS);chan=rect(2.91,.18,0,.91,C,C)
  self.cut(title("MOSFET: controlar la corriente","nMOS de enriquecimiento · región lineal"),substrate,s,d,ins,gate,Lb("S",-2.18,1.63,35,W),Lb("D",2.18,1.63,35,W),Lb("G",0,2.16,35,A))
  self.show(chan,run=.45)
  el=VGroup(*[Dot([x,.91,0],radius=.08,color=W) for x in [-1.0,-.6,-.2,.2,.6]])
  self.fixed(el);self.play(el.animate.shift(RIGHT*.55),run_time=1.2)
  self.show(Arrow([-2.5,-1.85,0],[2.5,-1.85,0],buff=0,color=C),line("Electrones: S → D",-1.48,33,C),Arrow([2.5,-2.75,0],[-2.5,-2.75,0],buff=0,color=A),line("I_D convencional: D → S",-2.38,33,A),run=.65)
  self.show(line("V_GS > V_TH",-4.07,43,W),line("0 < V_DS < V_GS − V_TH",-5.03,43,C),line("V_DS=0: no corriente neta de canal.",-6.14,29,M),run=.6);self.wait(3.0)
  for k,head,sub,foot in [
   ("planar","MOSFET planar","Compuerta aislada en la cara superior","Al reducir la longitud, importan efectos de canal corto."),
   ("fin","FinFET: el canal en aleta","La compuerta controla tres caras","Mejora el control electrostático frente a planar comparable."),
   ("gaa","GAAFET: rodeá el canal","La compuerta rodea cada nanosheet","Las hojas apiladas forman canales en paralelo.")]:
   self.set_camera_orientation(phi=65*DEGREES,theta=-65*DEGREES,zoom=1.02)
   sub3,ch,di,ga=geom(k);group=VGroup(sub3,ch,di,ga);group.scale(1.20)
   # cross section companion is fixed in frame; native 3D object rotates above.
   cx=cross(k,0,-3.30,.52)
   self.cut(title(head,sub),cx,line("Corte transversal al canal",-4.43,30,M),line(foot,-5.36,33,C),line("Canal cian · dieléctrico claro · gate ámbar",-6.22,29,M))
   self.add(sub3,ch);self.play(FadeIn(di),run_time=.60);self.play(FadeIn(ga),run_time=.65)
   self.begin_ambient_camera_rotation(rate=.16);self.wait(4.1);self.stop_ambient_camera_rotation()
  # explicitly comparative geometry in common view (not physical scale)
  self.cut(title("Compará las arquitecturas","Cortes transversales · no a escala"),Lb("Planar",-2.55,2.58,35,C),Lb("FinFET",0,2.58,35,C),Lb("GAA",2.55,2.58,35,C),
           cross('planar',-2.55,.73,.58),cross('fin',0,.73,.58),cross('gaa',2.55,.73,.58),
           Lb("Superior",-2.55,-1.46,30,A),Lb("Tres caras",0,-1.46,30,A),Lb("Perímetro",2.55,-1.46,30,A),line("El control electrostático depende de la geometría.",-3.35,36,W),line("No implica rendimiento o consumo universal.",-4.65,32,M))
  self.wait(1.0);self.show(line("Dieléctrico separa compuerta de canal.",-5.82,33,C),run=.65);self.wait(3.9)
  # Gate pitch vs gate physical dimension along channel
  base=rect(7.0,1.0,0,.8,SUB,SI);bars=VGroup(*[rect(.68,2.8,x,.8,A,GATE) for x in [-2.35,0,2.35]])
  self.cut(title("¿Qué significa nodo de 2 nm?","Una generación tecnológica, no una dimensión"),base,bars)
  self.show(DoubleArrow([-2.35,2.48,0],[0,2.48,0],buff=0,color=A),Lb("Pitch entre compuertas",-1.17,2.96,29,A),run=.7)
  self.show(DoubleArrow([-.34,-.93,0],[.34,-.93,0],buff=0,color=W),line("Longitud de compuerta",-1.42,33,W),run=.7)
  self.show(line("Pitch metálico ≠ pitch gate ≠ longitud canal",-3.23,36,C),line("Comparar métricas físicas en condiciones iguales.",-4.56,34,M),line("El nodo no es una medida universal.",-5.89,40,A),run=.7);self.wait(4);self.close()
