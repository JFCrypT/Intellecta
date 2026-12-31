"""CAD, IA, impresión 3D: exact dossier examples, native Manim and actual FreeCAD validation."""
from manim import *
import numpy as np, math
config.frame_width=9;config.frame_height=16;config.pixel_width=540;config.pixel_height=960;config.frame_rate=24
BG="#071A28";CY="#35E4DE";AM="#FFC66D";WH="#F5F8FA";SO="#A4BDC8";GR="#355567";PK="#FF82B3";DARK="#0C2A38";TEAL="#167C81"
config.background_color=BG
def T(s,y=0,size=30,c=WH,bold=False,x=0,width=8.0,font="DejaVu Sans"):
 a=Text(s,font=font,font_size=size,color=c,weight="BOLD" if bold else "NORMAL",line_spacing=.95)
 if a.width>width:a.scale_to_fit_width(width)
 return a.move_to([x,y,0])
def v(x,y,z=0):return np.array([x,y,z],float)
def face(ps,color=TEAL,edge=CY,shade=True):return Polygon(*ps,fill_color=color,fill_opacity=1,stroke_color=edge,stroke_width=.7,shade_in_3d=shade)
def ringblock(D=8,L=40,W=30,H=10,scale=.13,solid=False,topshade=False):
 # real 3D surfaces: dimensions proportional to model; radial ring with exact rectangular boundary
 x=L/2*scale;y=W/2*scale;z=H/2*scale;r=D/2*scale
 corners=[v(-x,-y),v(x,-y),v(x,y),v(-x,y)]
 group=VGroup()
 for i in range(4):
  a,b=corners[i],corners[(i+1)%4];group.add(face([a+OUT*z,b+OUT*z,b+IN*z,a+IN*z],"#14606A"))
 if solid:
  group.add(face([p+OUT*z for p in corners],"#25999B"),face([p+IN*z for p in corners],"#0D4650"));return group
 theta=sorted(set([round(float(a),12) for a in np.linspace(0,2*np.pi,49)]+[round(float(a%(2*np.pi)),12) for a in [math.atan2(y,x),math.atan2(y,-x),math.atan2(-y,-x),math.atan2(-y,x)]]))
 for a,b in zip(theta[:-1],theta[1:]):
  d1=v(np.cos(a),np.sin(a));d2=v(np.cos(b),np.sin(b))
  def outer(d):
   return d*min(x/max(abs(d[0]),1e-12),y/max(abs(d[1]),1e-12))
  o1,o2=outer(d1),outer(d2);i1,i2=d1*r,d2*r
  group.add(face([o1+OUT*z,o2+OUT*z,i2+OUT*z,i1+OUT*z],"#25999B","#25999B",shade=topshade))
  # Bottom is occluded at every camera angle used; omit invisible underside from preview.
  group.add(face([i1+OUT*z,i2+OUT*z,i2+IN*z,i1+IN*z],"#246075","#246075"))
 # outlines emphasize true opening, not a painted circle
 for zz in ([] if topshade else [z]):
  group.add(VMobject(color=CY,stroke_width=1.8).set_points_as_corners([v(r*np.cos(a),r*np.sin(a),zz) for a in theta]))
 return group
def cylinder(D,H,scale=.13,color=AM):
 r=D*scale/2;z=H*scale/2;angs=np.linspace(0,2*np.pi,49);a=[v(r*np.cos(t),r*np.sin(t)) for t in angs]
 g=VGroup(face([q+OUT*z for q in a[:-1]],"#D8A652",AM),face([q+IN*z for q in a[:-1]],"#AD7D37",AM))
 for u,w in zip(a[:-1],a[1:]):g.add(face([u+OUT*z,w+OUT*z,w+IN*z,u+IN*z],"#A67231",AM))
 return g
def top(D=8,sc=.15):
 rect=Rectangle(width=40*sc,height=30*sc,stroke_color=CY,fill_color=TEAL,fill_opacity=.8,stroke_width=4)
 h=Circle(radius=D*sc/2,color=AM,fill_color=BG,fill_opacity=1,stroke_width=3)
 return VGroup(rect,h)
def codeblock(lines,y=0):
 txt=VGroup(*[T(s,0,25,WH if not s.startswith("#") else SO,font="DejaVu Sans Mono") for s in lines]).arrange(DOWN,aligned_edge=LEFT,buff=.18).move_to([0,y,0])
 if txt.width>7.7:txt.scale_to_fit_width(7.7)
 box=RoundedRectangle(width=8,height=txt.height+.65,corner_radius=.18,fill_color=DARK,fill_opacity=1,stroke_color=GR).move_to(txt)
 return VGroup(box,txt)
class Base(ThreeDScene):
 ep=""
 def brand(self):
  self.b=VGroup(T("INTELLECTA / "+self.ep,7.25,23,CY,True,-2.38),T("CAD · IMPRESIÓN 3D",7.25,20,SO,True,2.43,width=3.8));self.add_fixed_in_frame_mobjects(self.b)
 def fixed(self,*g):self.add_fixed_in_frame_mobjects(*g);return g[0] if len(g)==1 else VGroup(*g)
 def h(self,title,subtitle):self.fixed(T(title,6.05,44,WH,True),T(subtitle,4.8,26,SO,True))
 def stat(self,s,a=None):
  self.fixed(T(s,-4.9,35,AM,True))
  if a:self.fixed(T(a,-6,25,SO))
 def clean(self):
  for m in list(self.mobjects):
   if m is not self.b:
    self.remove_fixed_in_frame_mobjects(m);self.remove(m)
 def cam(self):self.set_camera_orientation(phi=62*DEGREES,theta=-55*DEGREES,zoom=1)
 def straight(self):self.set_camera_orientation(phi=0,theta=-90*DEGREES,zoom=1)
 def exhibit(self,obj,sec=2.4):
  self.add(obj);self.play(Rotate(obj,angle=52*DEGREES,axis=OUT,about_point=ORIGIN),run_time=sec,rate_func=linear)
class EP079(Base):
 ep="EP079"
 def construct(self):
  self.brand();self.cam();self.h("¿Una pieza 3D\na partir de código?","REQUISITOS → IA / CÓDIGO REVISABLE → FREECAD → VERIFICACIÓN")
  g=ringblock(8);self.exhibit(g,2.7);self.stat("40 × 30 × 10 mm · agujero Ø8","IA propone; vos definís, revisás y verificás.");self.wait(.8);self.clean()
  self.straight();self.h("Definí los parámetros","L = 40  ·  W = 30  ·  H = 10  ·  D = 8 mm")
  g=top();self.fixed(g);self.play(GrowFromCenter(g),run_time=.8)
  self.fixed(Line(v(-3,2.66),v(3,2.66),color=AM),T("40 mm",3.02,27,AM),Line(v(-3.31,-2.25),v(-3.31,2.25),color=AM),T("30 mm",0,24,AM,x=-3.65,width=.75),Line(v(-.6,0),v(.6,0),color=AM),T("Ø8",-.95,29,AM,True));self.stat("H = 10 mm","Orificio central pasante");self.wait(1.3);self.clean()
  self.h("FreeCAD: código paramétrico","Consola Python · bloque 1")
  q=codeblock(["import FreeCAD as App, Part","import math","L,W,H,D = 40,30,10,8","base = Part.makeBox(L,W,H)","centro = App.Vector(L/2,W/2,0)","agujero = Part.makeCylinder(","    D/2,H,centro)"],.35);self.fixed(q);self.stat("Dos sólidos: bloque y cilindro","Ejecutá en la consola Python o como macro.");self.wait(3);self.clean()
  self.cam();self.h("Restá el cilindro","Diferencia booleana · bloque − cilindro")
  b=ringblock(solid=True);c=cylinder(8,10).shift(OUT*2.6);self.add(b,c);self.play(c.animate.shift(IN*2.6),run_time=1.1,rate_func=linear);self.remove(b,c);g=ringblock(8);self.add(g);self.play(Rotate(g,angle=54*DEGREES,axis=OUT),run_time=1.9,rate_func=linear)
  self.stat("V ≈ 11 497,345 mm³","V = LWH − π(D/2)²H");self.wait(.9);self.clean()
  self.straight();self.h("Verificá antes de exportar","Consola Python · bloque 2")
  q=codeblock(["pieza = base.cut(agujero)","V = L*W*H-math.pi*(D/2)**2*H","assert pieza.isValid()","assert len(pieza.Solids)==1","assert abs(pieza.Volume-V)<1e-6","Part.show(pieza)","pieza.exportStl('bloque.stl')"],.40);self.fixed(q);self.stat("FreeCAD 1.0.0: PASS real","Sólido válido ≠ garantía de impresión · STL: revisar escala");self.wait(3);self.clean()
  self.h("Cambiá D y regenerá","Mismo bloque · D = 8 → 10 mm")
  tr=ValueTracker(8)
  rect=top(8)[0];self.fixed(rect)
  h=always_redraw(lambda:Circle(radius=.075*tr.get_value(),fill_color=BG,fill_opacity=1,color=AM,stroke_width=4))
  lab=always_redraw(lambda:T("D = %.2f mm"%tr.get_value(),3.1,32,AM,True))
  vol=always_redraw(lambda:T("V = %.3f mm³"%(12000-np.pi*(tr.get_value()/2)**2*10),-4.9,35,AM,True))
  self.fixed(h,lab,vol,T("Reejecutar, validar y exportar",-6,27,SO));self.play(tr.animate.set_value(10),run_time=2.4,rate_func=linear);self.wait(1.2)
class EP080(Base):
 ep="EP080"
 def construct(self):
  self.brand();self.cam();self.h("¿Cómo entiende una\npieza la impresora?","STL: MALLA → ORCASLICER: PERFIL → CAPAS → G-CODE")
  bed=face([v(-3.6,-2.9,-.67),v(3.6,-2.9,-.67),v(3.6,2.9,-.67),v(-3.6,2.9,-.67)],"#143949",GR)
  g=ringblock(8).shift(OUT*1.9);self.add(bed,g);self.play(g.animate.shift(IN*1.9),run_time=1.5);self.play(Rotate(g,angle=35*DEGREES,axis=OUT),run_time=1.5);self.stat("Base 40 × 30 mm","Orificio vertical; orientación y perfil afectan soportes/acabado.");self.wait(.9);self.clean()
  self.straight();self.h("La altura se divide en capas","Altura nominal uniforme · primera capa incluida")
  stack=VGroup(*[Rectangle(width=6.15,height=.102,fill_color=AM if j==0 else TEAL if j%2 else "#165A70",fill_opacity=1,stroke_width=.35,color=CY).move_to(v(0,-2.60+j*.106)) for j in range(50)])
  self.fixed(T("10 mm",0,25,SO,x=-3.75,width=.8));self.play(LaggedStart(*[FadeIn(q) for q in stack],lag_ratio=.025),run_time=2.2);self.fixed(T("Primera capa: 0,2 mm", -3.05,27,AM,True));self.stat("N = H/h = 10/0,2 = 50","Solo si todas las capas miden 0,2 mm; otras alturas modifican N.");self.wait(1.3);self.clean()
  self.h("Paredes y relleno","Boquilla 0,4 mm · ancho nominal 0,45 mm · 3 paredes")
  # schematic plan, not exact slicer paths; dimensions proportional, clearance from hole walls.
  sc=.15;ext=VGroup(*[Rectangle(width=40*sc-.135*j,height=30*sc-.135*j,color=CY,stroke_width=3) for j in range(3)]);holes=VGroup(*[Circle(radius=(4+.45*j)*sc,color=AM,stroke_width=3) for j in range(3)])
  inf=[]
  for yy in np.linspace(-1.9,1.9,12):
   r=.87
   if abs(yy)<r:
    xx=np.sqrt(r*r-yy*yy);inf.extend([Line(v(-2.75,yy),v(-xx,yy),color=SO),Line(v(xx,yy),v(2.75,yy),color=SO)])
   else:inf.append(Line(v(-2.75,yy),v(2.75,yy),color=SO))
  self.play(LaggedStart(*[Create(x) for x in ext],lag_ratio=.3),run_time=.8);self.play(LaggedStart(*[Create(x) for x in holes],lag_ratio=.3),run_time=.8);self.play(LaggedStart(*[Create(x) for x in inf],lag_ratio=.08),run_time=1.2)
  self.stat("3 paredes · relleno 20 %","Perfil ilustrativo; esquema no generado por OrcaSlicer.");self.wait(1.0)
  self.fixed(T("Revisá contornos, agujero y soportes si hacen falta",3.7,26,AM,True));self.wait(1.6);self.clean()
  self.h("Del STL al G-code","Fragmento ilustrativo · no es archivo listo para imprimir")
  q=codeblock(["G21  ; unidades mm","G90  ; XYZ absolutos","M83  ; extrusión relativa","G1 X10 Y10 Z0.2 F1200","G1 X30 Y10 E0.70 F900"],1.9);self.fixed(q)
  arrow=Line(v(-2.8,-1.3),v(2.8,-1.3),color=CY,stroke_width=5);dot=Dot(arrow.get_start(),color=AM,radius=.12);self.fixed(arrow,dot,T("X=10",-1.85,27,SO,x=-2.8),T("X=30",-1.85,27,SO,x=2.8))
  self.play(MoveAlongPath(dot,arrow),run_time=2.1,rate_func=linear)
  self.stat("G1 mueve e incluso extruye","E=0,70 relativo a esa orden · revisar perfil y firmware.");self.wait(1.4)
class EP081(Base):
 ep="EP081"
 def construct(self):
  self.brand();self.cam();self.h("¿Por qué no encaja\nuna pieza de 8 mm?","NOMINAL ≠ MEDIDO · DISEÑO, MATERIAL Y PROCESO")
  plate=ringblock(8.2,topshade=True);shaft=cylinder(8,16).shift(OUT*2.9);self.add(plate,shaft)
  self.play(shaft.animate.shift(IN*1.18),run_time=2.1,rate_func=linear);self.stat("Agujero Ø8,2 / eje Ø8,0 mm","Alineación ideal; no es fabricación ni prueba de encastre.");self.wait(1);self.clean()
  self.straight();self.h("Diseñá la holgura","Vista concéntrica · diámetro del agujero menos diámetro del eje")
  R=2.85;outer=Circle(radius=R,color=CY,fill_color=TEAL,fill_opacity=1,stroke_width=3);inner=Circle(radius=R*(8/8.2),color=AM,fill_color="#416579",fill_opacity=1,stroke_width=2.5);self.fixed(outer);self.play(GrowFromCenter(inner),run_time=.8)
  self.fixed(T("Ø8,0 eje",0,31,WH,True),T("Ø8,2 agujero",3.30,27,CY,True));self.stat("C = 8,2 − 8,0 = 0,2 mm","Holgura radial nominal C/2 = 0,1 mm, si son concéntricos.");self.wait(1.8);self.clean()
  self.h("Considerá la variación","Eje 8,0 ±0,1 mm · agujero 8,2 ±0,1 mm")
  xx=lambda a:-3.3+6.6*(a-7.8)/.6
  axis=Line(v(xx(7.8),-1.8),v(xx(8.4),-1.8),color=SO);self.fixed(axis)
  for a in np.arange(7.8,8.41,.1):self.fixed(Line(v(xx(a),-1.8),v(xx(a),-1.66),color=SO),T(f"{a:.1f}".replace(".",","),-2.22,25,SO,x=xx(a)))
  for lo,hi,y,c,s in [(7.9,8.1,1.65,AM,"Eje"),(8.1,8.3,-.15,CY,"Agujero")]:
   self.fixed(T(s,y+.55,33,c,True,x=(xx(lo)+xx(hi))/2));self.play(Create(Line(v(xx(lo),y),v(xx(hi),y),color=c,stroke_width=12)),run_time=.85)
  self.play(Create(DashedLine(v(xx(8.1),1.65),v(xx(8.1),-.15),color=WH)),run_time=.6)
  self.stat("Cmin = 0  ·  Cmax = 0,4 mm","Cmin=Dh,min−Ds,max; Cmax=Dh,max−Ds,min");self.fixed(T("No garantiza ajuste libre",-6.65,29,PK,True));self.wait(1.6);self.clean()
  self.h("Probá una placa de calibración","Propuesta · eje nominal Ø8 mm")
  plate=RoundedRectangle(width=7.6,height=2.65,corner_radius=.2,color=CY,fill_color=TEAL,fill_opacity=.8);self.fixed(plate)
  for i,d in enumerate([8,8.2,8.4,8.6]):
   x=-2.76+1.84*i;circle=Circle(radius=d*.085,color=AM,fill_color=BG,fill_opacity=1).move_to(v(x,0));self.play(GrowFromCenter(circle),run_time=.55);self.fixed(T("%.1f mm"%d,-1.85,27,AM,True,x=x,width=1.6))
  self.stat("Medí y probá el eje real","Probeta propuesta; no hay resultado físico.");self.wait(1.3);self.clean()
  self.h("Corregí con mediciones reales","Ejemplo hipotético: nominal 8,2 mm; medido 8,0 mm")
  tr=ValueTracker(8.2);rect=Rectangle(width=6,height=5.5,fill_color=TEAL,fill_opacity=.8,color=CY);self.fixed(rect,T("Detalle ampliado (no a escala del bloque)",3.75,23,SO))
  inner=always_redraw(lambda:Circle(radius=.30*tr.get_value(),color=AM,fill_color=BG,fill_opacity=1));self.fixed(inner)
  lab=always_redraw(lambda:T("D = %.2f mm"%tr.get_value(),3.1,32,AM,True));self.fixed(lab);self.play(tr.animate.set_value(8),run_time=1.7)
  self.stat("e_D = Dmed − Dnom = −0,2 mm","Ajustar CAD/compensación XY y volver a medir.");self.wait(1.4);self.clean()
  self.h("Cerrá el ciclo de ingeniería","No extrapoles una tolerancia universal")
  tags=["DISEÑAR","FABRICAR","MEDIR","AJUSTAR"];points=[v(0,2.7),v(2.4,0),v(0,-2.7),v(-2.4,0)]
  for i in range(4):
   a=points[i];b=points[(i+1)%4];g=Arrow(a,b,buff=.72,color=CY,stroke_width=4);self.play(GrowArrow(g),run_time=.32);self.fixed(T(tags[i],a[1],28,AM,True,x=a[0],width=2.3))
  self.stat("Repetir y verificar","Material, orientación, máquina y calibración importan.");self.wait(1.5)
