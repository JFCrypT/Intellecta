from manim import *
import numpy as np,itertools,math
from models import *
config.frame_width=9;config.frame_height=16;config.background_color="#071A28"
BG="#071A28";C="#35E4DE";A="#FFC66D";FG="#F5F8FA";M="#9CB8C6";G="#9DEB75";P="#F687BE";E0="#315568";PN="#102B3B"
def T(s,size=36,col=FG,w=7.85):
 o=Text(str(s),font="DejaVu Sans",font_size=size,color=col,line_spacing=.9)
 if o.width>w:o.scale_to_fit_width(w)
 return o
def title(a,b):return VGroup(T(a,49),T(b,44,C)).arrange(DOWN,buff=.1).move_to([0,6.2,0])
def block(lines,y=-4.5,size=35,col=FG):
 return VGroup(*[T(i,size,col)for i in lines]).arrange(DOWN,buff=.2).move_to([0,y,0])
def box(s,x,y,w=6.8,h=.82,col=C,size=35):
 r=RoundedRectangle(width=w,height=h,corner_radius=.15,stroke_width=2.5,stroke_color=col,fill_color=PN,fill_opacity=1).move_to([x,y,0]);return VGroup(r,T(s,size,FG,w-.12).move_to(r))
def brand(ep):return VGroup(T("INTELLECTA",22,M).move_to([-2.9,7.38,0]),T(ep,22,M,w=3.1).move_to([2.6,7.38,0]))
def head(s,ep,a,b):
 h=title(a,b);s.add(brand(ep),h);return h
def swap(s,h,r,a,b):
 nh=title(a,b);s.play(FadeOut(h),FadeOut(r),run_time=.18);s.play(FadeIn(nh),run_time=.2);return nh
def labels(s,lines,y=-4.5,size=35,col=FG):
 r=block(lines,y,size,col);s.play(FadeIn(r,shift=UP*.15),run_time=.4);return r
def arrow(a,b,col=A):return Arrow(a,b,buff=.04,color=col,stroke_width=3,tip_length=.17)
def cards(s,strings,y=3.2,step=1.25):
 r=VGroup(*[box(z,0,y-i*step,7.65,.95,[C,A,G,P][i%4],35)for i,z in enumerate(strings)])
 s.play(LaggedStart(*[FadeIn(z,shift=UP*.15)for z in r],lag_ratio=.35),run_time=1.15);return r
class EP015(Scene):
 def construct(self):
  h=head(self,"EP015 • P vs NP","¿Verificar una solución","es igual que encontrarla?")
  p={v:np.array([2.75*np.sin(i*TAU/6),1.45+2.75*np.cos(i*TAU/6),0])for i,v in enumerate(V)}
  edges=VGroup(*[Line(p[a],p[b],color=E0,stroke_width=4)for a,b in EDGES])
  nodes=VGroup(*[VGroup(Circle(.33,color=C,stroke_width=3,fill_color=BG,fill_opacity=1).move_to(p[v]),T(v,32,C).move_to(p[v]))for v in V])
  self.add(edges,nodes);ar=VGroup()
  for a,b in zip(V,V[1:]):
   q=Arrow(p[a],p[b],buff=.35,color=A,stroke_width=5,tip_length=.19);ar.add(q)
   pulse=Dot(p[a],color=G,radius=.12);self.add(pulse);self.play(GrowArrow(q),pulse.animate.move_to(p[b]),run_time=.36);self.remove(pulse)
  a=labels(self,["A→B→C→D→E→F","Camino hamiltoniano: visita todos una vez.","Certificado de respuesta sí: lista de vértices."],-4.05,35,A);self.wait(1.1)
  h=swap(self,h,VGroup(edges,nodes,ar,a),"El certificado","se comprueba rápidamente")
  r=cards(self,["1. Contiene los seis vértices","2. Ningún vértice repetido","3. Cada par consecutivo es arista","A B C D E F: válido"],3.35,1.15)
  a=labels(self,["Tamaño y verificación polinomiales","en el tamaño de la entrada.","Certificado = testigo verificable de que SÍ."],-4,35);self.wait(1.4)
  h=swap(self,h,VGroup(r,a),"Pero buscar el camino","puede ser otra historia")
  dots=VGroup(*[Dot([-3.7+(i%24)*.321,4.05-(i//24)*.188,0],radius=.051,color=M)for i in range(720)])
  self.play(FadeIn(dots),run_time=.45);orders=list(itertools.permutations(V));valids=[i for i,x in enumerate(orders)if valid(x)]
  self.play(AnimationGroup(*[dots[i].animate.set_opacity(.06)for i in range(720)if i not in valids],lag_ratio=.001),AnimationGroup(*[dots[i].animate.set_color(G).scale(2)for i in valids],lag_ratio=.03),run_time=1.35)
  a=labels(self,["6! = 720 órdenes; 16 caminos orientados válidos.","10! = 3 628 800; 5040 veces más.","Enumerar es estrategia, no cota inferior."],-3.9,35,A);self.wait(1.5)
  h=swap(self,h,VGroup(dots,a),"Clases de complejidad","¿P es igual a NP?")
  r=cards(self,["P: decisión determinista polinomial","NP: certificado de SÍ, tamaño polinomial","Verificador polinomial"],3.25,1.2)
  # No strict proper-subset visual: formula and equality question.
  eq=T("P ⊆ NP",52,G).move_to([0,-1.1,0]);self.play(FadeIn(eq),run_time=.5);r.add(eq)
  a=labels(self,["No se sabe si P=NP.","NP no significa «no polinomial»."],-3.9,39,A);self.wait(1.7)
  h=swap(self,h,VGroup(r,a),"La pregunta sigue abierta","Camino hamiltoniano NP-completo")
  r=cards(self,["Todo problema NP se reduce a HamPath","Reducción en tiempo polinomial","Si HamPath ∈ P ⇒ P = NP"])
  labels(self,["No hay prueba aceptada de P=NP ni P≠NP.","Camino, no ciclo ni TSP ponderado."],-3.4,35,A);self.wait(2)
class EP016(ThreeDScene):
 def construct(self):
  self.set_camera_orientation(phi=0,theta=-90*DEGREES)
  h=title("¿Toda clase de Hodge","proviene de geometría algebraica?");self.add_fixed_in_frame_mobjects(brand("EP016 • HODGE"),h)
  def fixed(lines,y=-4.8,size=35,col=FG):
   b=block(lines,y,size,col);self.add_fixed_in_frame_mobjects(b);return b
  ax=Axes(x_range=[-1.5,1.5,.5],y_range=[-1.5,1.5,.5],x_length=5.9,y_length=5.9,tips=True,axis_config={"color":M}).move_to([0,1,0])
  circ=ParametricFunction(lambda t:ax.c2p(np.cos(t),np.sin(t)),t_range=[0,TAU],color=C,stroke_width=5)
  self.play(Create(ax),Create(circ),run_time=1.25)
  a=fixed(["x²+y²=1: analogía de ceros reales.","X={P₁=…=Pᵣ=0} ⊂ ℂPᴺ","X es compleja, proyectiva y lisa."],-4.5,35);self.wait(1.4)
  self.play(FadeOut(VGroup(ax,circ,a,h)),run_time=.3)
  h=title("La cohomología compleja","se descompone por tipos");self.add_fixed_in_frame_mobjects(h)
  rs=VGroup()
  for i,z in enumerate(["H²,⁰","H¹,¹","H⁰,²"]):
   b=box(z,-2.55+i*2.55,1.4,2.05,1.45,A if i==1 else C,42);rs.add(b);self.add_fixed_in_frame_mobjects(b);self.wait(.45)
  plus=VGroup(T("⊕",39,FG).move_to([-1.28,1.4,0]),T("⊕",39,FG).move_to([1.28,1.4,0]));self.add_fixed_in_frame_mobjects(plus)
  a=fixed(["H²(X,ℂ)=H²,⁰⊕H¹,¹⊕H⁰,²","Hᵏ(X,ℂ)=⊕ Hᵖ,ᑫ(X), p+q=k","Las clases racionales de tipo (p,p)","son las que pregunta la conjetura."],-3.75,35,A);self.wait(1.7)
  self.play(FadeOut(VGroup(rs,plus,a,h)),run_time=.3)
  h=title("El ejemplo conocido","ℂP¹ dentro de ℂP²");self.add_fixed_in_frame_mobjects(h)
  self.move_camera(phi=62*DEGREES,theta=-50*DEGREES,run_time=.3)
  sph=Surface(lambda u,v:2.4*np.array([np.sin(u)*np.cos(v),np.sin(u)*np.sin(v),np.cos(u)]),u_range=[.005,PI-.005],v_range=[0,TAU],resolution=(10,18),stroke_color=E0,stroke_width=.7,fill_color=C,fill_opacity=.15)
  wire=VGroup(*[ParametricFunction(lambda u,z=z:2.4*np.array([np.sin(z)*np.cos(u),np.sin(z)*np.sin(u),np.cos(z)]),t_range=[0,TAU],color=C,stroke_width=1.8)for z in np.linspace(.35,PI-.35,8)])
  self.play(FadeIn(sph),Create(wire),run_time=.65)
  v=ValueTracker(0);point=always_redraw(lambda:Dot3D(ster((.18+1.8*v.get_value())*np.exp(1j*TAU*v.get_value())),radius=.10,color=A))
  self.add(point)
  a=fixed(["Recta z₂=0: ℂP¹ ⊂ ℂP².","ℂP¹ ≅ S² (esfera de Riemann).","Dibujo solo de la recta, no de ℂP²."],-4.45,35,A)
  self.begin_ambient_camera_rotation(rate=.15);self.play(v.animate.set_value(1),run_time=2.2);self.stop_ambient_camera_rotation()
  b=fixed(["Su clase dual h genera H²(ℂP²,ℚ)."],-6.15,34,G);self.wait(1)
  self.play(FadeOut(VGroup(sph,wire,point,a,b,h)),run_time=.3)
  h=title("Un ciclo algebraico","aporta una clase de Hodge");self.add_fixed_in_frame_mobjects(h)
  rs=VGroup(*[box(z,0,3.5-i*1.35,7.5,.95,C if i<2 else G,35)for i,z in enumerate(["Variedad X lisa proyectiva compleja","Z ⊂ X: codimensión compleja p","[Z] ∈ H²ᵖ(X,ℚ) ∩ Hᵖ,ᵖ(X)"])])
  for b in rs:self.add_fixed_in_frame_mobjects(b);self.wait(.4)
  a=fixed(["Para un divisor D, p=1.","Su clase pertenece al tipo (1,1)."],-3.2,37);self.wait(1.8)
  self.play(FadeOut(VGroup(rs,a,h)),run_time=.3)
  h=title("El mapa de clases","y la pregunta abierta");self.add_fixed_in_frame_mobjects(h)
  b1=box("Ciclos codim. p con coeficientes ℚ",0,3.75,7.6,1.15,C,35);b2=box("Clases racionales Hodge (p,p)",0,1.3,7.6,1.15,G,35)
  ar=arrow(b1.get_bottom(),b2.get_top());lab=T("mapa de clase",32,A).move_to([2.2,2.55,0]);self.add_fixed_in_frame_mobjects(b1);self.wait(.4);self.add_fixed_in_frame_mobjects(ar,lab,b2);self.wait(.6)
  ask=box("¿Es sobreyectivo?",0,-.8,6.6,1.05,P,41);self.add_fixed_in_frame_mobjects(ask)
  a=fixed(["α=Σ qᵢ[Zᵢ], qᵢ∈ℚ","Zᵢ: ciclos de codimensión p.","Caso general abierto; ejemplo ≠ prueba."],-4,36,A);self.wait(2.2)
class EP017(Scene):
 def construct(self):
  h=head(self,"EP017 • YANG–MILLS","¿Por qué las excitaciones","tienen una energía mínima?")
  axis=arrow([-3.4,-2.8,0],[-3.4,4.65,0],C);r=VGroup(axis,T("E",34,C).move_to([-3.4,4.95,0]));self.add(r)
  vac=Line([-3.05,-2.4,0],[3.3,-2.4,0],color=C,stroke_width=5);lab=T("Vacío E=0",32,C).next_to(vac,DOWN,buff=.12);r.add(vac,lab);self.play(Create(vac),FadeIn(lab),run_time=.5)
  exc=Line([-3.05,.15,0],[3.3,.15,0],color=A,stroke_width=5);self.play(Create(exc),run_time=.6);r.add(exc)
  for y in [.93,1.7,2.5,3.3]:
   z=Line([-3.05,y,0],[3.3,y,0],color=E0,stroke_width=3);r.add(z);self.play(Create(z),run_time=.20)
  ar=arrow([-1.3,-2.25,0],[-1.3,0,0]);txt=T("Δ > 0",49,A).move_to([.4,-1.1,0]);r.add(ar,txt);self.play(GrowArrow(ar),FadeIn(txt),run_time=.6)
  a=labels(self,["spec(H) ∩ (0,Δ) = ∅","Espectro cualitativo, sin unidades.","Brecha postulada; no prueba ni valor medido."],-4.7,34,A);self.wait(1.4)
  h=swap(self,h,VGroup(r,a),"Gauge local","cambiar la descripción")
  grid=np.linspace(-2.7,2.7,5);r=VGroup(*[Line([x,-2.2,0],[x,3.2,0],color=E0,stroke_width=2)for x in grid],*[Line([-2.7,y+.5,0],[2.7,y+.5,0],color=E0,stroke_width=2)for y in grid])
  self.add(r);v=ValueTracker(0)
  arr=VGroup()
  for j,x in enumerate(grid):
   for k,y in enumerate(grid):
    z=always_redraw(lambda x=x,y=y,j=j,k=k:Arrow([x,y+.5,0],[x+.52*np.cos((j+k)*.8+v.get_value()*(1+.12*j)),y+.5+.52*np.sin((j+k)*.8+v.get_value()*(1+.12*j)),0],buff=0,color=A,stroke_width=2.7,tip_length=.13))
    arr.add(z)
  self.add(arr);self.play(v.animate.set_value(PI),run_time=2.3)
  a=labels(self,["A′=g⁻¹Ag+g⁻¹dg; F′=g⁻¹Fg","Esquema de elección local de gauge.","Observables gauge-invariantes no cambian."],-4.6,34);self.wait(1.3)
  h=swap(self,h,VGroup(r,arr,a),"La curvatura","de una conexión")
  r=cards(self,["Conexión A (1-forma)","Curvatura F = dA + A∧A","No abeliano: A∧A no se anula en general","Abeliano: F=dA"],3.2,1.2)
  a=labels(self,["El producto incluye estructura del álgebra.","No es una fuerza dibujada en una red."],-4,35,A);self.wait(1.7)
  h=swap(self,h,VGroup(r,a),"¿La discretización","resuelve el problema?")
  def lattice(n):
   xx=np.linspace(-3,3,n);yy=xx+.5
   return VGroup(*[Line([x,yy[0],0],[x,yy[-1],0],color=E0,stroke_width=2)for x in xx],*[Line([xx[0],y,0],[xx[-1],y,0],color=E0,stroke_width=2)for y in yy],*[Dot([x,y,0],radius=.065,color=C)for x in xx for y in yy])
  gr=lattice(4);self.play(Create(gr),run_time=.45)
  tag=T("Espaciado a",37,A).move_to([0,-3,0]);self.add(tag)
  for n in [6,10,16]:
   nxt=lattice(n);self.play(FadeOut(gr),FadeIn(nxt),run_time=.55);gr=nxt
  a=labels(self,["Esquema 2D de refinamiento: a→0.","No prueba existencia ni brecha en continuo."],-4.85,35);self.wait(1.6)
  h=swap(self,h,VGroup(gr,tag,a),"El problema del milenio","sigue abierto")
  r=cards(self,["Para todo G compacto simple","Teoría cuántica Yang–Mills sobre ℝ⁴","Existencia no trivial y rigurosa","Brecha de masa Δ>0"],3.35,1.2)
  labels(self,["Hay evidencia física y numérica,","no una demostración matemática general."],-4.35,37,A);self.wait(2)
