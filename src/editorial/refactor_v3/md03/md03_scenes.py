"""Native Manim 0.19, MD03 v3 visual redesign. 540x960@24, silent."""
from manim import *
import numpy as np, json
from pathlib import Path
from md03_models import *
config.background_color="#071A28";config.frame_width=9;config.frame_height=16
BG="#071A28";TEAL="#35E4DE";AMBER="#FFC66D";WHITE="#F5F8FA";MUTED="#9CB8C6";GRID="#315568";ROSE="#F687BE";GREEN="#9DEB75";LAV="#AC9BFF"
PALETTE={1:TEAL,2:AMBER,3:ROSE,4:GREEN}
def tr(v):
 aliases={"ECU":"EC","COL":"CO","VEN":"VE","GUY":"GY","SUR":"SR","GUF":"GF","BRA":"BR","PER":"PE","BOL":"BO","CHL":"CL","PRY":"PY","ARG":"AR","URY":"UY"}
 if v in aliases:return aliases[v]
 return str(v).translate(str.maketrans('12345','₁₂₃₄₅')) if str(v)[0] in ('u','v','w') and len(str(v))>1 else str(v)
def p(x):return np.r_[np.array(x,float)[:2],0.]
def T(s,size=36,c=WHITE,w=7.8):
 o=Text(s,font="DejaVu Sans",font_size=size,color=c,line_spacing=.85)
 if o.width>w:o.scale_to_fit_width(w)
 return o
def title(a,b):
 return VGroup(T(a,51,WHITE),T(b,46,TEAL)).arrange(DOWN,buff=.12).move_to([0,6.2,0])
def body(lines,y=-5.4,size=36,c=WHITE,w=7.8):
 if isinstance(lines,str):lines=[lines]
 return VGroup(*[T(s,size,c,w) for s in lines]).arrange(DOWN,buff=.20).move_to([0,y,0])
def swap(old,new,d=.3):
 return Succession(FadeOut(old,run_time=d*.4),FadeIn(new,run_time=d*.6))
def header(s,ep,h):
 s.add(T("INTELLECTA",22,MUTED).move_to([-2.9,7.4,0]),T(ep,22,MUTED).move_to([2.65,7.4,0]),h)
def circlepos(v,r=2.9,y=.35,phase=PI/2):
 return {a:(r*np.cos(phase-2*PI*i/len(v)),y+r*np.sin(phase-2*PI*i/len(v))) for i,a in enumerate(v)}
def gdraw(V,E,P,rad=.34,col=None):
 e={};n={}
 for a,b in E:
  e[a,b]=Line(p(P[a]),p(P[b]),buff=rad,color=GRID,stroke_width=6).set_z_index(1)
 for a in V:
  color=(col or {}).get(a,MUTED)
  n[a]=VGroup(Circle(radius=rad,stroke_width=4,stroke_color=color,fill_color=BG,fill_opacity=1),
              T(tr(a),31 if rad>=.30 else 20,w=rad*2-.07)).move_to(p(P[a])).set_z_index(5)
 return e,n
def ekey(E,a,b):return (a,b) if (a,b) in E else (b,a)
def recolor(n,c):
 return AnimationGroup(n[0].animate.set_fill(c,opacity=.78).set_stroke(c,width=4),n[1].animate.set_color(BG))
def markcross(s,coord):
 ring=Circle(radius=.23,color=ROSE,stroke_width=5).move_to(p(coord)).set_z_index(8)
 s.play(Create(ring),run_time=.27);s.play(Indicate(ring,color=ROSE,scale_factor=1.4),run_time=.38)
 return ring
def fadegraphs(s,*groups,d=.4):
 mobs=[]
 for g in groups:
  if isinstance(g,dict):mobs+=list(g.values())
  elif isinstance(g,(list,tuple)):mobs+=list(g)
  else:mobs.append(g)
 s.play(FadeOut(VGroup(*mobs)),run_time=d)
def graph_appear(s,V,E,P,rt=.60,rad=.34,col=None):
 es,ns=gdraw(V,E,P,rad,col)
 s.play(Create(VGroup(*es.values())),FadeIn(VGroup(*ns.values())),run_time=rt)
 return es,ns
def g33pos():
 return {a:(-2.6,2.8-2.6*i) for i,a in enumerate(K33V[:3])}|{a:(2.6,2.8-2.6*i) for i,a in enumerate(K33V[3:])}
class EP106(Scene):
 def construct(self):
  h=title("¿Un cruce prueba","que no es planar?")
  header(self,"EP106 • PLANARIDAD",h)
  es,ns=gdraw(K4V,K4E,K4S,.35);self.add(*es.values(),*ns.values())
  d1=ekey(es,"2","4");d2=ekey(es,"1","3")
  self.play(es[d1].animate.set_color(ROSE),es[d2].animate.set_color(ROSE),run_time=.30)
  r=markcross(self,(0,.70))
  n=body("K₄: 4 vértices y 6 aristas", -4.45,40,WHITE)
  self.play(FadeIn(n),run_time=.3)
  # Reroute only the crossed edge. Same p29 class drawing with exterior path.
  way=[p(K4S["2"])+np.array([0,.35,0]),p((2.5,4.25)),p((-3.45,4.25)),p((-3.45,-1.35)),p(K4S["4"])+np.array([-.35,0,0])]
  outside=VMobject(color=TEAL,stroke_width=7).set_points_as_corners(way).set_z_index(2)
  self.play(Transform(es[d1],outside),es[d2].animate.set_color(TEAL),FadeOut(r),run_time=1.6)
  nh=title("¡Sí es planar!","Mismas 6 aristas, sin cruces")
  nn=body(["Una arista puede dibujarse por fuera.","Planar ⇔ existe un dibujo sin cruces."],-5.35,37,WHITE)
  self.play(swap(h,nh,.35),swap(n,nn,.35),run_time=.35);h=nh;n=nn
  self.wait(1.6)
  # Full tetrahedron coordinates, rotated physically with orthographic projection.
  nh=title("K₄ también es","el esqueleto de un tetraedro")
  self.play(swap(h,nh,.5),FadeOut(VGroup(*es.values(),*ns.values(),n)),run_time=.5);h=nh
  coords=np.array([[1,1,1],[-1,-1,1],[-1,1,-1],[1,-1,-1]],float)
  angle=ValueTracker(.1)
  def obj():
   a=angle.get_value();b=.55
   R=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]])
   S=np.array([[1,0,0],[0,np.cos(b),-np.sin(b)],[0,np.sin(b),np.cos(b)]])
   xyz=coords@R.T@S.T
   P={v:(1.65*xyz[i,0],1.65*xyz[i,1]+.5) for i,v in enumerate(K4V)}
   depth={v:xyz[i,2] for i,v in enumerate(K4V)}
   # edge brightness encodes depth, not a physical obstruction.
   ee,nn=gdraw(K4V,K4E,P,.32)
   for (u,v),edge in ee.items():
    edge.set_color(TEAL).set_opacity(.45+.14*((depth[u]+depth[v])/2+1))
   for v in K4V:nn[v][0].set_stroke(TEAL,4).set_fill("#123E43",opacity=.85)
   return VGroup(*ee.values(),*nn.values())
  tetra=always_redraw(obj);self.add(tetra)
  n=body(["Proyección de un modelo espacial en ℝ³.","No prueba planaridad: se exige dibujo en ℝ²."],-5.25,36,WHITE)
  self.play(FadeIn(n),angle.animate.set_value(3.9),run_time=3.35,rate_func=linear)
  self.wait(.65);tetra.clear_updaters()
  nh=title("K₅: ahora sí","una imposibilidad")
  self.play(swap(h,nh,.42),FadeOut(VGroup(tetra,n)),run_time=.42);h=nh
  PP=circlepos(K5V,3.03,.5);es,ns=gdraw(K5V,K5E,PP)
  self.add(*ns.values())
  for edge in es.values():self.play(Create(edge),run_time=.13)
  n=body(["n = 5    m = 10","Simple, conexo, planar; n ≥ 3.","m ≤ 3n − 6 = 9"],-5.1,37,WHITE)
  self.play(FadeIn(n),run_time=.32)
  result=body("10 > 9   ⇒   K₅ no es planar",-6.6,42,ROSE);self.play(FadeIn(result),run_time=.25)
  self.wait(2.0)
  nh=title("K₃,₃: ¿tres usuarios","con tres servicios sin cruces?")
  self.play(swap(h,nh,.42),FadeOut(VGroup(*es.values(),*ns.values(),n,result)),run_time=.42);h=nh
  PP=g33pos();es,ns=gdraw(K33V,K33E,PP,col={v:TEAL if v.startswith('v') else AMBER for v in K33V})
  self.add(*ns.values())
  for key,ed in es.items():ed.set_color(TEAL);self.play(Create(ed),run_time=.16);ed.set_color(GRID)
  n=body(["n = 6    m = 9","Cota general: 9 ≤ 12  •  no concluye."],-4.7,37,WHITE)
  self.play(FadeIn(n),run_time=.3);self.wait(1.25)
  nn=body(["Bipartito, simple, conexo; n ≥ 3.","Cota planar: m ≤ 2n − 4","9 > 8  ⇒  K₃,₃ no es planar"],-5.25,37,WHITE)
  self.play(swap(n,nn,.34),run_time=.34);n=nn
  self.wait(2.0)
  nh=title("Conclusión","Un dibujo no es el grafo")
  nn=body(["K₄: planar.","K₅ y K₃,₃: no planares.","Las cotas son necesarias, no suficientes."],-5.25,37,TEAL)
  self.play(swap(h,nh,.4),swap(n,nn,.4),run_time=.4)
  self.wait(2.30)

class EP107(Scene):
 def construct(self):
  h=title("¿Cuántas regiones","tiene un cubo plano?")
  header(self,"EP107 • EULER",h)
  es,ns=gdraw(QV,QE,QP,.29);self.add(*es.values(),*ns.values())
  n=body("Contá también la región exterior.",-4.6,38,WHITE);self.add(n)
  # Exact graph Q3 of slide p35, including the outside.
  areas=[];labs=[]
  for i,F in enumerate(QF[:5],1):
   color=[TEAL,AMBER,ROSE,LAV,GREEN][i-1]
   region=Polygon(*[p(QP[v]) for v in F],stroke_width=0,fill_color=color,fill_opacity=.30).set_z_index(0)
   center=np.mean([p(QP[v]) for v in F],axis=0)
   lab=T("R"+str(i).translate(str.maketrans("12345","₁₂₃₄₅")),36,WHITE).move_to(center).set_z_index(4)
   areas.append(region);labs.append(lab)
   self.play(FadeIn(region),FadeIn(lab),run_time=.46)
  ext=VGroup(DashedVMobject(Rectangle(width=6.8,height=6.8,color=AMBER,stroke_width=3).move_to([0,.4,0]),num_dashes=36),T("R₆: exterior no acotado",33,AMBER).move_to([0,-3.55,0]))
  self.play(Create(ext[0]),FadeIn(ext[1]),run_time=.45)
  nn=body(["n = 8   m = 12   f = 6","n − m + f = 8 − 12 + 6 = 2"],-5.4,40,TEAL)
  self.play(swap(n,nn,.36),run_time=.36);n=nn;self.wait(1.5)
  nh=title("Fórmula de Euler","Un grafo plano conexo")
  self.play(swap(h,nh,.35),run_time=.35);h=nh
  self.wait(1.15)
  # K4 triangular embedding retained as the old v1.1 additional illustration.
  nh=title("De caras a aristas","Cada arista aporta 2 lados")
  self.play(swap(h,nh,.46),FadeOut(VGroup(*es.values(),*ns.values(),*areas,*labs,ext,n)),run_time=.46);h=nh
  es,ns=graph_appear(self,K4V,K4E,K4T,rad=.33)
  F4=[["1","2","4"],["2","3","4"],["3","1","4"]]
  areas=[];labs=[]
  for i,F in enumerate(F4,1):
   region=Polygon(*[p(K4T[v]) for v in F],stroke_width=0,fill_color=[TEAL,AMBER,ROSE][i-1],fill_opacity=.30).set_z_index(0)
   lab=T("R"+str(i),33).move_to(np.mean([p(K4T[v]) for v in F],axis=0)).set_z_index(4)
   areas.append(region);labs.append(lab);self.play(FadeIn(region),FadeIn(lab),run_time=.4)
  ext=T("R₄ exterior",31,AMBER).move_to([0,-3.3,0]);self.play(FadeIn(ext),run_time=.22)
  n=body(["K₄: 4 − 6 + 4 = 2","Simple, conexo, planar; n ≥ 3."],-4.68,38,WHITE)
  self.play(FadeIn(n),run_time=.29)
  eq=body("3f ≤ 2m   ⇒   m ≤ 3n − 6",-6.35,43,TEAL);self.play(FadeIn(eq),run_time=.32)
  self.wait(2.0)
  nh=title("Sin triángulos","La cota se vuelve más fuerte")
  self.play(swap(h,nh,.43),FadeOut(VGroup(*es.values(),*ns.values(),*areas,*labs,ext,n,eq)),run_time=.43);h=nh
  PP=g33pos();es,ns=graph_appear(self,K33V,K33E,PP,col={v:TEAL if v.startswith('v') else AMBER for v in K33V})
  n=body(["Si además no hay ciclos de longitud 3:","4f ≤ 2m  ⇒  m ≤ 2n − 4"],-4.75,36,WHITE)
  self.play(FadeIn(n),run_time=.26);self.wait(1.15)
  eq=body("K₃,₃: 9 > 2·6 − 4 = 8",-6.40,42,ROSE)
  self.play(FadeIn(eq),run_time=.3);self.wait(1.6)
  # Exact elementary edge substitution described p40. Then application to K3,3.
  nh=title("Subdividir una arista","¿elimina el obstáculo?")
  self.play(swap(h,nh,.42),FadeOut(VGroup(*es.values(),*ns.values(),n,eq)),run_time=.42);h=nh
  P0={"v1":(-3.0,.60),"v2":(3.0,.60)}
  ee,nn=graph_appear(self,["v1","v2"],[("v1","v2")],P0,rad=.42)
  n=body("Detalle de subdivisión elemental",-4.75,37,WHITE);self.add(n)
  wpos=(0,.60);w=VGroup(Circle(radius=.43,stroke_width=5,color=TEAL,fill_color=BG,fill_opacity=1),T("w₁",32)).move_to(p(wpos)).set_z_index(6)
  split=[Line(p(P0["v1"]),p(wpos),buff=.42,color=TEAL,stroke_width=8),Line(p(wpos),p(P0["v2"]),buff=.42,color=TEAL,stroke_width=8)]
  self.play(FadeOut(ee["v1","v2"]),FadeIn(w),Create(VGroup(*split)),run_time=.7)
  eq=body(["v₁–v₂ → v₁–w₁–v₂","w₁ es nuevo y tiene grado 2."],-6.0,40,TEAL);self.play(FadeIn(eq),run_time=.25);self.wait(1.3)
  nh=title("Aplicado a K₃,₃","Una subdivisión sigue no planar")
  self.play(swap(h,nh,.4),FadeOut(VGroup(*nn.values(),w,*split,n,eq)),run_time=.4);h=nh
  PP=g33pos();es,ns=graph_appear(self,K33V,K33E,PP,col={v:TEAL if v.startswith('v') else AMBER for v in K33V})
  wpos=(0,2.8);ww=VGroup(Circle(radius=.34,stroke_width=5,color=ROSE,fill_color=BG,fill_opacity=1),T("w₁",30)).move_to(p(wpos)).set_z_index(6)
  split=[Line(p(PP["v1"]),p(wpos),buff=.34,color=ROSE,stroke_width=9),Line(p(wpos),p(PP["u1"]),buff=.34,color=ROSE,stroke_width=9)]
  self.play(FadeOut(es["v1","u1"]),FadeIn(ww),Create(VGroup(*split)),run_time=.8)
  n=body(["v₁–u₁ se reemplaza por v₁–w₁–u₁.","La obstrucción topológica permanece."],-5.04,36,WHITE);self.play(FadeIn(n),run_time=.3);self.wait(1.5)
  nh=title("Kuratowski","Criterio para grafos finitos simples")
  nn=body(["G es no planar si y solo si contiene","un SUBGRAFO que es subdivisión","de K₅ o K₃,₃.","Subdivisión no es lo mismo que menor."],-5.42,34,TEAL)
  self.play(swap(h,nh,.4),swap(n,nn,.4),run_time=.4);self.wait(3.0)

class EP108(Scene):
 def construct(self):
  h=title("¿Cuatro colores","para todo un mapa?")
  header(self,"EP108 • COLORES",h)
  # Public-domain Natural Earth rendering of exactly 13 regions in the lesson.
  geo=json.loads((Path(__file__).parent/'south_america_class_regions.json').read_text())["regions"]
  def mappt(lon,lat):return np.array([.125*(lon+60),.113*(lat+21)+.05,0])
  polys={}
  for k,ring in geo.items():
   polys[k]=Polygon(*[mappt(x,y) for x,y,*_ in ring[:-1]],stroke_color=MUTED,stroke_width=2,fill_color=PANEL if 'PANEL' in globals() else "#133341",fill_opacity=.7).set_z_index(1)
  self.add(*polys.values())
  note=body("Dos regiones con frontera común: colores distintos.",-4.92,34,WHITE);self.add(note)
  for i,k in enumerate(MAPV):
   self.play(polys[k].animate.set_fill(PALETTE[MAPCOL[k]],opacity=.88),run_time=.24)
  n=body(["4 colores · 13 regiones del ejemplo.","Modelo continental; mapa simplificado."],-6.35,34,TEAL);self.play(FadeIn(n),run_time=.3)
  self.wait(1.4)
  nh=title("Del mapa al grafo","Frontera común = arista")
  self.play(swap(h,nh,.4),FadeOut(VGroup(*polys.values(),note,n)),run_time=.4);h=nh
  # Same class arrangement. Curved edges reproduce the border-graph schematic; no substitution.
  PP={k:((x-191)*.033,(445-y)*.028) for k,(x,y) in MAPXY.items()}
  es,ns=gdraw(MAPV,MAPE,PP,.255,col={k:PALETTE[MAPCOL[k]] for k in MAPV})
  # Redraw PER-BRA and ARG-BRA around neighboring nodes.
  es[ekey(es,"PER","BRA")].become(CubicBezier(p(PP["PER"]),p((-1.0,2.2)),p((1.5,.0)),p(PP["BRA"]),color=GRID,stroke_width=5))
  es[ekey(es,"ARG","BRA")].become(CubicBezier(p(PP["ARG"]),p((1.75,-3.0)),p((2.8,-1.65)),p(PP["BRA"]),color=GRID,stroke_width=5))
  self.play(Create(VGroup(*es.values())),FadeIn(VGroup(*ns.values())),run_time=.7)
  for k in MAPV:
   ns[k][0].set_fill(PALETTE[MAPCOL[k]],opacity=.78);ns[k][1].set_color(BG)
  note=body(["c(u) ≠ c(v) cuando uv ∈ E.","Contacto en un punto no es frontera."],-5.1,36,WHITE)
  self.play(FadeIn(note),run_time=.3);self.wait(1.8)
  nh=title("Número cromático","χ(G): mínimo de colores")
  self.play(swap(h,nh,.44),FadeOut(VGroup(*es.values(),*ns.values(),note)),run_time=.44);h=nh
  PP=circlepos(CV,2.80,.55);es,ns=graph_appear(self,CV,CE,PP)
  n=body("C₅: intentemos alternar dos colores.",-4.85,37,WHITE);self.play(FadeIn(n),run_time=.25)
  for v,c in zip(CV,[1,2,1,2,1]):self.play(recolor(ns[v],PALETTE[c]),run_time=.32)
  bad=ekey(es,"1","5");self.play(es[bad].animate.set_color(ROSE).set_stroke(width=11),run_time=.35)
  nn=body("Vértices 5 y 1 entran en conflicto.",-4.85,36,ROSE);self.play(swap(n,nn,.3),run_time=.3);n=nn
  self.wait(.55)
  self.play(recolor(ns["5"],ROSE),es[bad].animate.set_color(GRID).set_stroke(width=6),run_time=.38)
  nn=body(["Un ciclo impar necesita un tercer color.","χ(C₅) = 3"],-5.4,40,TEAL);self.play(swap(n,nn,.3),run_time=.3);n=nn
  self.wait(1.5)
  # Primary G1 class example: contains exact K4 clique.
  nh=title("Ejemplo G₁","Hay un K₄ en el interior")
  self.play(swap(h,nh,.44),FadeOut(VGroup(*es.values(),*ns.values(),n)),run_time=.44);h=nh
  es,ns=graph_appear(self,G1V,G1E,G1P,.7,.33)
  for a,b in combinations("aceg",2):es[ekey(es,a,b)].set_color(AMBER).set_stroke(width=8)
  n=body("K₄ exige cuatro colores ⇒ χ(G₁) ≥ 4.",-4.85,36,WHITE);self.play(FadeIn(n),run_time=.3)
  for v in ["a","c","e","g","b","d","f","h"]:self.play(recolor(ns[v],PALETTE[G1COL[v]]),run_time=.32)
  nn=body(["También alcanza con cuatro.","χ(K₄)=4   y   χ(G₁)=4"],-5.4,40,TEAL)
  self.play(swap(n,nn,.35),run_time=.35);n=nn;self.wait(1.6)
  # Exact class G2 proof: three-color attempt forced, then valid fourth.
  nh=title("Ejemplo G₂","¿basta el triángulo con 3?")
  self.play(swap(h,nh,.42),FadeOut(VGroup(*es.values(),*ns.values(),n)),run_time=.42);h=nh
  es,ns=graph_appear(self,G2V,G2E,G2P,.7,.32)
  n=body("d, e, f son un triángulo: χ(G₂) ≥ 3.",-4.7,35,WHITE);self.play(FadeIn(n),run_time=.28)
  for v in ["d","e","f","g"]:self.play(recolor(ns[v],PALETTE[G2COL3[v]]),run_time=.37)
  nn=body(["g es vecino de e y f:","con 3 colores, g tiene el mismo color que d."],-5.05,35,WHITE);self.play(swap(n,nn,.32),run_time=.32);n=nn
  self.wait(.65)
  for v in ["b","c","a","h","i","j"]:self.play(recolor(ns[v],PALETTE[G2COL3[v]]),run_time=.29)
  bad=ekey(es,"a","j");self.play(es[bad].animate.set_color(ROSE).set_stroke(width=12),run_time=.37)
  nn=body(["b/c y h/i deben usar los otros dos colores.","a y j quedan forzados al color de d: ¡conflicto!"],-5.20,34,ROSE);self.play(swap(n,nn,.34),run_time=.34);n=nn
  self.wait(1.15)
  self.play(recolor(ns["j"],GREEN),es[bad].animate.set_color(GRID).set_stroke(width=6),run_time=.4)
  nn=body(["Un cuarto color resuelve la asignación.","χ(G₂) = 4"],-5.13,40,TEAL);self.play(swap(n,nn,.34),run_time=.34);n=nn
  self.wait(1.4)
  nh=title("Cuatro colores","No todos necesitan los cuatro")
  self.play(swap(h,nh,.42),FadeOut(VGroup(*es.values(),*ns.values(),n)),run_time=.42);h=nh
  PP=K4T;es,ns=graph_appear(self,K4V,K4E,PP)
  for i,v in enumerate(K4V,1):self.play(recolor(ns[v],PALETTE[i]),run_time=.28)
  n=body(["Si G es finito, simple y planar: χ(G) ≤ 4.","El ejemplo ilustra el teorema, no lo demuestra."],-5.22,35,WHITE)
  self.play(FadeIn(n),run_time=.32);self.wait(2.0)
  nh=title("¿Y si no es planar?","Los grafos también se colorean")
  self.play(swap(h,nh,.42),FadeOut(VGroup(*es.values(),*ns.values(),n)),run_time=.42);h=nh
  V7=list("1234567");E7=list(combinations(V7,2));PP=circlepos(V7,3.03,.55)
  es,ns=graph_appear(self,V7,E7,PP,rt=.55,rad=.31)
  colors=[TEAL,AMBER,ROSE,GREEN,LAV,"#FA8C5B","#91D3FC"]
  for v,c in zip(V7,colors):self.play(recolor(ns[v],c),run_time=.18)
  n=body(["K₇ no es planar, χ(K₇) = 7.","El teorema de cuatro colores solo aplica a planares."],-5.3,36,TEAL)
  self.play(FadeIn(n),run_time=.32)
  self.wait(2.0)
