from manim import *
import numpy as np
from example import ids,E,q,s,top,facts,responder
config.frame_width=9;config.frame_height=16;config.pixel_width=540;config.pixel_height=960;config.frame_rate=24
BG="#071A28";CY="#35E4DE";AM="#FFC66D";WH="#F5F8FA";SO="#A4BDC8";GR="#355567";PK="#FF82B3";DARK="#0C2A38"
config.background_color=BG
def p(x,y,z=0):return np.array([x,y,z],float)
def T(s,y=0,size=32,c=WH,bold=False,x=0,width=8.05,font="DejaVu Sans"):
 a=Text(s,font=font,font_size=size,color=c,weight="BOLD" if bold else "NORMAL",line_spacing=.92)
 if a.width>width:a.scale_to_fit_width(width)
 return a.move_to(p(x,y))
def panel(s,x,y,w=6.8,h=1.0,c=CY,size=28):
 return VGroup(RoundedRectangle(width=w,height=h,corner_radius=.15,stroke_color=c,stroke_width=2.5,fill_color=DARK,fill_opacity=1).move_to(p(x,y)),T(s,y,size,c,True,x,w-.30))
def code(lines,y=0,indent=False):
 a=VGroup(*[T(s.lstrip() if indent else s,0,26,WH,font="DejaVu Sans Mono") for s in lines]).arrange(DOWN,aligned_edge=LEFT,buff=.15)
 if indent:
  cw=T("M",0,26,WH,font="DejaVu Sans Mono").width
  for row,line in zip(a,lines):row.shift(RIGHT*cw*(len(line)-len(line.lstrip())))
 a.move_to(p(0,y))
 if a.width>7.65:a.scale_to_fit_width(7.65)
 b=RoundedRectangle(width=8,height=a.height+.65,corner_radius=.16,fill_color=DARK,fill_opacity=1,stroke_color=GR).move_to(a)
 return VGroup(b,a)
def doc(id,text,x,y,c=SO,w=6.8,h=1.12):
 b=RoundedRectangle(width=w,height=h,corner_radius=.12,stroke_color=c,stroke_width=2.4,fill_color=DARK,fill_opacity=1).move_to(p(x,y))
 a=T(id,y,30,c,True,x-w/2+.51,width=.73);d=T(text,y,27,WH,False,x+.33,w-1.3)
 return VGroup(b,a,d)
def matrix(data,x=0,y=0,scale=1):
 g=VGroup()
 for i,row in enumerate(data):
  for j,v in enumerate(row):
   cx=x+(j-1)*1.28*scale;cy=y+(1-i)*1.12*scale
   g.add(VGroup(Rectangle(width=1.04*scale,height=.88*scale,color=CY,fill_color=DARK,fill_opacity=1).move_to(p(cx,cy)),T(str(v),cy,int(38*scale),WH,True,cx,width=1.0*scale)))
 return g
class Base(ThreeDScene):
 ep=""
 def fixed(self,*m):self.add_fixed_in_frame_mobjects(*m);return m[0] if len(m)==1 else VGroup(*m)
 def brand(self):self.b=self.fixed(VGroup(T("INTELLECTA / "+self.ep,7.25,22,CY,True,-2.32),T("IA · RAG",7.25,22,SO,True,2.7)))
 def h(self,s,sub):self.fixed(T(s,6.05,44,WH,True),T(sub,4.8,26,SO,True))
 def stat(self,s,sub=None):
  self.fixed(T(s,-4.95,34,AM,True))
  if sub:self.fixed(T(sub,-6,26,SO))
 def clean(self):
  for m in list(self.mobjects):
   if m is not self.b:self.remove_fixed_in_frame_mobjects(m);self.remove(m)
 def straight(self):self.set_camera_orientation(phi=0,theta=-90*DEGREES)
 def route(self,a,b,c=CY,secs=.7):
  line=Arrow(a,b,buff=0,color=c,stroke_width=4,max_tip_length_to_length_ratio=.18);self.play(GrowArrow(line),run_time=secs);return line
class EP088(Base):
 ep="EP088"
 def construct(self):
  self.brand();self.straight();self.h("¿Cómo consulta una IA\ntus documentos?","RAG = RECUPERAR INFORMACIÓN Y CONDICIONAR LA GENERACIÓN")
  docs=[doc("D1","Alarma térmica = 35 °C",0,2.4,CY),doc("D2","Muestreo = 2 s",0,.9,SO),doc("D3","Bomba = 12 V",0,-.6,SO)]
  self.add(*docs);query=panel("¿Umbral de alarma térmica?",0,3.85,w=6.8,c=AM)
  self.add(query);self.play(docs[0][0].animate.set_stroke(AM,width=5),docs[1].animate.set_opacity(.40),docs[2].animate.set_opacity(.40),run_time=.55)
  copy=docs[0].copy();self.add(copy);self.play(copy.animate.move_to(p(0,-2.2)),run_time=.9);self.route(p(0,-2.79),p(0,-3.50),AM,.35);self.add(panel("Contexto → generación condicionada",0,-3.95,c=AM,size=25))
  self.stat("No requiere reentrenar el modelo","para añadir documentos a su índice. Ejemplo conceptual.");self.wait(1.2);self.clean()
  self.h("Fragmentá los documentos","Ventana L=100 tokens · solapamiento O=20 · 0 ≤ O < L")
  xx=lambda k:-3.65+7.3*k/180
  base=NumberLine(x_range=[0,180,20],length=7.3,include_numbers=False,color=SO).move_to(p(0,-.6));self.add(base)
  for k in [0,80,100,180]:self.add(T(str(k),-1.03,24,SO,x=xx(k)))
  rect1=Rectangle(width=xx(100)-xx(0),height=1.1,color=CY,fill_color="#136171",fill_opacity=1).move_to(p((xx(100)+xx(0))/2,2.3))
  rect2=Rectangle(width=xx(100)-xx(0),height=1.1,color=AM,fill_color="#6A5028",fill_opacity=1).move_to(p((xx(100)+xx(0))/2,.7))
  self.add(rect1,T("Chunk 1",2.3,31,WH,True,x=(xx(100)+xx(0))/2));g=VGroup(rect2,T("Chunk 2",.7,31,WH,True,x=(xx(100)+xx(0))/2));self.add(g)
  self.play(g.animate.shift(RIGHT*(xx(80)-xx(0))),run_time=1.8,rate_func=linear)
  band=Rectangle(width=xx(100)-xx(80),height=3.35,fill_color=AM,fill_opacity=.14,stroke_color=AM,stroke_width=2).move_to(p((xx(80)+xx(100))/2,1.25))
  self.play(FadeIn(band),run_time=.45);self.add(T("20 tokens solapados",-2.0,32,AM,True))
  self.stat("s = L − O = 100 − 20 = 80 tokens","Longitud y solapamiento enteros; L>0.");self.wait(1.2);self.clean()
  self.h("De texto a vectores","e = fθ(x) ∈ ℝᵈ · encoder real aprende representaciones")
  for i,(txt,row) in enumerate(zip(["Alarma térmica 35 °C","Muestreo 2 s","Bomba 12 V"],E)):
   y=3.05-i*2.2;d=doc(ids[i],txt,-.15,y,w=7.5,h=.8);self.add(d)
   sq=VGroup(*[VGroup(Rectangle(width=1.0,height=.72,fill_color=DARK,fill_opacity=1,color=CY).move_to(p((j-1)*1.18,y-.94)),T(str(v),y-.94,33,CY,True,(j-1)*1.18)) for j,v in enumerate(row)])
   self.play(LaggedStart(*[FadeIn(b,shift=DOWN*.2) for b in sq],lag_ratio=.20),run_time=.65)
  self.stat("3 componentes, elegidas a mano","Vectores sintéticos, no salidas de un encoder.");self.wait(1.05);self.clean()
  self.h("Indexá con procedencia","E ∈ ℝᴺˣᵈ · N = 3 fragmentos · d = 3 componentes")
  mat=matrix(E,x=-1.35,y=.8,scale=1.1);self.add(mat)
  for i,id in enumerate(ids):
   y=.8+(1-i)*1.12*1.1;self.add(T(id,y,28,CY,True,-3.92,width=.6));d=panel(["35 °C","2 s","12 V"][i],2.6,y,w=2.0,h=.78,size=27);self.play(FadeIn(d,shift=LEFT*.35),run_time=.6)
  self.stat("Guardar vector + ID + texto + fuente","Ubicación y versión. Espacios compatibles, no solo igual d.");self.wait(1.1);self.clean()
  self.h("Preparación reproducible","Python · corpus mínimo")
  self.add(code(["import numpy as np","ids = ['D1','D2','D3']","E = np.array([[2,1,0],","              [1,0,2],","              [0,0,1]])","assert E.shape == (3,3)"],.5))
  self.stat("Matriz E de 3 × 3","Consulta y fragmentos: mismo espacio vectorial compatible.");self.wait(3.5)
class EP089(Base):
 ep="EP089"
 def construct(self):
  self.brand();self.h("¿Qué vector se parece\na la consulta?","VECTORES DIDÁCTICOS · q = (1,1,0) · ALARMA TÉRMICA")
  self.set_camera_orientation(phi=64*DEGREES,theta=-57*DEGREES,zoom=1.05)
  # Explicit Euclidean 3-D coordinates with equal scale, centered for mobile.
  O=p(-1.45,-1.45,-1.35);scale=1.48;co=lambda v: O+scale*np.asarray(v,float)
  def arrow3(a,b,c,w=5,tip=.17):
   u=(b-a)/np.linalg.norm(b-a);boss=b-u*tip;test=OUT if abs(u@OUT)<.95 else RIGHT
   n=np.cross(u,test);n/=np.linalg.norm(n);m=np.cross(u,n)
   ring=[boss+.083*(np.cos(t)*n+np.sin(t)*m) for t in np.linspace(0,2*np.pi,9)]
   return VGroup(Line(a,boss,color=c,stroke_width=w),*[Polygon(z1,z2,b,stroke_width=.7,color=c,fill_color=c,fill_opacity=1,shade_in_3d=True) for z1,z2 in zip(ring[:-1],ring[1:])])
  for j,n in enumerate(["x₁","x₂","x₃"]):
   v=np.zeros(3);v[j]=2.55;end=co(v);self.add(arrow3(O,end,GR,2.1,.14))
   lab=T(n,0,25,SO).move_to(end+.17*(end-O)/np.linalg.norm(end-O));self.add_fixed_orientation_mobjects(lab)
  cols=[CY,AM,PK,SO]
  for vec,c in zip([q,*E],cols):
   ar=arrow3(O,co(vec),c,5.5,.22)
   self.add(ar);self.wait(.28)
  self.fixed(T("q=(1,1,0) · D1=(2,1,0)",-3.8,27,CY,True),T("D2=(1,0,2) · D3=(0,0,1)",-4.55,26,SO,True),T("q cian  ·  D1 ámbar  ·  D2 rosa  ·  D3 gris",-5.28,24,WH))
  self.move_camera(theta=-37*DEGREES,run_time=1.4);self.wait(.6);self.clean();self.straight()
  self.h("El ángulo entre dos vectores","Coseno definido para q ≠ 0 y e ≠ 0")
  a=Axes(x_range=[0,2.5,1],y_range=[0,2.5,1],x_length=5.6,y_length=5.6,tips=True,axis_config={"color":SO}).move_to(p(0,.4));self.add(a,T("x₁",-2.83,25,SO,x=3),T("x₂",3.45,25,SO,x=-3))
  origin=a.c2p(0,0);qa=Arrow(origin,a.c2p(1,1),buff=0,color=CY,stroke_width=6);ea=Arrow(origin,a.c2p(2,1),buff=0,color=AM,stroke_width=6)
  self.play(GrowArrow(qa),GrowArrow(ea),run_time=.7);self.add(T("q=(1,1,0)",0,27,CY,True).next_to(qa.get_end(),UL,.1),T("D1=(2,1,0)",0,27,AM,True).next_to(ea.get_end(),RIGHT,.1))
  ang=np.arctan2(1,2);arc=Arc(radius=1.0,start_angle=ang,angle=PI/4-ang,arc_center=origin,color=WH,stroke_width=5);self.play(Create(arc),run_time=.65)
  self.stat("cos(q,e) = (q·e)/(‖q‖ ‖e‖)","q·D1 = 3 · ‖q‖ = √2 · ‖D1‖ = √5 · cos ≈ 0,949");self.wait(1.8);self.clean()
  self.h("Ordená por similitud coseno","Top-k elige las k puntuaciones más altas")
  for i,(name,sc,c) in enumerate(zip(["D1 · alarma térmica","D2 · muestreo","D3 · bomba"],s,[CY,AM,SO])):
   y=3.05-2.15*i;self.add(T(name,y+.58,30,c,True),Rectangle(width=7,height=.68,color=GR,fill_color=DARK,fill_opacity=1).move_to(p(0,y)))
   if sc>0:self.play(GrowFromEdge(Rectangle(width=7*sc,height=.65,color=c,fill_color=c,fill_opacity=1,stroke_width=0).move_to(p(-3.5+3.5*sc,y)),LEFT),run_time=.7)
   else:self.wait(.35)
   self.add(T(f"{sc:.5f}".replace(".",","),y-.56,30,c,True,x=2.7))
  self.stat("Top-2: D1 y D2","Coseno no es probabilidad; recuperar no garantiza relevancia.");self.wait(1.3);self.clean()
  self.h("Calculalo en NumPy","Normalizá las filas y la consulta")
  self.add(code(["q = np.array([1,1,0])","En = E/np.linalg.norm(","    E,axis=1,keepdims=True)","qn = q/np.linalg.norm(q)","s = En @ qn","top = np.argsort(-s)[:2]"],.6))
  self.stat("s = Ê q̂  ·  top = [0, 1]","Normas no nulas · orden D1, D2, D3");self.wait(3.2);self.clean()
  self.h("¿Recuperar todo es suficiente?","Único relevante R = {D1} · T₂ = {D1,D2}")
  c1=Circle(radius=2.1,color=CY,fill_color=CY,fill_opacity=.08).move_to(p(-1.0,.65));c2=Circle(radius=2.1,color=AM,fill_color=AM,fill_opacity=.08).move_to(p(1.0,.65));self.add(c1,c2,T("R",3.18,30,CY,True,-1.55),T("T₂",3.18,30,AM,True,1.55))
  self.play(FadeIn(panel("D1",0,.65,w=1.25,c=CY)),FadeIn(panel("D2",2.35,.65,w=1.25,c=AM)),run_time=.7)
  self.stat("Recall@2 = 1/1 = 1","Precision@2 = 1/2 = 0,5")
  self.fixed(T("Recall = |Tₖ ∩ R|/|R| · Precision = |Tₖ ∩ R|/k",-6.65,25,SO));self.wait(2.0)
class EP090(Base):
 ep="EP090"
 def construct(self):
  self.brand();self.straight();self.h("¿Y si la IA no encuentra\nla respuesta?","AGENTE RAG CONCEPTUAL · EJEMPLO DETERMINISTA")
  query=panel("¿Umbral de alarma térmica?",0,3.4,c=AM)
  ds=[doc("D1","Umbral de alarma térmica = 35 °C",0,1.85,CY),doc("D2","Muestreo = 2 s",0,.38,SO),doc("D3","Bomba = 12 V",0,-1.1,SO)]
  self.add(query,*ds);self.play(ds[0][0].animate.set_stroke(AM,width=4.5),ds[1].animate.set_opacity(.35),ds[2].animate.set_opacity(.35),run_time=.65)
  d=ds[0].copy();self.add(d);self.play(d.animate.move_to(p(0,-2.55)),run_time=.9);self.route(p(0,-3.12),p(0,-3.65),AM,.35);self.add(T("35 °C [D1]",-4.15,42,AM,True))
  self.stat("Una respuesta respaldada","Es un ejemplo sintético: sin LLM ni API.");self.wait(1.2);self.clean()
  self.h("Citá la evidencia concreta","Una cita identifica la fuente que debe respaldar la afirmación")
  d=doc("D1","Umbral de alarma térmica = 35 °C",0,2.45,CY);self.add(d)
  answer=panel("El umbral es 35 °C [D1]",0,-1.0,c=AM,size=32)
  self.play(GrowArrow(Arrow(p(0,1.85),p(0,-.43),color=CY,buff=0,stroke_width=5)),run_time=.8);self.add(answer)
  self.play(answer[0].animate.set_stroke(CY,width=5),run_time=.55)
  self.stat("Afirmación + cita + fragmento","Comprobá el respaldo; citar no garantiza verdad.");self.wait(1.5);self.clean()
  self.h("¿Y si falta información?","Consulta: presión máxima · revisar D1–D3")
  for i,(id,txt) in enumerate(zip(ids,["Alarma térmica = 35 °C","Muestreo = 2 s","Bomba = 12 V"])):
   y=3.15-i*1.5;d=doc(id,txt,0,y,SO);self.add(d);self.play(d[0].animate.set_stroke(PK,width=3),run_time=.55);self.add(T("×",y,39,PK,True,x=3.78))
  self.add(panel("Sin evidencia suficiente",0,-2.43,c=PK,size=33))
  self.stat("No inventar una presión","Reformular, consultar otra fuente o abstenerse.");self.wait(1.6);self.clean()
  self.h("Regla mínima reproducible","Tabla sintética · no ejecuta recuperación ni generación")
  self.add(code(["facts = {'alarma térmica':","         ('35 °C','D1'),","         'muestreo':('2 s','D2'),","         'bomba':('12 V','D3')}","def responder(campo):","    if campo not in facts:","        return 'Sin evidencia'","    valor, doc = facts[campo]","    return f'{valor} [{doc}]'"],.4,indent=True))
  self.stat("responder('alarma térmica')","→ 35 °C [D1]");self.wait(3.7);self.clean()
  self.h("Evaluá respuesta y abstención","Prueba sintética · no es un benchmark real")
  for i,(field,result) in enumerate([("Alarma térmica","35 °C [D1]"),("Muestreo","2 s [D2]"),("Presión máxima","Sin evidencia")]):
   y=2.7-i*2.0;self.add(panel(field,0,y,w=7,c=SO));self.play(FadeIn(panel(result,0,y-.78,w=5.2,c=CY,h=.7,size=28),shift=DOWN*.15),run_time=.6);self.add(T("✓",y-.78,36,CY,True,x=3.25))
  self.stat("A = N_correctas/N_casos = 3/3","2 respuestas respaldadas + 1 abstención correcta.")
  self.fixed(T("Evaluar recuperación, factualidad, citas y abstención por separado",-6.65,24,SO));self.wait(2)
