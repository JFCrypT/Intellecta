from manim import *
from agent_model import lines,TEMPS,LIMIT,state_trace
import numpy as np
config.frame_width=9;config.frame_height=16;config.pixel_width=540;config.pixel_height=960;config.frame_rate=24
BG="#071A28";CY="#35E4DE";AM="#FFC66D";WH="#F5F8FA";SO="#A4BDC8";GR="#355567";PK="#FF82B3";DARK="#0C2A38"
config.background_color=BG
def p(x,y):return np.array([x,y,0],float)
def T(s,y=0,size=31,c=WH,bold=False,x=0,width=8.05,font="DejaVu Sans"):
 a=Text(s,font=font,font_size=size,color=c,weight="BOLD" if bold else "NORMAL",line_spacing=.92)
 if a.width>width:a.scale_to_fit_width(width)
 return a.move_to(p(x,y))
def panel(s,x,y,w=6.8,h=1.0,c=CY,size=29):
 return VGroup(RoundedRectangle(width=w,height=h,corner_radius=.15,stroke_color=c,stroke_width=2.4,fill_color=DARK,fill_opacity=1).move_to(p(x,y)),T(s,y,size,c,True,x,w-.32))
def code(ss,y=0,size=27):
 a=VGroup(*[T(s.lstrip(),0,size,WH,font="DejaVu Sans Mono") for s in ss]).arrange(DOWN,aligned_edge=LEFT,buff=.15)
 cw=T("M",0,size,WH,font="DejaVu Sans Mono").width
 for row,s in zip(a,ss):row.shift(RIGHT*cw*(len(s)-len(s.lstrip())))
 a.move_to(p(0,y))
 if a.width>7.65:a.scale_to_fit_width(7.65)
 return VGroup(RoundedRectangle(width=8,height=a.height+.60,corner_radius=.15,fill_color=DARK,fill_opacity=1,stroke_color=GR).move_to(a),a)
class Base(Scene):
 ep=""
 def brand(self):self.b=VGroup(T("INTELLECTA / "+self.ep,7.25,22,CY,True,-2.32),T("IA · AGENTES",7.25,22,SO,True,2.57));self.add(self.b)
 def h(self,s,sub):self.add(T(s,6.05,44,WH,True),T(sub,4.8,26,SO,True))
 def stat(self,s,sub=None):
  self.add(T(s,-4.95,34,AM,True))
  if sub:self.add(T(sub,-6,26,SO))
 def clean(self):self.remove(*[x for x in self.mobjects if x is not self.b])
 def route(self,a,b,c=CY,secs=.55):
  ar=Arrow(a,b,buff=.0,color=c,stroke_width=4,max_tip_length_to_length_ratio=.22);self.play(GrowArrow(ar),run_time=secs);return ar
 def travel(self,a,b,c=AM,s=.7):
  d=Dot(a,color=c,radius=.12);self.add(d);self.play(d.animate.move_to(b),run_time=s,rate_func=linear);self.remove(d)
 def flow(self,labels,positions,cols=None):
  cols=cols or [CY]*len(labels);boxes=[panel(s,x,y,w=3.0,h=1.12,c=c,size=27) for s,(x,y),c in zip(labels,positions,cols)]
  self.add(*boxes)
  for b,c in zip(boxes,boxes[1:]):
   d=c.get_center()-b.get_center();v=d/np.linalg.norm(d)
   start=b.get_center()+v*(.6 if abs(v[1])>abs(v[0]) else 1.5);end=c.get_center()-v*(.6 if abs(v[1])>abs(v[0]) else 1.5)
   self.route(start,end,AM,.35);self.travel(start,end,AM,.34)
  return boxes
class EP076(Base):
 ep="EP076"
 def construct(self):
  self.brand();self.h("¿Cuándo una IA\nse vuelve un agente?","LLM: TOKENS · AGENTE: OBJETIVO, ESTADO Y ACCIONES")
  self.add(panel("LLM",0,3.2,w=3.0,c=SO),T("Entrada → salida de texto",2.32,27,SO))
  g=VGroup(panel("Objetivo",-2.4,.9,w=3.2,c=CY),panel("Política / estado",2.15,.9,w=3.6,c=CY),panel("Observaciones",-2.4,-1.15,w=3.2,c=AM),panel("Herramientas",2.15,-1.15,w=3.6,c=AM))
  self.add(*g);arrows=[(p(-.8,.9),p(.35,.9)),(p(2.15,.4),p(2.15,-.65)),(p(.35,-1.15),p(-.8,-1.15)),(p(-.80,-.86),p(.35,.60))]
  for a,b in arrows:self.route(a,b,CY,.3)
  self.stat("Un modelo solo no ejecuta acciones","No todo agente usa un LLM; el sistema decide y observa.");self.wait(1.4);self.clean()
  self.h("El objetivo debe poder verificarse","Ejemplo: tres temperaturas simuladas")
  ax=Axes(x_range=[.5,3.5,1],y_range=[20,28,2],x_length=6.2,y_length=5.3,tips=False,axis_config={"color":SO,"include_ticks":False}).move_to(p(0,.5))
  self.add(ax,T("°C",3.4,27,SO),T("Muestras", -2.7,25,SO))
  for k in [20,22,24,26,28]:self.add(T(str(k),0,22,SO).next_to(ax.c2p(.5,k),LEFT,.13))
  for i,t in enumerate(TEMPS,1):
   d=Dot(ax.c2p(i,t),color=CY,radius=.12);self.play(Create(Line(ax.c2p(i,20),ax.c2p(i,t),color=CY,stroke_width=6)),FadeIn(d),run_time=.45);self.add(T(str(t),0,33,CY,True).next_to(d,UP,.18))
  self.add(DashedLine(ax.c2p(.5,25),ax.c2p(3.5,25),color=PK,stroke_width=3),T("Umbral 25",0,25,PK,True).next_to(ax.c2p(.55,25),RIGHT,.15));self.stat("Calcular media · máximo · aviso","Avisar si máximo > 25 °C · cerrar con informe verificado.");self.wait(1.1);self.clean()
  self.h("El estado acumula resultados","sₜ = (objetivo, datos, paso)")
  states=state_trace();labels=[("Paso 0","Sin muestras"),("Paso 1","22, 24, 26 °C"),("Paso 2","Media = 24 °C"),("Paso 3","Máximo = 26 °C · aviso sí")]
  self.add(Line(p(-3.45,2.9),p(-3.45,-2.75),color=GR,stroke_width=4))
  for i,(a,b) in enumerate(labels):
   y=2.9-i*1.75;self.play(FadeIn(Dot(p(-3.45,y),color=AM,radius=.13)),FadeIn(panel(a+"   "+b,.45,y,w=7.1,h=1.1,c=CY,size=29),shift=RIGHT*.18),run_time=.5)
  self.stat("Estado actualizado por observaciones","Progreso registrado · objetivo, datos y paso.");self.wait(1);self.clean()
  self.h("Bucle de control del agente","aₜ = π(sₜ)   ·   sₜ₊₁ = U(sₜ,aₜ,oₜ)")
  coords=[(0,3.1),(2.35,.65),(0,-1.8),(-2.35,.65)];bs=self.flow(["PLANIFICAR","ACTUAR","OBSERVAR","ACTUALIZAR"],coords)
  self.route(p(-1.3,1.3),p(-.65,2.5),CY,.5);self.travel(p(-1.3,1.3),p(-.65,2.5),AM,.5)
  self.stat("Repetir si falta algo","Cerrar solo al cumplir el criterio o si hay bloqueo.");self.wait(1.2);self.clean()
  self.h("Verificá los cálculos","Datos sintéticos: 22, 24 y 26 °C · no sensor real")
  self.add(T("22       24       26",2.1,55,CY,True),T("(22 + 24 + 26) / 3",.5,36,SO,True))
  self.play(GrowFromCenter(T("24 °C",-1.15,67,AM,True)),run_time=.6)
  self.add(T("Máximo 26 °C > umbral 25 °C",-2.85,32,PK,True));self.stat("Aviso: sí","Si el máximo fuera 25 °C, aviso: no (desigualdad estricta).");self.wait(1.4);self.clean()
  self.h("La autonomía tiene límites","No dar éxito por hecho ni actuar sin autorización")
  for i,(s1,c) in enumerate([("Permisos · herramientas autorizadas",CY),("Presupuesto · pasos y tiempo",AM),("Error · registrar / escalar",PK),("Cierre · éxito verificado o bloqueo",CY)]):
   self.play(FadeIn(panel(s1,0,2.85-i*1.65,w=7.45,c=c,size=28),shift=DOWN*.22),run_time=.45)
  self.stat("Supervisión si falta autorización","El resultado no comprobado no es éxito.");self.wait(1.3)
class EP077(Base):
 ep="EP077"
 def construct(self):
  self.brand();self.h("¿Cómo usa herramientas\nun agente?","PROPUESTA DEL MODELO ≠ ACCIÓN EJECUTADA")
  self.flow(["LLM propone","Runtime valida","Función local","Observación"],[(0,3.1),(0,1.1),(0,-.9),(0,-2.9)],[SO,AM,CY,CY])
  self.stat("La aplicación ejecuta la función","Ejemplo local simulado: no Internet, ni sensor ni LLM real.");self.wait(1.1);self.clean()
  self.h("Solicitud de función y contrato","Instancia JSON de llamada; NO es el esquema")
  self.add(code(lines("EP077",2),1.2));self.add(T("sensor_id: string · obligatorio · enum S1",-2.5,28,CY,True),T("additionalProperties = false",-3.18,28,CY,True))
  self.stat("Validar nombre, argumentos y permisos","Contrato y lista de funciones permitidas antes de ejecutar.");self.wait(2.5);self.clean()
  self.h("Ejecutar no es lo mismo que hablar","Dispatcher local · validar antes de actuar")
  self.add(code(lines("EP077",3),.9))
  self.play(FadeIn(panel("S1 autorizado → [22, 24, 26] °C",0,-2.6,w=7.5,h=1.05,c=CY,size=30)),run_time=.6)
  self.stat("El runtime devuelve los datos","Ejemplo sintético; la función devuelve valores fijos.");self.wait(2.4);self.clean()
  self.h("La observación alimenta otra acción","Función media recibe los valores de la primera")
  self.add(code(lines("EP077",4),1.0));self.play(FadeIn(T("22 + 24 + 26", -2.0,34,CY,True)),run_time=.4);self.add(Line(p(-2,-2.45),p(2,-2.45),color=SO),T("3",-2.9,30,SO,True));self.stat("24,0 °C","Media T = (1/N) ΣTᵢ · cálculo reproducible.");self.wait(2.2);self.clean()
  self.h("Errores y reintentos acotados","Resultados y errores actualizan el estado")
  for i,(a,b,c) in enumerate([('leer_sensor("S2")','Error: ID inválido',PK),('leer_sensor("S1")','[22, 24, 26]',CY),('media([])','Error: vacío',PK),('media(muestras)','24 °C',CY)]):
   y=3.05-i*1.72;self.add(T(a,y+.38,29,SO,True));self.play(FadeIn(panel(b,0,y-.32,w=6.5,h=.87,c=c,size=29),shift=DOWN*.14),run_time=.48)
  self.stat("Corregir parámetros o reportar bloqueo","No repetir ciegamente ni inventar observaciones.");self.wait(1.2);self.clean()
  self.h("Conservá el registro","Llamada → argumentos → resultado o error")
  self.flow(['leer_sensor("S1")','[22,24,26] °C','media(muestras)','24 °C verificado'],[(0,3.15),(0,1.25),(0,-.65),(0,-2.55)],[SO,CY,SO,CY])
  self.stat("Trazabilidad de ambas llamadas","Separar solicitud de ejecución confirmada.");self.wait(1.0)
class EP078(Base):
 ep="EP078"
 def construct(self):
  self.brand();self.h("¿Por qué usar\nvarios agentes?","ESQUEMA MULTIAGENTE · ROLES SIMULADOS CON FUNCIONES")
  coords=[(-2.33,2.3),(2.33,2.3),(2.33,-.55),(-2.33,-.55)]
  self.flow(["PLANIFICADOR","EJECUTOR","VERIFICADOR","COORDINADOR"],coords,[CY,CY,AM,CY]);self.route(p(-2.33,.05),p(-2.33,1.7),AM,.35)
  self.stat("Un propósito, responsabilidades distintas","No es arquitectura universal ni garantiza mejor calidad.");self.wait(1.2);self.clean()
  self.h("Un objetivo compartido","Muestras [22, 24, 26] °C · media, máximo y aviso >25 °C")
  for i,(a,c) in enumerate([("PLAN · definir resultado",CY),("EJECUCIÓN · propone informe",CY),("VERIFICACIÓN · recalcula datos",AM),("CIERRE · aceptar solo si verifica",CY)]):
   self.play(FadeIn(panel(a,0,2.85-i*1.6,w=7.35,c=c,size=29),shift=DOWN*.2),run_time=.45)
  self.stat("La referencia es independiente","Datos originales → recalcular → comparar.");self.wait(1.1);self.clean()
  self.h("Detectá una salida incorrecta","Reporte inicial simulado frente a referencia")
  self.add(T("REPORTE",3.3,28,SO,True,x=-.65),T("REFERENCIA",3.3,28,CY,True,x=2.5))
  for i,(a,b,c) in enumerate([("Media","25","24"),("Máximo","26","26"),("Aviso","Sí","Sí")]):
   y=2.0-i*1.60;self.add(T(a,y,29,SO,True,x=-3.05,width=2));self.play(FadeIn(panel(b,-.6,y,w=1.85,c=PK if i==0 else CY,size=37)),FadeIn(panel(c,2.5,y,w=2.0,c=CY,size=37)),run_time=.5);self.add(T("×" if i==0 else "✓",y,37,PK if i==0 else CY,True,x=.93))
  self.stat("25 ≠ 24 → informe rechazado","|media_reporte − media_referencia| < ε; aquí ε=10⁻⁶.");self.wait(1.5);self.clean()
  self.h("Verificador independiente","Código exacto · tipos, finitud y estructura del informe")
  ss=lines("EP078",4);self.add(code(ss[:9],.8,25));self.stat("Validar datos antes de calcular","Lista/tupla no vacía; reporte tupla de 3 campos.");self.wait(3.3);self.clean()
  self.h("Recalcular y comparar","Continuación del mismo código · parte 2/2")
  self.add(code(ss[9:],.8,25));self.stat("Rechazar datos no finitos y tipos inválidos","Media con tolerancia; máximo exacto; aviso booleano.");self.wait(3.3);self.clean()
  self.h("Corrección acotada: dos intentos","Simulación determinista · no llamadas LLM")
  self.add(code(lines("EP078",5),1.25,24))
  r1=panel("1 · (25,26,True) → RECHAZADO",0,-1.75,w=7.9,c=PK,size=26);r2=panel("2 · (24,26,True) → ACEPTADO",0,-2.94,w=7.9,c=CY,size=26)
  self.play(FadeIn(r1),run_time=.5);self.play(FadeIn(r2),run_time=.55);self.stat("No más de dos intentos","Si ninguno pasa: FALLO; no inventar éxito.");self.wait(1.6);self.clean()
  self.h("¿Aporta valor la cooperación?","Comparar contra una referencia bajo las mismas condiciones")
  for i,(a,c) in enumerate([("CALIDAD · aceptadas/evaluadas",CY),("COSTE · llamadas, tokens y recursos",AM),("LATENCIA · tiempo total",SO),("CONTROL · mismos casos",CY)]):
   self.play(FadeIn(panel(a,0,2.85-i*1.6,w=7.6,c=c,size=28),shift=DOWN*.2),run_time=.44)
  self.stat("r = N_aceptadas/N_evaluadas","N_evaluadas > 0 · simulación, no benchmark real.");self.wait(1.3)
