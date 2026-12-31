"""ES003 next-token generation. One coherent explicitly synthetic 6-token model. Silent visual preliminary."""
from manim import *
import numpy as np
from toy_llm import *
config.frame_width=9;config.frame_height=16;config.pixel_width=540;config.pixel_height=960;config.frame_rate=24
BG="#071A28";CY="#35E4DE";AM="#FFC66D";WH="#F5F8FA";SO="#A4BDC8";GR="#355567";PK="#FF82B3";DARK="#0C2A38";TEAL="#167C81"
config.background_color=BG
def p(x,y):return np.array([x,y,0.])
def T(s,y=0,size=33,c=WH,bold=False,x=0,width=8.1,font="DejaVu Sans"):
 a=Text(s,font=font,font_size=size,color=c,weight="BOLD" if bold else "NORMAL",line_spacing=.95)
 if a.width>width:a.scale_to_fit_width(width)
 return a.move_to(p(x,y))
def box(s,x,y,w,h,c=CY,size=29,fill=DARK):
 return VGroup(RoundedRectangle(width=w,height=h,corner_radius=.14,stroke_color=c,stroke_width=2.6,fill_color=fill,fill_opacity=1).move_to(p(x,y)),T(s,y,size,c,True,x,w-.22))
def formatv(x,nd=2):
 if isinstance(x,str):return x
 if np.isneginf(x):return "−∞"
 if abs(x)<.5*10**(-nd):x=0
 return f"{x:.{nd}f}".replace("-", "−").replace(".",",")
def mat(m,x=0,y=0,cw=1.35,ch=.91,nd=2,colors=None,labels=False,heat=False):
 g=VGroup();cells=[]
 nr,nc=np.shape(m)
 for i,row in enumerate(m):
  rr=[]
  for j,v in enumerate(row):
   xx=x+(j-(nc-1)/2)*cw;yy=y+((nr-1)/2-i)*ch;c=colors[i][j] if colors else CY
   f=DARK
   if heat and not isinstance(v,str):f=interpolate_color(ManimColor(DARK),ManimColor(TEAL),float(np.clip(v,0,1))*.9)
   q=box(formatv(v,nd),xx,yy,cw-.075,ch-.075,c=c,size=27,fill=f)
   if np.isneginf(v) if not isinstance(v,str) else False:q[0].set_fill("#473345")
   g.add(q);rr.append(q)
  cells.append(rr)
  if labels:g.add(T(str(i+1),y+((nr-1)/2-i)*ch,23,SO,True,x-(nc/2)*cw-.30,width=.48))
 return g,cells
def chiprow(y,showid=True,compact=False,w=1.95):
 a=VGroup()
 for i,word in enumerate(TOKENS[:4]):
  xx=(i-1.5)*w;label=("␣digital" if i==2 else word)
  # use visible space marker; no glyph box risk; replace marker with clear text
  label="[esp]digital" if i==2 else word
  q=box(label,xx,y,w-.08,.82,CY,26);a.add(q)
  if showid:a.add(T(str(i if compact else DISPLAY_IDS[i]),y-.67,27,AM,True,xx))
 return a
def arrow(a,b,c=CY):
 return Arrow(a,b,buff=0,color=c,stroke_width=4,max_tip_length_to_length_ratio=.22)
def hval(a,nd=3):return "["+"; ".join(formatv(x,nd) for x in a)+"]"
class ES003(Scene):
 def brand(self):
  self.b=VGroup(T("INTELLECTA / ES003",7.28,23,CY,True,-2.28),T("ESPECIAL · LLM",7.28,22,SO,True,2.52));self.add(self.b)
 def h(self,title,sub):
  self.add(T(title,6.04,46,WH,True),T(sub,4.82,27,SO,True))
 def foot(self,line,detail=None,y=-5.25):
  self.add(T(line,y,35,AM,True))
  if detail:self.add(T(detail,y-.95,26,SO))
 def clean(self):self.remove(*[m for m in self.mobjects if m is not self.b])
 def transition(self,old,new,sec=.25):
  self.remove(old);self.add(new);self.wait(sec)
 def construct(self):
  self.brand();self.hook();self.clean();self.tokenize();self.clean();self.embed();self.clean();self.project();self.clean();self.score();self.clean();self.mask();self.clean();self.weight();self.clean();self.block();self.clean();self.output();self.clean();self.decode();self.clean();self.repeat()
 def hook(self):
  self.h("¿Qué ocurre dentro de un LLM\nantes del siguiente token?","RECORRIDO COMPLETO · EJEMPLO DIDÁCTICO")
  text=T("Electrónica digital.  ▌",3.1,50,WH,True);self.add(text);self.wait(.35)
  tok=chiprow(1.65,False);self.play(LaggedStart(*[GrowFromCenter(q) for q in tok],lag_ratio=.08),run_time=.8)
  self.play(FadeOut(text),tok.animate.shift(UP*1.45),run_time=.25)
  vec,_=mat(D["X"],x=-2.28,y=.60,cw=1.00,ch=.69,nd=0);self.play(FadeIn(vec,shift=DOWN*.25),run_time=.65)
  att,_=mat(D["A"],x=2.05,y=.6,cw=.83,ch=.69,nd=1,heat=True);self.play(GrowArrow(arrow(p(-.8,.6),p(.18,.6),AM)),FadeIn(att,shift=RIGHT*.2),run_time=.75)
  b=box("Bloque Transformer",0,-1.55,6.7,.88,CY,29);self.play(FadeIn(b),run_time=.4)
  self.play(GrowArrow(arrow(p(0,-2.02),p(0,-2.74),AM)),run_time=.35)
  self.add(T("Siguiente token", -3.12,28,SO,True));ans=T("« sí»", -4.12,72,AM,True);self.play(GrowFromCenter(ans),run_time=.60)
  self.add(T("El modelo predice una distribución, no una frase completa.",-5.66,28,SO));self.wait(1.2)
 def tokenize(self):
  self.h("Primero: texto → IDs","TOKENIZADOR · LOS TOKENS NO SON NECESARIAMENTE PALABRAS")
  self.add(T("Electrónica digital.",3.05,45,WH,True))
  chips=chiprow(.95,True);self.play(LaggedStart(*[FadeIn(q,shift=DOWN*.17) for q in chips],lag_ratio=.08),run_time=1.45)
  self.add(T("[esp] = espacio",-.46,26,SO));self.foot("IDs ficticios del ejemplo original","Electró → 17 · nica → 8 · [esp]digital → 23 · . → 5",y=-3.0);self.wait(1.5)
  # Explicit remapping to contiguous toy rows for model below, not a real tokenizer.
  self.add(T("Para calcular: vocabulario mínimo de 6 tokens",-4.98,32,AM,True))
  mini=T("17→0    8→1    23→2    5→3    « sí»→4    « no»→5",-6.0,27,WH,True);self.play(FadeIn(mini),run_time=.55);self.wait(1.45)
 def embed(self):
  self.h("Un número se vuelve vector","EMBEDDING APRENDIDO EN MODELOS REALES · AQUÍ FIJO A MANO")
  chips=chiprow(3.3,True,True);self.add(chips)
  ee,c=mat(E[:4],x=-2.4,y=.25,cw=1.03,ch=.84,nd=1,labels=True);pp,_=mat(P[:4],x=.25,y=.25,cw=1.03,ch=.84,nd=1);xx,_=mat(D["X"],x=2.9,y=.25,cw=1.0,ch=.84,nd=1)
  self.add(T("E[tᵢ,:]",2.0,30,CY,True,-2.4),T("Pᵢ",2.0,30,SO,True,.25),T("X",2.0,30,CY,True,2.9))
  self.play(FadeIn(ee),run_time=.7);self.play(FadeIn(pp),run_time=.7);self.add(T("+",.25,35,AM,True,-1.07),T("=",.25,35,AM,True,1.58));self.play(FadeIn(xx,shift=RIGHT*.18),run_time=.7)
  self.add(T("Posición aquí: vector sumado (no única técnica)",-2.6,28,SO,True))
  self.foot("xᵢ = E[tᵢ,:]    ·    Xᵢ = xᵢ + Pᵢ","4 posiciones × d_model=2. Ejemplo didáctico; no LLM entrenado.");self.wait(2.5)
 def project(self):
  self.h("Tres proyecciones de X","SELF-ATTENTION · MISMAS 4 POSICIONES, TRES REPRESENTACIONES")
  x,_=mat(D["X"],y=2.45,cw=.88,ch=.56,nd=0);self.add(x,T("X",2.45,34,CY,True,x=-1.8))
  q,_=mat(D["Q"],x=-2.64,y=-.54,cw=.88,ch=.65,nd=0);k,_=mat(D["K"],x=0,y=-.54,cw=.88,ch=.65,nd=0);v,_=mat(D["V"],x=2.64,y=-.54,cw=.88,ch=.65,nd=0)
  self.add(Line(p(0,1.34),p(0,1.07),color=CY,stroke_width=3),Line(p(-2.64,1.07),p(2.64,1.07),color=CY,stroke_width=3))
  for j,(a,c) in enumerate(zip([q,k,v],[CY,CY,AM])):
   xx=(j-1)*2.64;self.play(GrowArrow(arrow(p(xx,1.07),p(xx,.70),c)),FadeIn(a,shift=DOWN*.17),run_time=.65)
  self.add(T("Q consulta",-2.13,28,CY,True,-2.64),T("K clave",-2.13,28,CY,True,0),T("V valor",-2.13,28,AM,True,2.64))
  self.foot("Q=XW_Q · K=XW_K · V=XW_V","Matrices 4×2 · una cabeza · d_k=d_v=2.\nW_Q=W_K=I; W_V=diag(2,4) (ejemplo)");self.wait(2.3)
 def score(self):
  self.h("¿Con qué posiciones\nse relaciona cada token?","PRODUCTO INTERNO ENTRE CONSULTAS Y CLAVES")
  g,cells=mat(D["S"],y=.3,cw=1.5,ch=1.0,nd=3,labels=True);self.add(T("CLAVES j →",2.9,27,SO,True),T("CONSULTAS i",3.57,25,SO,True))
  for i in range(4):self.play(FadeIn(VGroup(*cells[i]),shift=RIGHT*.13),run_time=.35)
  # row labels separate from cells
  for i in range(4):self.add(T(str(i+1),.3+(1.5-i),24,SO,True,x=-3.35,width=.37))
  row=SurroundingRectangle(VGroup(*cells[3]),color=AM,stroke_width=4,buff=.06);self.play(Create(row),run_time=.5)
  self.add(T("q₄=[1,0]   ·   q₄·k₁=1   ·   q₄·k₂=0",-2.45,29,SO,True))
  self.foot("S = QKᵀ / √d_k","S₄ = [0,707; 0; 0,707; 0,707]  ·  d_k=2");self.wait(2.7)
 def mask(self):
  self.h("Pero no puede mirar\nel futuro","GENERACIÓN AUTORREGRESIVA · LA MÁSCARA SE SUMA ANTES DE SOFTMAX")
  g,c=mat(D["S"],y=.5,cw=1.48,ch=1.03,nd=2,labels=True);self.add(g)
  self.add(T("Columnas: claves j  ·  filas: consultas i",3.25,29,SO,True))
  # Each disallowed upper-triangular cell turns into -infinity; no text morph.
  for i in range(3):
   for j in range(i+1,4):
    q=c[i][j];new=box("−∞",q[0].get_center()[0],q[0].get_center()[1],1.405,.955,PK,32,fill="#473345")
    self.remove(q[1]);self.play(q[0].animate.set_fill("#473345").set_stroke(PK),FadeIn(new[1]),run_time=.20)
  self.add(T("Mᵢⱼ = 0 si j ≤ i ; −∞ si j > i",-2.55,30,WH,True))
  self.foot("La fila i solo ve posiciones ≤ i","La fila 4 sí puede atender todo el prefijo.");self.wait(3.2)
 def weight(self):
  self.h("Softmax: atención por fila","A = softmax_por_fila(S + M)")
  gg,cc=mat(D["A"],y=1.05,cw=1.5,ch=.90,nd=3,labels=True,heat=True);self.add(gg)
  self.add(T("Cada fila suma 1 antes del redondeo",3.28,29,SO,True))
  for i in range(4):
   frame=SurroundingRectangle(VGroup(*cc[i]),color=AM,stroke_width=3,buff=.04);self.play(Create(frame),run_time=.26);self.play(FadeOut(frame),run_time=.18)
  self.add(SurroundingRectangle(VGroup(*cc[3]),color=AM,stroke_width=3,buff=.05))
  self.add(T("Fila 4: 0,286 · 0,141 · 0,286 · 0,286",-1.12,30,AM,True))
  xcoords=[-2.85,-.95,.95,2.85]
  vals=VGroup(*[box(hval(D["V"][i],0),xx,-2.08,1.7,.85,c=CY,size=27) for i,xx in enumerate(xcoords)]);self.add(vals)
  result=box(hval(D["O"][-1],3),0,-3.84,4.3,.9,AM,31)
  for i,xx in enumerate(xcoords):
   ln=arrow(p(xx,-2.55),p((i-1.5)*.56,-3.33),c=SO);ln.set_stroke(width=2+8*D["A"][-1,i]);self.play(GrowArrow(ln),run_time=.24)
  self.play(FadeIn(result),run_time=.5);self.foot("O = A V W_O ; W_O=I","La salida es una suma ponderada de V, no de K.",y=-5.45);self.wait(3.1)
 def block(self):
  self.h("No termina en atención","BLOQUE DECODER DIDÁCTICO: POST-NORM, UNA CABEZA")
  labels=[("X₄",hval(D["X"][-1],3)),("O₄",hval(D["O"][-1],3)),("X₄+O₄",hval(D["R1"][-1],3)),("LayerNorm",hval(D["H1"][-1],3))]
  for i,(name,value) in enumerate(labels):
   y=3.28-i*1.49;self.add(T(name,y,28,SO,True,x=-2.78,width=2.4));g=box(value,1.12,y,4.5,.92,CY if i<2 else AM,30);self.play(FadeIn(g,shift=DOWN*.18),run_time=.45)
  self.add(T("LN(v) = (v − μ) / √(σ² + ε)",-2.90,32,WH,True))
  self.foot("H₁ = LN(X + O)","Residual conserva entrada; normalización por vector. ε=10⁻⁵");self.wait(3.15);self.clean()
  self.h("MLP y segunda conexión residual","Ejemplo: ReLU(H₁ W₁)W₂ ; W₁=I ; W₂=0,5I")
  # explicit active nonlinear branch
  h=box(hval(D["H1"][-1],3),0,3.2,5.3,.9,CY,32);self.add(h)
  self.play(GrowArrow(arrow(p(0,2.68),p(0,1.83),AM)),run_time=.4);m=box("MLP: "+hval(D["F"][-1],3),0,1.34,5.5,.9,AM,30);self.add(m)
  self.play(GrowArrow(arrow(p(0,.83),p(0,-.05),AM)),run_time=.4);r=box("H₁ + MLP: "+hval(D["R2"][-1],3),0,-.54,6.7,.93,CY,29);self.add(r)
  # visible skip path from H1 around left
  path=VGroup(Line(p(-2.65,3.2),p(-3.65,3.2),color=CY),Line(p(-3.65,3.2),p(-3.65,-.54),color=CY),Arrow(p(-3.65,-.54),p(-3.35,-.54),buff=0,color=CY,stroke_width=3));self.play(Create(path),run_time=.7)
  self.play(GrowArrow(arrow(p(0,-1.05),p(0,-1.86),AM)),run_time=.4);self.add(box("LN → h₄ ≈ "+hval(D["H2"][-1],3),0,-2.37,6.9,.94,AM,30))
  self.foot("H₂ = LN(H₁ + MLP(H₁))","LLM reales repiten bloques y suelen usar varias cabezas.\nLa normalización puede ir antes, según arquitectura.");self.wait(2.4)
 def output(self):
  self.h("De contexto a logits","ÚLTIMA POSICIÓN · PROYECCIÓN DE SALIDA AL VOCABULARIO")
  self.add(box("h₄ ≈ [1; −1]",0,3.38,6.0,.92,CY,35))
  self.play(GrowArrow(arrow(p(0,2.88),p(0,1.93),AM)),run_time=.5)
  z=D["Z"][-1];labs=["Electró","nica","[esp]digital",".","[esp]sí","[esp]no"]
  for i,(l,x) in enumerate(zip(labs,z)):
   y=1.5-i*.78;self.add(T(l,y,27,SO,True,x=-2.0,width=3.8));b=box(formatv(x,2),1.8,y,2.6,.69,AM if i>=4 else CY,30);self.play(FadeIn(b,shift=LEFT*.14),run_time=.27)
  self.add(T("z_sí ≈ h₁ − h₂ = 2 ; z_no ≈ h₁ = 1",-3.35,30,SO,True))
  self.foot("z = h W_salida + b","6 logits → 6 tokens del mismo vocabulario. No son probabilidades.");self.wait(3.1)
 def decode(self):
  self.h("Ahora sí: probabilidades","pⱼ = exp(zⱼ) / Σ exp(zₖ) · TEMPERATURA 1")
  pr=D["probs"];labs=["Electró","nica","[esp]digital",".","[esp]sí","[esp]no"]
  for i,(l,x) in enumerate(zip(labs,pr)):
   y=3.30-i*1.03;self.add(T(l,y,25,WH,True,x=-3.07,width=1.78))
   bg=Rectangle(width=4.10,height=.48,fill_color=DARK,fill_opacity=1,color=GR,stroke_width=1.4).move_to(p(.06,y));self.add(bg)
   c=AM if i==4 else CY
   bar=Rectangle(width=4.10*x,height=.46,fill_color=c,fill_opacity=1,stroke_width=0).move_to(p(-1.99+2.05*x,y));self.play(GrowFromEdge(bar,LEFT),run_time=.28)
   self.add(T(f"{100*x:.1f}%".replace(".",","),y,27,c,True,x=3.02,width=1.82))
  self.add(T("Suma = 1 (antes de redondear)",-3.12,27,SO,True));self.foot("Greedy: argmax → « sí»","Muestreo: puede elegir otro token según p.",y=-4.55);self.wait(2.0);self.clean()
  self.h("Greedy no es muestreo","MISMA DISTRIBUCIÓN · DISTINTA REGLA DE ELECCIÓN")
  colors=[GR,SO,TEAL,PK,AM,CY];start=-3.65;cum=0
  for i,(v,col) in enumerate(zip(pr,colors)):
   bar=Rectangle(width=7.3*v,height=.90,fill_color=col,fill_opacity=1,stroke_width=0).move_to(p(start+7.3*(cum+v/2),1.35));self.play(FadeIn(bar),run_time=.15);cum+=v
  self.add(T("0",.66,26,SO,True,-3.65),T("1",.66,26,SO,True,3.65),T("« sí»",2.02,28,AM,True,x=start+7.3*(pr[:4].sum()+pr[4]/2)),T("« no»",2.02,28,CY,True,x=start+7.3*(pr[:5].sum()+pr[5]/2)))
  tracker=ValueTracker(0);mark=always_redraw(lambda: Arrow(p(start+7.3*tracker.get_value(),-.30),p(start+7.3*tracker.get_value(),.83),buff=0,color=WH,stroke_width=5));self.add(mark)
  self.play(tracker.animate.set_value(.85),run_time=1.5,rate_func=linear)
  self.add(T("u = 0,85 → « no»",-1.0,42,CY,True),T("Ejemplo de muestreo (u fijado para ilustrar)",-2.15,27,SO))
  self.foot("Greedy habría elegido « sí»","u uniforme en [0,1): la acumulada elige\nel intervalo correspondiente.");self.wait(2.3)
 def repeat(self):
  self.h("El token vuelve a la entrada","AUTORREGRESIÓN: REPETIR HASTA CRITERIO DE PARADA")
  self.add(T("Electrónica digital.",3.15,48,WH,True))
  tok=chiprow(1.68,False,w=1.64);tok.shift(LEFT*.7);self.add(tok)
  q=box("« sí»",3.35,1.68,1.40,.82,AM,34);self.play(FadeIn(q,shift=LEFT*.25),run_time=.6)
  self.add(T("Nuevo prefijo (si se usa greedy)",.75,30,SO,True))
  self.play(GrowArrow(arrow(p(0,.42),p(0,-.46),AM)),run_time=.45)
  self.add(box("p(t₅ | t₁,…,t₄) → t₅",0,-.95,7.25,.9,CY,32))
  self.play(GrowArrow(arrow(p(0,-1.46),p(0,-2.30),AM)),run_time=.4);self.add(box("p(t₆ | t₁,…,t₅)",0,-2.79,6.5,.9,CY,32))
  self.foot("Un token a la vez","Texto → tokens → vectores → atención → logits → decisión. Repetir.");self.wait(2.5)
