"""RSA matemático: exact course parameters and complete residue audit. All scenes silent and pedagogical."""
from manim import *
from math import gcd,lcm
import numpy as np,io
from pathlib import Path
from PIL import Image
import matplotlib
matplotlib.use('Agg')
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
config.background_color="#071A28";config.frame_width=8;config.frame_height=128/9;config.pixel_width=540;config.pixel_height=960;config.frame_rate=24
BG="#071A28";CY="#35E4DE";AM="#FFC66D";WH="#F5FAFF";MUT="#A8BCCB";GRID="#365B6B";RED="#FB8794";BLUE="#83CFFF";FONT="DejaVu Sans"
def T(s,n=33,c=WH,w=7.35,b=False):
 t=Text(str(s),font=FONT,font_size=n,color=c,weight=BOLD if b else NORMAL)
 if t.width>w:t.scale_to_fit_width(w)
 return t
def L(s,y,n=33,c=WH,w=7.35,b=False):return T(s,n,c,w,b).move_to([0,y,0])
def F(s,y,c=WH,h=.59,w=7.25,x=0):
 q=io.BytesIO();math_to_image('$'+s+'$',q,prop=FontProperties(size=33),dpi=170,format='png',color=c);q.seek(0);a=np.array(Image.open(q).convert('RGBA'));rgb=np.array(tuple(bytes.fromhex(c[1:])));j=int(np.argmin(rgb));al=np.clip((255-a[:,:,j].astype(float))/(255-rgb[j]),0,1);a[:,:,:3]=rgb;a[:,:,3]=(255*al).astype(np.uint8);im=ImageMobject(a).set_height(h)
 if im.width>w:im.set_width(w)
 return im.move_to([x,y,0])
def heading(a,b):return VGroup(L(a,6.08,44,WH,b=True),L(b,5.25,28,MUT))
def note(lines,y=-5.5,n=31,c=WH):return VGroup(*[T(s,n,c)for s in lines]).arrange(DOWN,buff=.21).move_to([0,y,0])
def card(x,y,w,h,t,sub='',col=CY):
 box=RoundedRectangle(width=w,height=h,corner_radius=.13,stroke_color=col,stroke_width=1.7,fill_color='#102B3D',fill_opacity=.86).move_to([x,y,0])
 label=T(t,31,col,w=w-.22,b=True).move_to([x,y+.14 if sub else y,0])
 return VGroup(box,label,T(sub,22,WH,w=w-.20).move_to([x,y-.25,0])) if sub else VGroup(box,label)
def arr(a,b,c=CY):return Arrow(a,b,buff=.07,color=c,stroke_width=4,max_tip_length_to_length_ratio=.22)
class Base(Scene):
 def begin(self,ep,a,b):
  self.add(T('INTELLECTA',24,CY,b=True).move_to([-2.68,6.77,0]),T(ep+'  •  ELECTRÓNICA',22,MUT).move_to([0,6.77,0]).to_edge(RIGHT,buff=.20));self.h=heading(a,b);self.add(self.h);self.body=None
 def change(self,a,b,*mobs):
  h=heading(a,b)
  if self.body:self.play(FadeOut(self.body),FadeOut(self.h),run_time=.24)
  else:self.play(FadeOut(self.h),run_time=.16)
  self.h=h;self.play(FadeIn(h),run_time=.25);self.body=Group(*mobs)
 def show(self,*mobs,rt=.45):
  self.play(*[FadeIn(m) for m in mobs],run_time=rt)
  if self.body is None:self.body=Group(*mobs)
  else:self.body.add(*mobs)
 def addgroup(self,*mobs):
  if self.body is None:self.body=Group(*mobs)
  else:self.body.add(*mobs)
 def note(self,*s,y=-5.55,n=29,c=WH):return note(s,y,n,c)
def axes(xr,yr,w=6.5,h=4.8,y=1.4):
 a=Axes(x_range=xr,y_range=yr,x_length=w,y_length=h,axis_config={'color':MUT,'stroke_width':2,'include_tip':False}).move_to([0,y,0]);return a
def path(a,f,lo,hi,col=CY):return a.plot(f,x_range=[lo,hi],color=col,stroke_width=5)
def dots(a,xs,ys,col=AM):return VGroup(*[Dot(a.c2p(x,y),radius=.075,color=col)for x,y in zip(xs,ys)])
class EP045(Base):
 def construct(self):
  self.begin('EP045','¿Cómo piensa un control digital?','Transformada Z · planta de primer orden')
  a=axes([0,8,1],[0,1.1,.25]);l=path(a,lambda k:1-.5**k,0,8);lab=VGroup(T('k = t/Tₛ',24,MUT).next_to(a,DOWN,.16),T('y[k]',25,MUT).next_to(a,UP,.1));st=VGroup(*[Line(a.c2p(k,0),a.c2p(k,1-.5**k),color=CY,stroke_width=4) for k in range(1,9)]);ds=dots(a,range(9),[1-.5**k for k in range(9)]);r=F(r'y[k]=1-(0.5)^k',-2.55,CY,.75);n=self.note('Muestras: 0 · 0,5 · 0,75 · 0,875…','Una ecuación discreta reproduce la curva.')
  self.add(a,lab,l,ds[0],ds[1],ds[2],st[0],st[1],r,n);self.addgroup(a,lab,r,n,st,ds,l);self.play(LaggedStart(*[AnimationGroup(Create(s),GrowFromCenter(d)) for s,d in zip(st[2:],ds[3:])],lag_ratio=.16),run_time=1.9);self.wait(1.1)
  self.change('La entrada se mantiene','Retención de orden cero (ZOH)')
  a=axes([0,5,1],[0,1.2,.3],6.5,3.8,1.5);step=VGroup(Line(a.c2p(0,0),a.c2p(0,1),color=AM,stroke_width=5),Line(a.c2p(0,1),a.c2p(5,1),color=AM,stroke_width=5));cv=path(a,lambda k:1-.5**k,0,5);samps=dots(a,range(6),[1-.5**k for k in range(6)]);eq1=F(r'\tau\frac{dy}{dt}+y=u',-1.25,WH,.72);eq2=F(r'a=e^{-T_s/\tau},\quad T_s=\tau\ln2\Rightarrow a=0.5',-2.4,AM,.63);eq3=F(r'y[k]=ay[k-1]+(1-a)u[k-1]',-3.55,CY,.66);n=self.note('El valor u[k−1] se retiene durante Tₛ.','Discretización exacta para esta planta.')
  self.show(a,eq1);self.play(Create(step),Create(cv),run_time=1.0);self.play(LaggedStart(*[GrowFromCenter(d)for d in samps],lag_ratio=.15),run_time=.8);self.addgroup(step,cv,samps);self.show(eq2,eq3,n,rt=.6);self.wait(1.6)
  self.change('¿Qué hace Z con un retraso?','Un período se transforma en z⁻¹')
  cards=VGroup(*[card(-2.35+i*2.35,2.8,2.02,1.0,f'x[{i}]',col=CY)for i in range(3)]);cards2=VGroup(*[card(-2.35+i*2.35,1.1,2.02,1.0,'0' if i==0 else f'x[{i-1}]',col=AM)for i in range(3)]);ar=VGroup(*[arr(cards[i].get_bottom(),cards2[i+1].get_top(),AM)for i in range(2)]);f1=F(r'X(z)=\sum_{k=-\infty}^{\infty}x[k]z^{-k}',-.35,CY,.84);f2=F(r'\mathcal{Z}\{x[k-1]\}=z^{-1}X(z)',-1.8,AM,.68);f3=F(r'Y=0.5z^{-1}Y+0.5z^{-1}U',-3.18,WH,.65)
  self.show(cards);self.play(LaggedStart(*[GrowArrow(x)for x in ar],lag_ratio=.25),run_time=.8);self.addgroup(ar);self.show(cards2,f1,f2,f3,self.note('Ejemplo causal dibujado; transformada bilateral.','La ecuación de transferencia supone reposo inicial.'));self.wait(1.6)
  self.change('Regancho: el círculo unitario','¿Cómo sabemos si es estable?')
  a=axes([-1.5,1.5,.5],[-1.5,1.5,.5],5.5,5.5,1.2);scale=5.5/3;center=a.c2p(0,0);un=Circle(radius=scale,color=CY,stroke_width=4).move_to(center);roc=Circle(radius=.5*scale,color=AM,stroke_width=4).move_to(center);p=a.c2p(.5,0);cross=VGroup(Line(p+UL*.12,p+DR*.12,color=RED,stroke_width=6),Line(p+UR*.12,p+DL*.12,color=RED,stroke_width=6));lab=T('polo 0,5',26,RED).next_to(p,DR,.18);f=F(r'G(z)=\frac{Y(z)}{U(z)}=\frac{0.5}{z-0.5}',-2.45,CY,.9)
  self.show(a);self.play(Create(un),Create(roc),run_time=.9);self.show(cross,lab,f,self.note('ROC causal: |z| > 0,5.','Incluye |z|=1 ⇒ BIBO estable.',c=CY));self.addgroup(un,roc);self.wait(1.8)
  self.change('Del análisis al código','Actualizar una vez por período Tₛ')
  p=F(r'y[k]=0.5y[k-1]+0.5u[k-1]',3.5,CY,.75);code=VGroup(card(0,1.8,6.7,1.0,'y = 0.5*y + 0.5*uPrev;',col=CY),card(0,.42,6.7,1.0,'uPrev = u;',col=AM));self.show(p,code);self.show(self.note('Inicializar y y uPrev en cero para este ejemplo.','Primero calcular y; luego guardar u actual.','No es una medición física.',y=-3.8));self.wait(2.9)
class EP046(Base):
 def construct(self):
  self.begin('EP046','¿IA dentro de un microcontrolador?','TinyML · inferencia local X / Y')
  imu=card(-2.35,2.6,2.1,1.5,'IMU','externa',CY);mcu=card(0,2.6,2.1,1.5,'ESP32-S3','modelo local',AM);out=card(2.35,2.6,2.1,1.5,'X o Y','clase',CY);ars=VGroup(arr(imu.get_right(),mcu.get_left(),CY),arr(mcu.get_right(),out.get_left(),AM));pulse=Dot(imu.get_right(),color=CY,radius=.11);self.add(imu,mcu,out,ars);self.addgroup(imu,mcu,out,ars,pulse);self.play(MoveAlongPath(pulse,Line(imu.get_right(),out.get_left())),run_time=1.25);self.show(L('I²C · ventana previamente segmentada',4.0,26,MUT),self.note('Ejemplo sintético: dos clases, no detecta reposo.','Sin validación en hardware.'));self.wait(1.1)
  self.change('De señal a dos números','RMS centrado de cuatro muestras')
  a=Axes(x_range=[1,4,1],y_range=[-1,1,.5],x_length=5.6,y_length=1.7,axis_config={'color':MUT,'include_tip':False}).move_to([0,3.0,0]);b=a.copy().move_to([0,.4,0]);vals=[.813,.237];group=[]
  for ax,z,c,lab in [(a,vals[0],CY,'X'),(b,vals[1],AM,'Y')]:
   p=VMobject(color=c,stroke_width=5).set_points_as_corners([ax.c2p(k,z*((-1)**(k-1)))for k in range(1,5)]);d=dots(ax,range(1,5),[z*((-1)**(k-1))for k in range(1,5)],c);lb=T(lab+' · RMS '+str(z).replace('.',','),26,c).next_to(ax,UP,.12);self.show(ax,lb);self.play(Create(p),LaggedStart(*[GrowFromCenter(t)for t in d],lag_ratio=.18),run_time=.8);self.addgroup(p,d)
  self.show(F(r'x_j=\frac{1}{g_0}\sqrt{\frac{1}{N}\sum_n(a_{j,n}-\bar a_j)^2}',-2.2,WH,.85),self.note('g₀=9,80665 m/s²; muestras ya normalizadas.','RMS no distingue el signo; media no elimina','gravedad variable en todos los casos.',n=27));self.wait(1.5)
  self.change('Entrenar con ocho ejemplos','Regresión logística · b=0 fijo')
  a=axes([0,1,.25],[0,1,.25],4.8,4.8,1.45);xy=np.array([[.55,.3],[.65,.15],[.7,.1],[.9,.3]]);p=dots(a,xy[:,0],xy[:,1],CY);q=dots(a,xy[:,1],xy[:,0],AM);diag=Line(a.c2p(0,0),a.c2p(1,1),color=WH,stroke_width=3);self.show(a);self.play(LaggedStart(*[GrowFromCenter(d)for d in p],lag_ratio=.12),LaggedStart(*[GrowFromCenter(d)for d in q],lag_ratio=.12),run_time=.8);self.play(Create(diag),run_time=.5);self.addgroup(p,q,diag);self.show(L('RMS X →   cian: X=1 · ámbar: Y=0',-1.31,25,MUT),F(r'p=\sigma(w^T x),\quad w\leftarrow w-0.2X^T(p-y)/8',-2.45,CY,.62),L('w ≈ (6,2447; −6,2447)',-3.5,31,AM),self.note('1000 pasos, datos separables, sin regularización.','No existe óptimo logístico finito.',n=28));self.wait(1.6)
  self.change('Regancho: solo dos pesos','Cuantización simétrica de este ejemplo')
  self.show(F(r'q=\mathrm{clip}(\mathrm{round}(r/s),-127,127)',4.1,WH,.65))
  entries=[(-2.0,'0,813','81',CY),(2.0,'0,237','24',AM)];g=VGroup()
  for x,r,q,c in entries:
   b1=card(x,2.8,2.7,1.0,r,'FP32',c);b2=card(x,.9,2.7,1.0,q,'INT8',c);ar=arr(b1.get_bottom(),b2.get_top(),c);self.show(b1);self.play(GrowArrow(ar),run_time=.35);self.show(b2);self.addgroup(ar)
  self.show(L('sₓ=0,01  ·  Z=0',-.18,30,WH),F(r'w=(6.2447,-6.2447)\to q_w=(127,-127)',-1.2,CY,.64),L('s_w ≈ 0,04917065 · Z=0',-2.25,29,MUT),self.note('Solo dos pesos: 8 → 2 bytes.','Excluye metadatos; no es toda implementación LiteRT.',n=27));self.wait(1.45)
  self.change('Una inferencia con dos productos','Acumulador entero INT32')
  self.show(F(r'127\times81=10287',3.5,CY,.8),F(r'-127\times24=-3048',2.15,AM,.8));a=card(0,.4,6.2,1.3,'A = 7239','INT32',CY);self.show(a)
  self.show(F(r'z_q=s_xs_wA=3.559463',-1.05,CY,.72),F(r'z_{FP32}=w^Tx=3.596931',-2.1,WH,.65),self.note('b=0, escalas positivas: A≥0 ⇒ X.','Cota absoluta de dos productos: 32258.',n=28));self.wait(1.4)
  self.change('El núcleo C++','Recibe características ya cuantizadas')
  lines=['char clasificar(int8_t x, int8_t y) {','  int32_t a = int32_t(127)*x','               - int32_t(127)*y;','  return a >= 0 ? \'X\' : \'Y\';','}'];g=VGroup(*[T(t,27,CY if i in (1,2)else WH,w=7.25)for i,t in enumerate(lines)]).arrange(DOWN,aligned_edge=LEFT,buff=.23).move_to([0,2.3,0]);self.show(g,self.note('65.025 combinaciones simétricas probadas en host.','No hay controlador IMU ni prueba en MCU.',y=-2.8));self.wait(2)
  self.change('Misma clase… no siempre','Puntuación sigmoide de este único ejemplo')
  for y,l,v,c in [(3.1,'FP32',.973323,CY),(1.5,'INT8',.972333,AM)]:
   r=Rectangle(width=6.6,height=.54,color=GRID,fill_color=GRID,fill_opacity=.4).move_to([0,y,0]);b=Rectangle(width=6.6*v,height=.50,color=c,fill_opacity=1).move_to([-3.3+3.3*v,y,0]);self.show(r,L(l+' · '+f'{v*100:.2f}'.replace('.',',')+' %',y+.58,28,c));self.play(GrowFromEdge(b,LEFT),run_time=.75);self.addgroup(b)
  self.show(F(r'x=(0.501,0.504)\to q_x=(50,50)',-.4,WH,.68),L('FP32 → Y    |    INT8 → X (empate)',-1.4,31,AM),self.note('Las puntuaciones no son tasa de acierto ni','probabilidades calibradas. Cerca del umbral cambia.','No se infiere velocidad ni consumo.',n=27));self.wait(2.3)
def res(a,b,c=MUT):
 a=np.array(a);b=np.array(b);v=b-a;u=v/np.linalg.norm(v);p=np.array([-u[1],u[0],0]);pts=[a,a+.15*v]+[a+v*(.17+i*.11)+p*.13*(-1)**i for i in range(7)]+[a+.88*v,b];return VMobject(color=c,stroke_width=3).set_points_as_corners(pts)
def grounded(p):
 x,y,_=p;return VGroup(Line([x,y,0],[x,y-.23,0],color=MUT),*[Line([x-w,y-d,0],[x+w,y-d,0],color=MUT,stroke_width=3)for w,d in[(.22,.23),(.15,.33),(.07,.43)]])
def incremental():
 g=VGroup();D=np.array([1.6,3.4,0]);S=np.array([1.6,.0,0]);G=np.array([-2.0,1.7,0]);g.add(Line(G,G+RIGHT*.85,color=CY,stroke_width=5),Line(D,D+LEFT*2.2,color=MUT),Line(S,S+LEFT*2.2,color=MUT),res(D,S,AM));ctr=np.array([-.6,1.7,0]);g.add(Line(D+LEFT*2.2,ctr+UP*.48,color=MUT),Line(ctr+DOWN*.48,S+LEFT*2.2,color=MUT),Polygon(ctr+UP*.48,ctr+RIGHT*.48,ctr+DOWN*.48,ctr+LEFT*.48,color=CY),arr(ctr+UP*.27,ctr+DOWN*.27,CY));g.add(T('G',25,CY).next_to(G,LEFT),T('D',25,WH).next_to(D,UP),T('S',25,WH).next_to(S,DOWN),T('gₘvgs',23,CY).next_to(ctr,LEFT,.1),T('r_d',23,AM).next_to([1.6,1.7,0],RIGHT,.15));return g
class EP047(Base):
 def construct(self):
  self.begin('EP047','¿Invertir, amplificar o seguir?','MOSFET · pequeña señal')
  a=axes([0,5,1],[-1.2,1.2,.5],6.5,1.8,3.0);b=a.copy().move_to([0,.3,0]);labs=VGroup(L('Entrada',4.18,26,MUT),L('Salida FC',1.48,26,MUT));self.add(a,b,labs);p=path(a,lambda x:.05*np.sin(x*2*np.pi/2.5),0,5,CY);q=path(b,lambda x:-np.sin(x*2*np.pi/2.5),0,5,AM);f0=F(r'A_v=-g_mR_D=-20',-2.3,AM,.72); self.add(p,q,f0);self.addgroup(a,b,p,q,labs,f0);phase=ValueTracker(0)
  pd=Dot(a.c2p(0,0),color=CY,radius=.08);qd=Dot(b.c2p(0,0),color=AM,radius=.08)
  pd.add_updater(lambda d:d.move_to(a.c2p(phase.get_value(),.05*np.sin(phase.get_value()*2*np.pi/2.5))));qd.add_updater(lambda d:d.move_to(b.c2p(phase.get_value(),-np.sin(phase.get_value()*2*np.pi/2.5))))
  self.add(pd,qd);self.play(phase.animate.set_value(5),run_time=1.6,rate_func=linear);pd.clear_updaters();qd.clear_updaters();self.addgroup(pd,qd);self.show(self.note('Modelo lineal alrededor del punto Q.','En saturación MOS, no saturación BJT.'));self.wait(1)
  self.change('Primero: polarizar en continua','NMOS · sat. con VDSQ ≥ VOV > 0')
  a=axes([0,1.5,.5],[0,3,.5],5.8,4.0,1.8);curve=path(a,lambda v:4*max(v-.7,0)**2,0,1.5);q=Dot(a.c2p(1.2,1),radius=.11,color=AM);tangent=Line(a.c2p(1.0,.2),a.c2p(1.4,1.8),color=AM,stroke_width=4);self.show(a,L('ID (mA) vs VGS (V)',4.3,26,MUT));self.play(Create(curve),GrowFromCenter(q),Create(tangent),run_time=1.2);self.addgroup(curve,q,tangent);self.show(F(r'V_{OV}=1.2-0.7=0.5\ \mathrm{V}',-.75,CY,.66),F(r'I_{DQ}=\frac{k}{2}V_{OV}^2=1\ \mathrm{mA}',-1.82,WH,.74),F(r'V_{DSQ}=10-(1\ \mathrm{mA})(5\ \mathrm{k\Omega})=5\ \mathrm{V}',-3.05,AM,.62),self.note('k=8 mA/V²; λ=0 en polarización.','VDSQ=5 V ≥ 0,5 V ⇒ saturación.',n=28));self.wait(1.8)
  self.change('Del punto Q al circuito de CA','Puerta aislada, cuerpo unido a fuente')
  pic=Image.open(Path(__file__).resolve().parent/'source_assets'/'CS016_02.png').convert('RGB').crop((80,285,1001,700))
  g=ImageMobject(np.array(pic)).set_width(7.0).move_to([0,1.7,0]);self.show(g,rt=.8);self.show(F(r'i_d=g_mv_{gs}+v_{ds}/r_d',-1.0,WH,.72),F(r'g_m=2I_{DQ}/V_{OV}=4\ \mathrm{mS}',-2.15,CY,.68),F(r'r_d\simeq1/(\lambda I_{DQ})=50\ \mathrm{k\Omega}',-3.25,AM,.66),self.note('Ejemplo incremental λ=0,02 V⁻¹; μ=gₘr_d=200.','Banda media; se omiten capacidades. i_g=0.',n=27));self.wait(1.8)
  for code,sub,formula,imp,amp,phase in [('Fuente común','G entrada · D salida · S a masa CA',r'A_v=-g_m(R_D\parallel R_L)=-20',r'Z_i\simeq R_G,\quad Z_o\simeq R_D',20,-1),('Puerta común','S entrada · D salida · G a masa CA',r'A_v=g_m(R_D\parallel R_L)=+20',r'Z_i\simeq1/g_m=250\ \Omega,\quad Z_o\simeq R_D',20,1),('Drenador común','G entrada · S salida · D a masa CA',r'A_v=\frac{g_mR_S^\prime}{1+g_mR_S^\prime}=0.8',r'Z_i\simeq R_G,\quad Z_o\simeq R_S\parallel(1/g_m)',.8,1)]:
   self.change(code,sub)
   plate={'Fuente común':3,'Puerta común':4,'Drenador común':5}[code]
   pic=Image.open(Path(__file__).resolve().parent/'source_assets'/f'CS016_{plate:02}.png').convert('RGB').crop((80,331,1002,704))
   sch=ImageMobject(np.array(pic)).set_width(7.0).move_to([0,2.4,0])
   self.show(sch,self.note('Localizá la terminal común a masa de CA.','Modelo simplificado: r_d → ∞.',y=-2.35));self.wait(1.25)
   self.change(code,sub);a=axes([0,4,1],[-1.1,1.1,.5],6.2,1.6,3.25);b=a.copy().move_to([0,.72,0]);gain=phase*amp;v=.04 if amp>1 else .85;lab=VGroup(T('vi',23,CY).next_to(a,UP,.12),T('vo',23,AM).next_to(b,UP,.12));p=path(a,lambda x:v*np.sin(np.pi*x),0,4,CY);q=path(b,lambda x:gain*v*np.sin(np.pi*x),0,4,AM);self.show(a,b,lab);self.play(Create(p),Create(q),run_time=1.2);self.addgroup(p,q);self.show(F(formula,-1.1,CY,.83),F(imp,-2.45,WH,.67),self.note('r_d → ∞; R_D=5 kΩ sin carga.' if amp>1 else 'r_d → ∞; R′_S=R_S∥R_L=1 kΩ.','A_i=A_v Z_i/R_L (carga resistiva, Z_i finita).','Para Z_o: retirar R_L y anular entrada.',n=26));self.wait(2.0)
  self.change('Regancho: equivalente Thévenin','Drenador a tierra de CA')
  self.show(F(r'V_{TH}=\frac{\mu}{\mu+1}v_{gd}',3.5,CY,.95),F(r'R_{TH}=\frac{r_d}{\mu+1}=r_d\parallel\frac{1}{g_m}',1.75,AM,.95),F(r'\mu=g_mr_d=200',.3,WH,.7),self.note('La fuente común invierte; puerta común no;','drenador común sigue con ganancia menor que uno.','El modelo vale alrededor de Q, no para gran señal.',y=-3.0,n=30));self.wait(2.7)
