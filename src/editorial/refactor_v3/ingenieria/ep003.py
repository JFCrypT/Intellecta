from common import *
from model import TL,YA,YB,DIST
class EP003(ThreeDScene):
 ep="EP003"
 def fixed(self,*m):
  for x in m:self.add_fixed_in_frame_mobjects(x)
 def start(self):
  self.set_camera_orientation(phi=67*DEGREES,theta=-55*DEGREES,zoom=.94)
  self.h=VGroup(line("INTELLECTA / SISTEMAS DINÁMICOS",7.45,26,C),line("EP003 · ATRACTOR DE LORENZ",7.0,30,M),Line([-4.05,6.65,0],[4.05,6.65,0],color=D,stroke_width=2))
  self.f=line("CONOCIMIENTO EN MOVIMIENTO",-7.43,22,M);self.fixed(self.h,self.f);self.boundaries=[]
 def cut(self,*m):
  self.boundaries.append(round(self.time,4))
  olds=[a for a in list(self.mobjects) if a is not self.h and a is not self.f]
  for o in olds:self.remove_fixed_in_frame_mobjects(o);self.remove(o)
  self.fixed(*m)
 def world(self):
  ax=ThreeDAxes(x_range=[-22,22,11],y_range=[-30,30,15],z_range=[0,50,10],x_length=5.6,y_length=5.6,z_length=5.7,axis_config={"color":M,"stroke_width":1.5,"include_tip":False});ax.move_to(ORIGIN)
  labs=VGroup(txt("x",29,M).move_to(ax.c2p(22,0,0)+RIGHT*.2),txt("y",29,M).move_to(ax.c2p(0,30,0)+UP*.2),txt("z",29,M).move_to(ax.c2p(0,0,50)+OUT*.2))
  p=lambda a:ax.c2p(*a);return ax,labs,p
 def traj(self,p,Y,col,limit=4001):
  # Decimate only display polyline. 4001 exact states retained in calculations.
  inds=np.unique(np.r_[np.arange(0,limit,4),limit-1])
  return VMobject(color=col,stroke_width=2.0).set_points_as_corners([p(Y[:,i]) for i in inds])
 def animatefixed(self,m,run=.5):
  self.fixed(m);self.play(FadeIn(m),run_time=run)
 def construct(self):
  self.start();ax,labs,p=self.world();a=self.traj(p,YA,C);b=self.traj(p,YB,A)
  self.cut(title("¿Un cambio de 0,000001 lo cambia todo?","Lorenz-63 · mismas ecuaciones, dos estados iniciales"),
           Lb("A: (1,1,1)",-2.45,-4.60,35,C),Lb("B: (1+10⁻⁶,1,1)",2.0,-4.60,35,A),
           line("Un sistema determinista puede ser caótico.",-5.56,36,W),line("Simulación del espacio de estados 3D.",-6.27,30,M))
  self.add(ax,a,b);self.add_fixed_orientation_mobjects(*labs);self.begin_ambient_camera_rotation(rate=.23);self.wait(3.7);self.stop_ambient_camera_rotation();self.wait(.8)
  self.cut(title("Tres ecuaciones acopladas","Lorenz, 1963 · sistema determinista"))
  for s,y,col in [("dx/dt = 10(y − x)",3.15,C),("dy/dt = x(28 − z) − y",1.70,W),("dz/dt = xy − (8/3)z",.25,A)]:self.animatefixed(line(s,y,52,col),.75)
  self.animatefixed(line("σ = 10    ·    ρ = 28    ·    β = 8/3",-1.46,44,W),.6);self.animatefixed(line("ẋ = F(x)   ·   estado inicial (1,1,1)",-3.02,38,C),.6);self.wait(3.6)
  self.set_camera_orientation(phi=67*DEGREES,theta=-55*DEGREES,zoom=.94)
  ax,labs,p=self.world();a=self.traj(p,YA,C)
  self.cut(title("El espacio de estados tiene 3 dimensiones","Cada punto es un estado x(t)"),line("x(t) = (x(t), y(t), z(t))",-4.60,41,C),line("Integración desde (1,1,1).",-5.58,36,W),line("40 s simulados · DOP853",-6.28,30,M))
  self.add(ax);self.add_fixed_orientation_mobjects(*labs);self.begin_ambient_camera_rotation(rate=.05);self.play(Create(a),run_time=4.8,rate_func=linear);self.stop_ambient_camera_rotation();self.wait(1.1)
  self.set_camera_orientation(phi=67*DEGREES,theta=-58*DEGREES,zoom=.94)
  ax,labs,p=self.world();u=ValueTracker(0)
  self.cut(title("Ahora, perturbá una coordenada","Las ecuaciones y el integrador no cambian"),Lb("A₀=(1,1,1)",-2.45,-4.58,35,C),Lb("B₀=(1+10⁻⁶,1,1)",2.0,-4.58,35,A),line("Ambos puntos evolucionan al mismo tiempo.",-5.56,35,W),line("0–40 s simulados · paso de datos 0,01 s",-6.26,30,M))
  self.add(ax);self.add_fixed_orientation_mobjects(*labs)
  a=self.traj(p,YA,C);b=self.traj(p,YB,A);a.set_stroke(opacity=.45);b.set_stroke(opacity=.45);self.add(a,b)
  idx=lambda:int(np.clip(u.get_value(),0,4000))
  aa=Dot(p(YA[:,0]),radius=.10,color=C);bb=Dot(p(YB[:,0]),radius=.10,color=A)
  aa.add_updater(lambda m:m.move_to(p(YA[:,idx()])));bb.add_updater(lambda m:m.move_to(p(YB[:,idx()])))
  connector=VMobject(color=W,stroke_width=3).set_points_as_corners([p(YA[:,0]),p(YB[:,0])])
  connector.add_updater(lambda m:m.set_points_as_corners([p(YA[:,idx()]),p(YB[:,idx()])]))
  self.add(connector,aa,bb);self.add_fixed_orientation_mobjects(aa,bb)
  self.play(u.animate.set_value(4000),run_time=7.0,rate_func=linear)
  aa.clear_updaters();bb.clear_updaters();connector.clear_updaters();self.wait(.8)
  g,p=graph((0,40),(-8,2),cy=.75,xt=[0,10,20,30,40],yt=[-8,-6,-4,-2,0,2],ylabel="log₁₀ d(t)")
  self.cut(title("¿Cuánto se separan?","Distancia euclídea de dos estados al mismo instante"),g,line("d(t) = ‖x(t) − x*(t)‖₂",-3.16,45,W),line("d(0) = 10⁻⁶",-4.12,40,C))
  path=curve(TL,np.log10(np.maximum(DIST,1e-8)),p,A,3);self.fixed(path);self.play(Create(path),run_time=3.0)
  self.animatefixed(line("Crecimiento irregular, no monótono.",-5.10,36,A),.6);self.animatefixed(line("No es un teorema para cada par de estados.",-6.04,31,M),.5);self.wait(3.3)
  self.cut(title("¿Caos significa azar?","No: las reglas siguen siendo deterministas"))
  for s,t,y,col in [("Ecuaciones","Deterministas",3.20,C),("Estado inicial","Incierto",1.18,A),("Trayectorias","Pueden separarse",-.84,C),("Horizonte","Predicción limitada por incertidumbre",-2.86,W)]:self.animatefixed(box(s,t,0,y,7.45,1.33,col),.63)
  self.animatefixed(line("Exigí plazos compatibles con la incertidumbre.",-5.25,34,A),.7);self.wait(3.6)
  self.boundaries.append(round(self.time,4));Path('EP003_boundaries.json').write_text(json.dumps(self.boundaries))
