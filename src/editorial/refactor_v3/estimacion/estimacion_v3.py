"""Silent Manim v3 prototypes, native animation, mathematical examples retained exactly."""
from manim import *
from models import *
config.background_color="#071A28";config.frame_width=9;config.frame_height=16
BG="#071A28";TEAL="#35E4DE";AMBER="#FFC66D";WHITE="#F5F8FA";MUTED="#9CB8C6";GRID="#315568";ROSE="#F687BE";GREEN="#9DEB75";PANEL="#102B3B"
def T(s,size=35,c=WHITE,w=7.85):
 o=Text(str(s),font="DejaVu Sans",font_size=size,color=c,line_spacing=.84)
 if o.width>w:o.scale_to_fit_width(w)
 return o
def title(a,b):
 return VGroup(T(a,51,WHITE),T(b,46,TEAL)).arrange(DOWN,buff=.12).move_to([0,6.24,0])
def body(lines,y=-5.4,size=36,c=WHITE,w=7.8,buff=.20):
 if isinstance(lines,str):lines=[lines]
 return VGroup(*[T(s,size,c,w) for s in lines]).arrange(DOWN,buff=buff).move_to([0,y,0])
def swap(old,new,d=.3):return Succession(FadeOut(old,run_time=d*.4),FadeIn(new,run_time=d*.6))
def head(s,ep,h):
 s.add(T("INTELLECTA",22,MUTED).move_to([-2.90,7.4,0]),T(ep,22,MUTED).move_to([2.65,7.4,0]),h)
def axes(xr,yr,xt,yt,xlen=6.5,ylen=5.2,center=(.27,1.0),xl="",yl=""):
 ax=Axes(x_range=xr,y_range=yr,x_length=xlen,y_length=ylen,tips=False,
   axis_config={"stroke_width":2.6,"color":MUTED,"include_ticks":False}).move_to([*center,0])
 lines=VGroup()
 for v in xt:
  lines.add(Line(ax.c2p(v,yr[0]),ax.c2p(v,yr[1]),color=GRID,stroke_width=1.4))
  lines.add(T(f'{v:g}',24,MUTED).next_to(ax.c2p(v,yr[0]),DOWN,buff=.12))
 for v in yt:
  lines.add(Line(ax.c2p(xr[0],v),ax.c2p(xr[1],v),color=GRID,stroke_width=1.4))
  lines.add(T(f'{v:g}',24,MUTED).next_to(ax.c2p(xr[0],v),LEFT,buff=.11))
 if xl:lines.add(T(xl,28,MUTED).next_to(ax.c2p((xr[0]+xr[1])/2,yr[0]),DOWN,buff=.55))
 if yl:lines.add(T(yl,28,MUTED).next_to(ax.c2p(xr[0],yr[1]),UP,buff=.30).shift(RIGHT*.72))
 return ax,VGroup(lines,ax)
def curve(ax,x,y,col,width=4):
 return VMobject(stroke_color=col,stroke_width=width).set_points_as_corners([ax.c2p(float(a),float(b)) for a,b in zip(x,y)])
def legend(items,y=-3.6,size=27):
 groups=[]
 for col,label in items:
  groups.append(VGroup(Dot(radius=.075,color=col),T(label,size,col)).arrange(RIGHT,buff=.11))
 return VGroup(*groups).arrange(RIGHT,buff=.27).move_to([0,y,0])

class EP004(Scene):
 def construct(self):
  h=title("¿Un sensor ruidoso","puede estimar mejor?")
  head(self,"EP004 • KALMAN",h)
  ax,g=axes([0,60,15],[3.5,6.5,.5],[0,15,30,45,60],[3.5,4,4.5,5,5.5,6,6.5],xl="Índice de muestra",yl="Nivel (m)")
  truth=Line(ax.c2p(0,TRUTH),ax.c2p(60,TRUTH),color=TEAL,stroke_width=4)
  self.add(g,truth)
  dots=[Dot(ax.c2p(k,z),radius=.060,color=AMBER) for k,z in enumerate(Z)]
  leg=legend([(TEAL,"Real"),(AMBER,"Sensor"),(GREEN,"Estimación")],-3.35)
  self.add(leg)
  note=body("61 muestras simuladas · σ del sensor = 0,6 m",-4.65,35,WHITE)
  self.add(note)
  self.add(*dots[:5])
  self.play(LaggedStart(*[GrowFromCenter(d) for d in dots[5:]],lag_ratio=.028),run_time=1.8)
  line=curve(ax,range(N),X,GREEN,5)
  self.play(Create(line),run_time=1.5)
  n=body(["RMSE sensor 0,58 m","RMSE estimación 0,15 m"],-5.9,39,GREEN)
  self.play(FadeIn(n),run_time=.35);self.wait(1.5)
  hh=title("Filtro de Kalman","Predicción + medición")
  self.play(swap(h,hh,.45),FadeOut(VGroup(g,truth,*dots,line,leg,note,n)),run_time=.45);h=hh
  # Exact first-sample model displayed as a simple idealized tank gauge.
  tank=RoundedRectangle(width=3.25,height=6.2,corner_radius=.16,color=MUTED,stroke_width=4,fill_color=PANEL,fill_opacity=.5).move_to([-1.55,.88,0])
  bottom=-2.22;top=3.98
  y=lambda x:bottom+(x-1.8)/(6.5-1.8)*(top-bottom)
  water=Rectangle(width=3.1,height=y(TRUTH)-bottom,stroke_width=0,fill_color="#184951",fill_opacity=.82).move_to([-1.55,(y(TRUTH)+bottom)/2,0])
  scale=VGroup()
  for v in [3,4,5,6]:
   scale.add(Line([-3.22,y(v),0],[-3.05,y(v),0],color=MUTED,stroke_width=3),T(f'{v} m',23,MUTED).next_to([-3.24,y(v),0],LEFT,buff=.12))
  self.add(tank,water,scale)
  real=Line([-3.1,y(TRUTH),0],[.05,y(TRUTH),0],color=TEAL,stroke_width=4)
  zmark=Line([-3.1,y(Z[0]),0],[.05,y(Z[0]),0],color=AMBER,stroke_width=4)
  xmark=Line([-3.1,y(X0),0],[.05,y(X0),0],color=GREEN,stroke_width=4)
  mreal=T("Real: 5 m",28,TEAL).move_to([2.1,y(TRUTH)+.5,0])
  mz=T("z₁ = 5,215 m",29,AMBER).move_to([2.1,y(Z[0])+1.1,0])
  mx=T("x̂₀ = 3 m",29,GREEN).move_to([2.1,y(X0),0])
  self.play(Create(real),FadeIn(mreal),Create(xmark),FadeIn(mx),run_time=.5)
  self.play(Create(zmark),FadeIn(mz),run_time=.4)
  b=body(["Modelo escalar: xₖ = xₖ₋₁ + wₖ","zₖ = xₖ + vₖ","Q = 0,01 m²; R = 0,36 m²; P₀ = 1 m²"],-5.18,34,WHITE)
  self.play(FadeIn(b),run_time=.3);self.wait(2.1)
  hh=title("1. Predecir","Antes de leer el sensor")
  nb=body(["x̂⁻₁ = x̂₀ = 3 m","P⁻₁ = P₀ + Q = 1,01 m²"],-5.15,40,TEAL)
  self.play(swap(h,hh,.4),swap(b,nb,.4),FadeOut(zmark),FadeOut(mz),run_time=.4);h=hh;b=nb
  # Uncertainty illustration: sigma of prior estimate, not a confidence guarantee.
  pp=PRIOR[0,1];sy=np.sqrt(pp); band=Rectangle(width=.5,height=y(X0+sy)-y(X0-sy),fill_color=GREEN,fill_opacity=.25,stroke_width=0).move_to([-.25,(y(X0+sy)+y(X0-sy))/2,0])
  bandlab=T("Banda: ±√P",25,GREEN).move_to([-1.55,-3.05,0])
  self.play(FadeIn(band),FadeIn(bandlab),run_time=.35);self.wait(1.65)
  hh=title("2. Corregir","Ponderar el residuo")
  nb=body(["e₁ = z₁ − x̂⁻₁ = 2,215 m","K₁ = P⁻₁/(P⁻₁ + R) = 0,737226"],-5.16,36,WHITE)
  self.play(swap(h,hh,.4),swap(b,nb,.4),FadeIn(zmark),FadeIn(mz),run_time=.4);h=hh;b=nb
  innovation_arrow=DoubleArrow([.10,y(X0),0],[.10,y(Z[0]),0],buff=.02,color=AMBER,stroke_width=4,max_tip_length_to_length_ratio=.12)
  self.play(Create(innovation_arrow),run_time=.45)
  self.wait(1.65)
  nb=body(["x̂₁ = x̂⁻₁ + K₁e₁","x̂₁ = 4,633151 m"],-5.15,39,GREEN)
  nxmark=Line([-3.1,y(X[0]),0],[.05,y(X[0]),0],color=GREEN,stroke_width=5)
  nmx=T("x̂₁ = 4,633 m",29,GREEN).move_to([2.1,y(X[0])-.40,0])
  self.play(swap(b,nb,.38),Transform(xmark,nxmark),swap(mx,nmx,.38),FadeOut(innovation_arrow),run_time=.75);b=nb;mx=nmx
  self.wait(1.35)
  nb=body(["P₁ = (1 − K₁)P⁻₁","P₁ = 0,265401 m²"],-5.15,40,GREEN)
  nband=Rectangle(width=.5,height=y(X[0]+np.sqrt(P[0]))-y(X[0]-np.sqrt(P[0])),fill_color=GREEN,fill_opacity=.25,stroke_width=0).move_to([-.25,y(X[0]),0])
  self.play(swap(b,nb,.38),Transform(band,nband),run_time=.55);b=nb
  self.wait(1.7)
  # Remove all scene mobjects except brand and title robustly, including residual arrow.
  to_remove=[tank,water,scale,real,zmark,xmark,mreal,mz,mx,b,band,bandlab]
  hh=title("Repetir con 61 muestras","La incertidumbre converge")
  self.play(swap(h,hh,.45),FadeOut(VGroup(*to_remove)),run_time=.45);h=hh
  ax,g=axes([0,60,15],[0,.30,.05],[0,15,30,45,60],[0,.10,.20,.30],xl="Índice de muestra",yl="P (m²)")
  self.add(g)
  pline=curve(ax,range(N),P,TEAL,5);asym=DashedLine(ax.c2p(0,PINF),ax.c2p(60,PINF),color=AMBER,stroke_width=3)
  self.play(Create(pline),run_time=1.45);self.play(Create(asym),run_time=.35)
  n=body(["P → 0,055208 m²","Q y R elegidos para esta simulación.","No son parámetros universales: identificarlos."],-5.45,36,WHITE)
  self.play(FadeIn(n),run_time=.36);self.wait(2.35)
  hh=title("Conclusión","Estimación, no verdad exacta")
  nn=body(["La verdad sintética era constante: 5 m.","Modelo de filtro admite variación (Q>0).","Menor RMSE en este ejemplo, no garantía universal."],-5.4,34,TEAL)
  self.play(swap(h,hh,.38),swap(n,nn,.38),run_time=.38);self.wait(2)

class EP005(Scene):
 def construct(self):
  h=title("¿Cómo puede 15 Hz","parecer apenas 3 Hz?")
  head(self,"EP005 • MUESTREO",h)
  ax,g=axes([0,1,.25],[-1.2,1.2,.4],[0,.25,.5,.75,1],[-1,0,1],xl="Tiempo (s)",yl="Amplitud",ylen=5.1)
  self.add(g)
  tt=np.linspace(0,1,1201)
  fast0=curve(ax,tt[:181],np.sin(2*np.pi*F2*tt[:181]),ROSE,3.4)
  fastrest=curve(ax,tt[180:],np.sin(2*np.pi*F2*tt[180:]),ROSE,3.4)
  fast=VGroup(fast0,fastrest)
  slow=curve(ax,tt,np.sin(2*np.pi*F1*tt),TEAL,5)
  dots=[Dot(ax.c2p(t,v),radius=.085,color=AMBER).set_z_index(5) for t,v in zip(TS,SAMPLES)]
  lg=legend([(ROSE,"15 Hz"),(TEAL,"3 Hz"),(AMBER,"Muestras")],-3.4)
  self.add(lg)
  self.add(fast0)
  self.play(Create(fastrest),run_time=1.2)
  self.play(LaggedStart(*[GrowFromCenter(d) for d in dots],lag_ratio=.14),run_time=1.15)
  self.play(Create(slow),run_time=1.1)
  note=body(["fₛ = 12 Hz: muestras idénticas.","Senos de fase inicial cero.","15 = 12 + 3  ⇒  alias de 3 Hz"],-5.1,39,TEAL)
  self.play(FadeIn(note),run_time=.35);self.wait(1.45)
  hh=title("Muestrear no es","medir continuamente")
  self.play(swap(h,hh,.43),FadeOut(fast),run_time=.43);h=hh
  nn=body(["Muestreo ideal, sin cuantización:","Tₛ = 1/fₛ = 1/12 s; x[k] = x(kTₛ)","A 3 Hz: 4 muestras por período."],-5.25,36,WHITE)
  self.play(swap(note,nn,.38),run_time=.38);note=nn
  # Highlight one period and its four sampling intervals.
  k0=0;k1=4
  br=BraceBetweenPoints(ax.c2p(TS[k0],1.15),ax.c2p(TS[k1],1.15),UP,color=TEAL)
  btxt=T("T = 1/3 s",28,TEAL).move_to([br.get_center()[0],4.55,0])
  self.play(GrowFromCenter(br),FadeIn(btxt),*[Indicate(dots[k],color=AMBER,scale_factor=1.22) for k in range(5)],run_time=.6)
  self.wait(1.4)
  hh=title("Frecuencia de Nyquist","fₛ/2 = 6 Hz")
  self.play(swap(h,hh,.42),FadeOut(VGroup(g,slow,*dots,lg,br,btxt,note)),run_time=.42);h=hh
  ax,g=axes([0,36,6],[0,6.6,1.5],[0,6,12,18,24,30,36],[0,3,6],xl="Frecuencia real (Hz)",yl="Alias (Hz)")
  self.add(g)
  xx=np.linspace(0,36,721);ff=curve(ax,xx,[fold(x) for x in xx],TEAL,5)
  self.play(Create(ff),run_time=1.45)
  dot=Dot(ax.c2p(15,3),color=AMBER,radius=.11)
  guides=VGroup(DashedLine(ax.c2p(15,0),dot.get_center(),color=AMBER),DashedLine(ax.c2p(0,3),dot.get_center(),color=AMBER))
  self.play(FadeIn(dot),Create(guides),run_time=.5)
  n=body(["Alias en magnitud:","|((f + fₛ/2) mod fₛ) − fₛ/2|","f = 15 Hz  →  3 Hz"],-5.35,37,TEAL)
  self.play(FadeIn(n),run_time=.35);self.wait(2.05)
  hh=title("Evitar aliasing","Filtrar antes del ADC")
  self.play(swap(h,hh,.45),FadeOut(VGroup(g,ff,dot,guides,n)),run_time=.45);h=hh
  boxes=[]
  for i,(top,sub,co) in enumerate([("Señal analógica","Banda útil + interferencias",AMBER),("Filtro analógico","Atenúa fuera de banda",TEAL),("ADC","Muestreo de la banda útil",GREEN)]):
   y=3.2-i*2.3;box=RoundedRectangle(width=6.7,height=1.42,corner_radius=.16,color=co,stroke_width=3,fill_color=PANEL,fill_opacity=1).move_to([0,y,0])
   txt=VGroup(T(top,41,co),T(sub,31,MUTED)).arrange(DOWN,buff=.13).move_to(box)
   boxes.append(VGroup(box,txt))
  self.play(FadeIn(boxes[0]),run_time=.34)
  arrows=[]
  for i in range(2):
   ar=Arrow(boxes[i].get_bottom(),boxes[i+1].get_top(),buff=.10,color=MUTED,stroke_width=5);arrows.append(ar)
   self.play(GrowArrow(ar),FadeIn(boxes[i+1]),run_time=.55)
  n=body(["Señal limitada en banda:","fₛ > 2 fₘₐₓ  (caso ideal).","El filtro real atenúa; no elimina todo."],-5.2,38,WHITE)
  self.play(FadeIn(n),run_time=.34);self.wait(1.8)
  hh=title("Un RC de primer orden","Corte f_c = 4 Hz")
  self.play(swap(h,hh,.42),FadeOut(VGroup(*boxes,*arrows,n)),run_time=.42);h=hh
  ax,g=axes([0,36,9],[0,1.1,.25],[0,9,18,27,36],[0,.25,.5,.75,1],xl="Frecuencia (Hz)",yl="|H(f)|")
  self.add(g)
  xxx=np.linspace(0,36,361);cc=curve(ax,xxx,np.abs(rc(xxx)),TEAL,5)
  self.play(Create(cc),run_time=1.25)
  p0=ax.c2p(FC,abs(rc(FC)));dot=Dot(p0,radius=.11,color=AMBER)
  guides=VGroup(DashedLine(ax.c2p(FC,0),p0,color=AMBER),DashedLine(ax.c2p(0,abs(rc(FC))),p0,color=AMBER))
  tag=T("4 Hz",27,AMBER).next_to(p0,UR,buff=.08)
  self.play(FadeIn(dot),Create(guides),FadeIn(tag),run_time=.4)
  n=body(["H(j2πf) = 1/(1 + j f/f_c)","En f_c: |H| = 0,7071  (−3,01 dB)","Fase = −45°: importa en control."],-5.35,37,TEAL)
  self.play(FadeIn(n),run_time=.35);self.wait(2.2)
  nn=body(["f = 15 Hz: |H| ≈ 0,258 (no cero).","Elegir filtro y fₛ según la banda útil."],-5.35,36,WHITE)
  self.play(swap(n,nn,.35),run_time=.35);self.wait(2.0)

class EP006(Scene):
 def construct(self):
  h=title("¿Encontrar 29","sin revisar toda la lista?")
  head(self,"EP006 • BÚSQUEDA",h)
  # 4x4, row-major sorted, exact 16 odds, indices shown.
  boxes={};vals={};idx={}
  for i,a in enumerate(A):
   x=-2.74+(i%4)*1.83;y=3.38-(i//4)*1.87
   boxes[i]=RoundedRectangle(width=1.59,height=1.56,corner_radius=.14,stroke_color=TEAL,stroke_width=3,fill_color=PANEL,fill_opacity=1).move_to([x,y,0])
   vals[i]=T(str(a),45,WHITE).move_to([x,y+.15,0]);idx[i]=T(str(i),25,MUTED).move_to([x,y-.44,0])
  self.add(*boxes.values(),*vals.values(),*idx.values())
  note=body("Objetivo = 29  •  arreglo ordenado",-4.52,37,WHITE)
  self.add(note)
  ltext=body("ℓ = 0, r = 15",-5.30,33,MUTED);self.add(ltext)
  compare=body("m = ⌊(ℓ + r)/2⌋ = 7",-6.03,34,TEAL);self.add(compare)
  prior=set(range(len(A)))
  for step,(lo,hi,m) in enumerate(HISTORY):
   nn=body(f"Comparación {step+1}: A[{m}] = {A[m]}",-4.52,37,AMBER)
   ll=body(f"ℓ = {lo}, r = {hi}  •  m = {m}",-5.30,33,MUTED)
   cc=body(f"{A[m]} {'<' if A[m]<TARGET else '='} {TARGET}",-6.03,44,AMBER if A[m]<TARGET else GREEN)
   self.play(swap(note,nn,.28),swap(ltext,ll,.28),swap(compare,cc,.28),
       boxes[m].animate.set_fill(AMBER if A[m]<TARGET else GREEN,opacity=.85).set_stroke(AMBER if A[m]<TARGET else GREEN,width=5),
       vals[m].animate.set_color(BG),idx[m].animate.set_color(BG),run_time=.36)
   note=nn;ltext=ll;compare=cc
   self.wait(.32)
   if A[m]<TARGET:
    newprior=set(range(m+1,hi+1));gone=prior-newprior;prior=newprior
    cc=body(f"Descartar índices {lo}–{m}",-6.03,37,TEAL)
    self.play(*[boxes[i].animate.set_fill(BG,opacity=1).set_stroke(GRID,width=2) for i in sorted(gone)],
      *[vals[i].animate.set_color("#5C7889") for i in sorted(gone)],*[idx[i].animate.set_color("#5C7889") for i in sorted(gone)],swap(compare,cc,.33),run_time=.34);compare=cc
    self.wait(.21)
   else:
    cc=body("Encontrado: A[14] = 29",-6.03,42,GREEN);self.play(swap(compare,cc,.3),run_time=.3);compare=cc
   self.wait(.24)
  hh=title("Encontrado","Solo 4 inspecciones")
  self.play(swap(h,hh,.37),run_time=.37);h=hh
  self.wait(1.3)
  hh=title("La condición esencial","El arreglo debe estar ordenado")
  self.play(swap(h,hh,.42),FadeOut(VGroup(*boxes.values(),*vals.values(),*idx.values(),note,ltext,compare)),run_time=.42);h=hh
  # Explicit algorithm decision diagram, native arrows/boxes, no fictitious search.
  center=RoundedRectangle(width=6.4,height=1.22,color=TEAL,stroke_width=3,fill_color=PANEL,fill_opacity=1).move_to([0,3.45,0])
  ct=T("m = ⌊(ℓ + r)/2⌋",40,TEAL).move_to(center)
  self.play(FadeIn(VGroup(center,ct)),run_time=.34)
  bxs=[]
  for x,top,sub,co in [(-2.28,"A[m] < x","ℓ ← m + 1",AMBER),(0,"A[m] = x","retorna m",GREEN),(2.28,"A[m] > x","r ← m − 1",TEAL)]:
   box=RoundedRectangle(width=2.12,height=1.8,color=co,stroke_width=3,fill_color=PANEL,fill_opacity=1).move_to([x,.45,0])
   lab=VGroup(T(top,30,co,w=1.91),T(sub,27,WHITE,w=1.91)).arrange(DOWN,buff=.18).move_to(box)
   ar=Arrow(center.get_bottom(),box.get_top(),buff=.12,color=co,stroke_width=4)
   bxs.append(VGroup(box,lab,ar));self.play(GrowArrow(ar),FadeIn(box),FadeIn(lab),run_time=.42)
  end=body(["Repetir mientras ℓ ≤ r.","Si ℓ > r, no está en el arreglo."],-3.8,39,WHITE)
  self.play(FadeIn(end),run_time=.35);self.wait(2.25)
  hh=title("¿Cuántas inspecciones","en el peor caso?")
  self.play(swap(h,hh,.43),FadeOut(VGroup(center,ct,*bxs,end)),run_time=.43);h=hh
  rows=[]
  for j,(nn,count) in enumerate([(16,5),(1024,11),(1000000,20)]):
   y=3.55-j*2.30
   desc=T(f"n = {nn:,}".replace(",","."),39,WHITE).move_to([-1.55,y+.51,0])
   num=T(str(count)+" máx.",41,AMBER).move_to([2.64,y+.51,0])
   seg=VGroup(*[RoundedRectangle(width=.28,height=.60,corner_radius=.06,stroke_width=0,fill_color=TEAL,fill_opacity=1).move_to([-3.30+i*.337,y-.36,0]) for i in range(count)])
   rows.append(VGroup(desc,num,seg));self.play(FadeIn(desc),FadeIn(num),LaggedStart(*[GrowFromCenter(x) for x in seg],lag_ratio=.06),run_time=.85)
  n=body(["Máximo: ⌊log₂ n⌋ + 1 para n ≥ 1.","Complejidad temporal O(log n).","El costo de ordenar es un problema aparte."],-5.3,36,TEAL)
  self.play(FadeIn(n),run_time=.35);self.wait(2.25)
  hh=title("La clave es descartar","La mitad del intervalo cada vez")
  self.play(swap(h,hh,.36),run_time=.36);self.wait(2.0)
