from manim import *
import numpy as np
from models import *
config.frame_width=9;config.frame_height=16;config.background_color="#071A28"
BG="#071A28";C="#35E4DE";A="#FFC66D";FG="#F5F8FA";M="#9CB8C6";G="#9DEB75";P="#F687BE";E="#315568";PN="#102B3B"
def T(s,size=36,col=FG,w=7.85):
 o=Text(str(s),font="DejaVu Sans",font_size=size,color=col,line_spacing=.9)
 if o.width>w:o.scale_to_fit_width(w)
 return o
def title(a,b):return VGroup(T(a,49),T(b,44,C)).arrange(DOWN,buff=.1).move_to([0,6.2,0])
def textblock(lines,y=-4.5,size=35,col=FG):
 return VGroup(*[T(i,size,col) for i in lines]).arrange(DOWN,buff=.2).move_to([0,y,0])
def box(s,x,y,w=6.8,h=.82,col=C,size=35):
 r=RoundedRectangle(width=w,height=h,corner_radius=.15,stroke_width=2.5,stroke_color=col,fill_color=PN,fill_opacity=1).move_to([x,y,0])
 return VGroup(r,T(s,size,FG,w-.2).move_to(r))
def banner(ep):return VGroup(T("INTELLECTA",22,M).move_to([-2.9,7.38,0]),T(ep,22,M,w=3.10).move_to([2.6,7.38,0]))
def head(s,ep,a,b):h=title(a,b);s.add(banner(ep),h);return h
def swap(s,h,grp,a,b):
 nh=title(a,b);s.play(FadeOut(h),FadeOut(grp),run_time=.18);s.play(FadeIn(nh),run_time=.2);return nh
def labels(s,lines,y=-4.5,size=35,col=FG):
 b=textblock(lines,y,size,col);s.play(FadeIn(b,shift=UP*.16),run_time=.4);return b
def cards(s,strings,y=3.2,step=1.25):
 r=VGroup(*[box(x,0,y-i*step,7.7,.95,[C,A,G,P][i%4],35)for i,x in enumerate(strings)])
 s.play(LaggedStart(*[FadeIn(x,shift=UP*.2)for x in r],lag_ratio=.35),run_time=1.15);return r
def arrow(a,b,col=A):return Arrow(a,b,buff=.02,color=col,stroke_width=3,tip_length=.18)
def axes(s,xr,yr,xt,yt,center=(0,0.7),xl="",yl="",xlen=6.85,ylen=4.6):
 ax=Axes(x_range=xr,y_range=yr,x_length=xlen,y_length=ylen,tips=False,axis_config={"stroke_width":2,"color":M,"include_ticks":False}).move_to([*center,0]);r=VGroup(ax)
 for x in xt:r.add(Line(ax.c2p(x,yr[0]),ax.c2p(x,yr[1]),color=E,stroke_width=1),T(f'{x:g}',24,M).next_to(ax.c2p(x,yr[0]),DOWN,buff=.09))
 for y in yt:r.add(Line(ax.c2p(xr[0],y),ax.c2p(xr[1],y),color=E,stroke_width=1),T(f'{y:g}',24,M).next_to(ax.c2p(xr[0],y),LEFT,buff=.08))
 if xl:r.add(T(xl,27,M).next_to(ax.c2p((xr[0]+xr[1])/2,yr[0]),DOWN,buff=.48))
 if yl:r.add(T(yl,27,M).next_to(ax.c2p(xr[0],yr[1]),UP,buff=.17).shift(RIGHT*.45))
 s.add(r);return ax,r
def curve(ax,x,y,col=C,stroke=3):return VMobject(color=col,stroke_width=stroke).set_points_as_corners([ax.c2p(a,b)for a,b in zip(x,y)])
class EP018(ThreeDScene):
 def construct(self):
  self.set_camera_orientation(phi=65*DEGREES,theta=-50*DEGREES,zoom=1)
  h=title("¿Por qué una esfera","no es un toro?");self.add_fixed_in_frame_mobjects(banner("EP018 • TOPOLOGÍA"),h)
  def fixed(lines,y=-4.8,size=35,col=FG):
   b=textblock(lines,y,size,col);self.add_fixed_in_frame_mobjects(b);return b
  sph=Surface(lambda u,v:sphere(v,u),u_range=[.005,PI-.005],v_range=[0,TAU],resolution=(10,20),fill_color=C,fill_opacity=.16,stroke_color=E,stroke_width=.6)
  wires=VGroup(*[ParametricFunction(lambda v,ph=ph:sphere(v,ph),t_range=[0,TAU],color=C,stroke_width=1.5)for ph in np.linspace(.25,PI-.25,9)],*[ParametricFunction(lambda p,th=th:sphere(th,p),t_range=[0,PI],color=E,stroke_width=1.2)for th in np.linspace(0,TAU,12,endpoint=False)])
  th=ValueTracker(PI/2);loop=always_redraw(lambda:ParametricFunction(lambda u:sphere(u,th.get_value()),t_range=[0,TAU],color=A,stroke_width=5))
  self.add(sph,wires,loop);a=fixed(["S² ⊂ ℝ³: superficie de dimensión 2","Lazo sobre la superficie"],-4.75,35)
  self.begin_ambient_camera_rotation(rate=.15);self.play(th.animate.set_value(.022),run_time=2.5);self.stop_ambient_camera_rotation()
  ans=fixed(["El lazo se contrae a un punto.","Sin abandonar la esfera."],-6.18,35,G);self.wait(.9)
  self.play(FadeOut(VGroup(sph,wires,loop,a,ans,h)),run_time=.3)
  h=title("Pero en un toro","un lazo queda atrapado");self.add_fixed_in_frame_mobjects(h)
  self.move_camera(phi=58*DEGREES,theta=-55*DEGREES,run_time=.3)
  tor=Surface(lambda u,v:torus(u,v),u_range=[0,TAU],v_range=[0,TAU],resolution=(16,10),fill_color=C,fill_opacity=.24,stroke_color=E,stroke_width=.6)
  wr=VGroup(*[ParametricFunction(lambda u,z=z:torus(u,z),t_range=[0,TAU],color=C,stroke_width=1.5)for z in np.linspace(0,TAU,8,endpoint=False)],*[ParametricFunction(lambda v,z=z:torus(z,v),t_range=[0,TAU],color=E,stroke_width=1.2)for z in np.linspace(0,TAU,12,endpoint=False)])
  vt=ValueTracker(0);loop=always_redraw(lambda:ParametricFunction(lambda u:torus(u,vt.get_value()),t_range=[0,TAU],color=A,stroke_width=5))
  self.play(FadeIn(tor),Create(wr),run_time=.9);self.add(loop)
  ans=fixed(["T²: esta vuelta rodea el agujero.","Desplazarla no la contrae."],-4.75,35,A)
  self.begin_ambient_camera_rotation(rate=.16);self.play(vt.animate.set_value(PI),run_time=2.3);self.stop_ambient_camera_rotation()
  q=fixed(["S² y T²: analogías bidimensionales."],-6.2,32,M);self.wait(1)
  self.play(FadeOut(VGroup(tor,wr,loop,ans,q,h)),run_time=.3)
  h=title("El salto a dimensión 3","Teorema de Poincaré");self.add_fixed_in_frame_mobjects(h)
  cards_=VGroup(*[box(z,0,3.2-i*1.35,7.65,1,C if i<3 else G,35)for i,z in enumerate(["M: 3-variedad conexa","Cerrada: compacta y sin borde","Simplemente conexa: π₁(M)=0","M es homeomorfa a S³"])])
  for k in cards_:self.add_fixed_in_frame_mobjects(k);self.wait(.35)
  z=fixed(["S³ = {x ∈ ℝ⁴ : ‖x‖=1}","La esfera dibujada antes era S².","Esto NO es una demostración."],-3.9,36,A);self.wait(2.1)
  self.play(FadeOut(VGroup(h,cards_,z)),run_time=.35)
  h=title("¿Cómo se resolvió?","Flujo de Ricci");self.add_fixed_in_frame_mobjects(h)
  ca=VGroup(*[box(z,0,3.3-i*1.35,7.6,1,C if i!=2 else A,35)for i,z in enumerate(["Métrica riemanniana g","∂g/∂t = −2 Ric(g)","Control de singularidades","Perelman: geometrización"])])
  for k in ca:self.add_fixed_in_frame_mobjects(k);self.wait(.45)
  z=fixed(["1904: conjetura; 2002–2003: preprints","2010: reconocimiento Clay","La prueba no es la animación 3D."],-3.7,34,A);self.wait(2.5)
class EP031(Scene):
 def construct(self):
  h=head(self,"EP031 • FILTROS","¿Cómo separar tres señales","sin cambiar sus frecuencias?")
  ax,g=axes(self,[0,.1,.025],[-3,3,1],[0,.025,.05,.075,.1],[-2,0,2],xl="Tiempo (s)",yl="V")
  x=curve(ax,TIM,X,P,2);self.play(Create(x),run_time=.95)
  y=curve(ax,TIM,waveform(FILTERS['PBand']),C,3);self.play(Create(y),run_time=.9)
  a=labels(self,["20 Hz + 100 Hz + 500 Hz","Cian: banda útil alrededor de 100 Hz."],-4.6,36,A);self.wait(1)
  h=swap(self,h,VGroup(g,x,y,a),"Cada componente tiene","su frecuencia")
  ax,g=axes(self,[0,550,100],[0,1.25,.25],[0,100,300,500],[0,.5,1],xl="Frecuencia (Hz)",yl="V pico")
  r=VGroup()
  for f in F:
   l=Line(ax.c2p(f,0),ax.c2p(f,1),color=C,stroke_width=5);d=Dot(ax.c2p(f,1),color=A,radius=.11);n=T(f"{f:g}",28,A).next_to(d,UP,buff=.08)
   self.play(Create(l),GrowFromCenter(d),FadeIn(n),run_time=.42);r.add(l,d,n)
  a=labels(self,["x(t)=sin(40πt)+sin(200πt)+sin(1000πt)","H(s)=Vₒ(s)/Vᵢ(s); sₙ=s/ωc","ωc=2πfc; normalización sin unidad."],-4.7,34);self.wait(1.3)
  for key,hh,sub,formula,extra in [
   ('PB',"Pasa bajos","Sallen–Key, 2.º orden · 50 Hz","Hₙ=1/(1+a₁sₙ+b₁sₙ²)","a₁=ωc(R₁+R₂)C₁; b₁=ωc²R₁R₂C₁C₂"),
   ('PA',"Pasa altos","Sallen–Key, 2.º orden · 200 Hz","Hₙ=sₙ²/(sₙ²+a₁sₙ+b₁)","C₁=C₂=C; a₁=2/(ωcR₁C); b₁=1/(ωc²R₁R₂C²)")]:
   h=swap(self,h,VGroup(g,r,a),hh,sub)
   ax,g=axes(self,[0,.1,.025],[-3,3,1],[0,.025,.05,.075,.1],[-2,0,2],xl="Tiempo (s)",yl="V",center=(0,1.1))
   xx=curve(ax,TIM,X,P,2);yy=curve(ax,TIM,waveform(FILTERS[key]),C,3)
   self.add(xx);self.play(Create(yy),run_time=1.06);r=VGroup(xx,yy)
   a=labels(self,[formula,extra,"Butterworth: a₁=√2; b₁=1; ganancia ideal 1.","|H| a 20,100,500 Hz: "+" / ".join(f'{v:.3f}'for v in abs(FILTERS[key]))],-4.55,32);self.wait(1.55)
  for key,hh,sub,form in [('PBand','Pasa banda: cascada','PA 50 Hz × PB 200 Hz','H = H_PA,50 · H_PB,200'),('RB','Rechaza banda: paralelo','PB 50 Hz + PA 200 Hz','H = H_PB,50 + H_PA,200 (complejas)')]:
   h=swap(self,h,VGroup(g,r,a),hh,sub);r=VGroup()
   if key=='PBand':
    b1=box("PA 50 Hz",-1.65,3.6,2.6,.9,C,34);b2=box("PB 200 Hz",1.65,3.6,2.6,.9,C,34)
    ar=[arrow([-4,3.6,0],b1[0].get_left()),arrow(b1[0].get_right(),b2[0].get_left()),arrow(b2[0].get_right(),[4,3.6,0])]
    r.add(b1,b2,*ar);self.play(FadeIn(b1),FadeIn(b2),*[GrowArrow(z)for z in ar],run_time=.65)
   else:
    b1=box("PB 50 Hz",-.3,4.05,2.7,.72,C,32);b2=box("PA 200 Hz",-.3,2.95,2.7,.72,C,32);summ=VGroup(Circle(.29,color=A).move_to([2.5,3.5,0]),T("+",29,A).move_to([2.5,3.5,0]))
    lines=VGroup(*[Line(p,q,color=A,stroke_width=2.5)for p,q in [([-3.9,3.5,0],[-2.4,3.5,0]),([-2.4,2.95,0],[-2.4,4.05,0]),([-2.4,4.05,0],b1[0].get_left()),([-2.4,2.95,0],b2[0].get_left()),(b1[0].get_right(),[1.65,4.05,0]),(b2[0].get_right(),[1.65,2.95,0]),([1.65,2.95,0],[1.65,4.05,0]),([1.65,3.5,0],summ.get_left())]],arrow(summ.get_right(),[4,3.5,0]))
    r.add(b1,b2,summ,lines);self.play(FadeIn(b1),FadeIn(b2),FadeIn(summ),Create(lines),run_time=.8)
   ax,g=axes(self,[0,.1,.025],[-3,3,1],[0,.025,.05,.075,.1],[-2,0,2],center=(0,-.1),xl="Tiempo (s)",yl="V",ylen=3.8)
   xx=curve(ax,TIM,X,P,2);yy=curve(ax,TIM,waveform(FILTERS[key]),C,3);self.add(xx);self.play(Create(yy),run_time=1);r.add(xx,yy)
   a=labels(self,[form,"|H| (20,100,500 Hz): "+" / ".join(f'{v:.3f}'for v in abs(FILTERS[key])),"Rosa: entrada · cian: salida"],-4.7,34);self.wait(1.8)
  h=swap(self,h,VGroup(g,r,a),"De orden 2 a orden 8","Chebyshev · 3 dB")
  rs=VGroup()
  for i,(lab,(aa,bb))in enumerate(zip(["PA 3 kHz · célula 1","PA 3 kHz · célula 2","PB 10 kHz · célula 1","PB 10 kHz · célula 2"],CHEB*2)):
   y=3.65-i*1.38;c=box(lab,0,y,7.5,.77,C,35);z=T(f"a₁={aa:.4f} · b₁={bb:.4f}" if i%2==0 else f"a₂={aa:.4f} · b₂={bb:.4f}",30,A).next_to(c,DOWN,buff=.08)
   self.play(FadeIn(c),FadeIn(z),run_time=.5);rs.add(c,z)
   if i<3:
    ar=arrow([0,y-.76,0],[0,y-1.0,0]);self.play(GrowArrow(ar),run_time=.2);rs.add(ar)
  labels(self,["Cascada: orden 4 + orden 4 → orden 8","Cada rama usa su propio sₙ=s/ωc.","Cortes nominales a media potencia relativa a DC","del prototipo PB; rizado 3 dB."],-4.7,31);self.wait(2.6)
class EP034(Scene):
 def construct(self):
  h=head(self,"EP034 • CONTROL","¿Cómo cambia un signo","la estabilidad del sistema?")
  ax,g=axes(self,[0,1,.25],[0,10,2],[0,.5,1],[0,2,4,6,8,10],center=(0,1.0),xl="Tiempo (s)",yl="C(t)")
  ts=np.linspace(0,1,401);neg=6/7*(1-np.exp(-7*ts));pos=6/5*(np.exp(5*ts)-1);tp=ts[pos<=10];yp=pos[pos<=10]
  n=curve(ax,ts,neg,C,4);p=curve(ax,tp,yp,P,4);self.play(Create(n),Create(p),run_time=1.25)
  a=labels(self,["Mismo G(s)=6/(s+1) y H(s)=1.","Cian: lazo negativo. Rosa: positivo."],-4.5,36,A);self.wait(1.1)
  h=swap(self,h,VGroup(g,n,p,a),"M(s) relaciona","entrada con salida")
  b=box("M(s)",0,2.0,3.4,1.15,C,43);ar1=arrow([-3.95,2,0],b[0].get_left());ar2=arrow(b[0].get_right(),[3.95,2,0]);r=VGroup(b,ar1,ar2,T("R(s)",31,A).move_to([-3.5,2.55,0]),T("C(s)",31,A).move_to([3.5,2.55,0]));self.play(FadeIn(b),GrowArrow(ar1),GrowArrow(ar2),run_time=.7);self.add(r[-2],r[-1])
  a=labels(self,["M(s)=C(s)/R(s)","Sistema LTI, condiciones iniciales nulas."],-2.5,39);self.wait(1)
  h=swap(self,h,VGroup(r,a),"Dos bloques en cascada","multiplican sus transferencias")
  b1=box("G₁=2/(s+1)",-1.7,2.6,2.8,1,C,34);b2=box("G₂=3",1.7,2.6,2.8,1,C,34)
  r=VGroup(b1,b2,arrow([-4,2.6,0],b1[0].get_left()),arrow(b1[0].get_right(),b2[0].get_left()),arrow(b2[0].get_right(),[4,2.6,0]))
  self.play(FadeIn(b1),FadeIn(b2),*[GrowArrow(z)for z in r[2:]],run_time=.8)
  bb=box("G₁G₂=6/(s+1)",0,.1,5.5,1.1,A,40);ar=arrow([0,1.95,0],bb[0].get_top());self.play(GrowArrow(ar),FadeIn(bb),run_time=.7);r.add(bb,ar)
  a=labels(self,["C(s)/R(s) no cambia."],-3.25,39);self.wait(1.2)
  h=swap(self,h,VGroup(r,a),"Realimentación negativa","restar el retorno")
  def feedback(sign):
   sm=VGroup(Circle(.36,color=A,stroke_width=3).move_to([-2.55,2.2,0]),T("Σ",30,A).move_to([-2.55,2.2,0]))
   b=box("G=6/(s+1)",.6,2.2,3.05,1,C,35);hb=box("H=1",.6,-.1,2.7,.85,C,34)
   rt=VGroup(arrow([-4,2.2,0],sm.get_left()),arrow(sm.get_right(),b[0].get_left()),arrow(b[0].get_right(),[4,2.2,0]),Line([3.25,2.2,0],[3.25,-.1,0],color=A,stroke_width=3),arrow([3.25,-.1,0],hb[0].get_right()),Line(hb[0].get_left(),[-2.55,-.1,0],color=A,stroke_width=3),arrow([-2.55,-.1,0],sm.get_bottom()))
   labels_=VGroup(T("R",29,A).move_to([-3.65,2.75,0]),T("E",29,A).move_to([-1.72,2.75,0]),T("C",29,A).move_to([3.65,2.75,0]),T("+",26,A).move_to([-2.98,2.55,0]),T(sign,29,A).move_to([-2.09,1.7,0]),Dot([3.25,2.2,0],radius=.07,color=A))
   self.play(FadeIn(sm),FadeIn(b),FadeIn(hb),Create(rt),FadeIn(labels_),run_time=1);return VGroup(sm,b,hb,rt,labels_)
  r=feedback("−")
  a=labels(self,["E=R−HC; C=GE","M=G/(1+GH)","M=6/(s+7); polo −7"],-4.05,40,A);self.wait(1.6)
  h=swap(self,h,VGroup(r,a),"Dos modelos equivalentes","misma respuesta al escalón")
  ax,g=axes(self,[0,3,.5],[0,1,.2],[0,1,2,3],[0,.2,.4,.6,.8,1],xl="Tiempo (s)",yl="C(t)")
  ts=np.linspace(0,3,401);ys=6/7*(1-np.exp(-7*ts));from scipy.integrate import solve_ivp
  num=solve_ivp(lambda t,c:[6-7*c[0]],[0,3],[0],t_eval=ts,rtol=1e-10,atol=1e-12).y[0]
  p1=curve(ax,ts,num,C,5);p2=curve(ax,ts,ys,A,2);self.play(Create(p1),Create(p2),run_time=1.25)
  a=labels(self,["C(t)=6/7·(1−e⁻⁷ᵗ)","Cian: ODE original · ámbar: equivalente"],-4.7,37);self.wait(1.5)
  h=swap(self,h,VGroup(g,p1,p2,a),"Realimentación positiva","sumar el retorno")
  r=feedback("+")
  labels(self,["E=R+HC; C=GE","M=G/(1−GH)","M=6/(s−5); polo +5: inestable."],-4.05,40,A);self.wait(2.15)
