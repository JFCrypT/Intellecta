from semi_common import *
BAD={9,14,23,35,41,58,62,76,82,96}
def wafer():
 disk=VGroup(Circle(radius=2.72,stroke_color=C,stroke_width=2.5,fill_color=SUB,fill_opacity=.12).shift(OUT*.08),Circle(radius=2.72,stroke_color=BLUE,stroke_width=1.5,fill_opacity=0).shift(IN*.10),*[Line([2.72*np.cos(t),2.72*np.sin(t),-.10],[2.72*np.cos(t),2.72*np.sin(t),.08],stroke_color=C,stroke_width=1.5) for t in np.linspace(0,2*PI,16,endpoint=False)])
 cells=VGroup()
 for i,x in enumerate(np.arange(-2.25,2.26,.6)):
  for j,y in enumerate(np.arange(-2.25,2.26,.6)):
   if np.hypot(abs(x)+.28,abs(y)+.28)<2.72:cells.add(prism(.53,.53,.035,x,y,.12,SI if (i+j)%2 else "#0E414E"))
 return VGroup(disk,cells)
def chip_layers():
 # exploded schematic: blue traces + amber conducting vias; no actual fabrication dimensions
 substrate=prism(5.0,3.4,.30,0,0,-1.45,SUB)
 levels=VGroup(); vias=VGroup(); dielectric=VGroup()
 for j,z in enumerate([-1.00,.05,1.10]):
  dielectric.add(prism(4.9,3.2,.18,0,0,z-.13,"#284754",.4))
  for x in [-1.15,1.15]:levels.add(prism(1.95,.65,.18,x,(j%2-.5)*.6,z,METAL))
 for z in [-.475,.575]:
  for x in [-1.15,1.15]:vias.add(prism(.19,.19,.88,x,0,z,GATE))
 return substrate,levels,vias,dielectric
class EP082(FixedBase):
 ep="EP082";sub="DEL SILICIO AL MICROCHIP"
 def construct(self):
  self.start();self.cut(title("¿Cómo nace un microchip?","De una oblea a dispositivos interconectados"),line("Oblea de silicio · representación esquemática",-4.40,35,M),line("Modificar conducción → patrón → conexión",-5.43,34,C),line("Fabricación por muchas capas.",-6.25,32,W))
  wa=wafer();self.add(wa);self.begin_ambient_camera_rotation(rate=.19);self.wait(4.2);self.stop_ambient_camera_rotation()
  # Drift: field right, electrons left, holes right
  panels=VGroup(rect(7,1.5,0,2.05,D,"#103340"),rect(7,1.5,0,-.60,D,"#103340"))
  electron=VGroup(*[VGroup(Dot([x,2.05,0],radius=.17,color=C),Lb("−",x,2.05,24,BG)) for x in [-2,-1,0,1,2]])
  holes=VGroup(*[VGroup(Circle(radius=.17,color=A,stroke_width=3).move_to([x,-.60,0]),Lb("+",x,-.60,24,A)) for x in [-2,-1,0,1,2]])
  field=Arrow([-2.8,3.75,0],[2.8,3.75,0],buff=0,color=W)
  self.cut(title("¿Por qué se usa silicio?","Su conducción eléctrica puede modificarse"),panels,field,line("Campo E →",4.13,35,M),line("Electrones libres",2.98,34,C),line("Huecos",.29,34,A),electron,holes)
  self.play(electron.animate.shift(LEFT*.75),holes.animate.shift(RIGHT*.75),run_time=1.7)
  self.show(line("σ = q(n μ_n + p μ_p)",-2.9,48,W),run=.6);self.show(line("Derivas opuestas; corriente convencional alineada.",-4.2,34,C),line("n,p: densidades · μ: movilidades",-5.36,32,M),run=.6);self.wait(3.3)
  p1=rect(3.65,3.6,-2.02,1.4,D,"#103340");p2=rect(3.65,3.6,2.02,1.4,D,"#103340")
  self.cut(title("Dopaje: tipos n y p","Impurezas donadoras o aceptoras"),p1,p2,Lb("Tipo n",-2.02,3.6,35,C),Lb("Tipo p",2.02,3.6,35,A))
  for x,ion,mob,col in [(-2.02,"P⁺","e⁻",C),(2.02,"B⁻","h⁺",A)]:
   cir=Circle(radius=.46,color=col).move_to([x,2,0]);self.show(cir,Lb(ion,x,2,32,col),run=.4)
   self.show(Arrow([x,1.45,0],[x,.62,0],buff=.05,color=col),Lb(mob,x,.12,43,col),run=.6)
  self.show(line("n > p (tipo n)      p > n (tipo p)",-2.62,42,W),line("Fósforo donador · boro aceptor",-3.77,36,C),line("Iones fijos compensan los portadores.",-4.83,34,M),line("El material no queda globalmente cargado.",-5.92,33,A),run=.7);self.wait(3.2)
  self.set_camera_orientation(phi=48*DEGREES,theta=-55*DEGREES,zoom=.94)
  wa=wafer()
  self.cut(title("Del cristal a la oblea","Silicio monocristalino típico en CMOS"),line("Ø 300 mm",-3.92,45,A),line("A = π(150 mm)² ≈ 70.686 mm²",-4.93,39,W),line("Área circular ideal; área útil real menor.",-6.03,32,M))
  self.add(wa);self.begin_ambient_camera_rotation(rate=.15);self.wait(5.2);self.stop_ambient_camera_rotation()
  self.cut(title("Construí patrones por capas","Cada capa puede requerir varias operaciones"))
  steps=[box("Deposición","Película de material",0,3.08,7.55,1.28,C),box("Litografía","Transferir patrón",0,1.23,7.55,1.28,A),box("Grabado / implantación","Modificar material",0,-.62,7.55,1.28,C),box("Repetición y medición","Varias máscaras y operaciones",0,-2.47,7.55,1.28,A)]
  self.show(steps[0],run=.45)
  for a,b in zip(steps[:-1],steps[1:]):self.show(Arrow(a[0].get_bottom(),b[0].get_top(),color=M,buff=.08),b,run=.55)
  self.show(line("Esquema simplificado: no es una receta de fabricación.",-5.2,33,M),run=.6);self.wait(3.4)
  self.set_camera_orientation(phi=60*DEGREES,theta=-50*DEGREES,zoom=.94)
  ss,ml,via,die=chip_layers()
  self.cut(title("Conectá los transistores","Interconexiones BEOL · esquema 3D"),line("Metal azul · vías ámbar · dieléctrico entre niveles",-4.56,32,M),line("Las vías conectan verticalmente las capas.",-5.63,34,W))
  self.add(ss);self.play(FadeIn(die),run_time=.7);self.play(LaggedStart(*[FadeIn(v) for v in ml],lag_ratio=.14),run_time=1.3);self.play(LaggedStart(*[FadeIn(v) for v in via],lag_ratio=.2),run_time=.85)
  self.begin_ambient_camera_rotation(rate=.15);self.wait(2.9);self.stop_ambient_camera_rotation()
  self.cut(title("De la oblea al encapsulado","100 dies evaluados · ejemplo hipotético"))
  cells=VGroup(*[rect(.45,.31,(j%10-4.5)*.51,3.1-(j//10)*.37,D,"#CD8656" if j in BAD else "#129D90",1,.6) for j in range(100)])
  self.fixed(cells);self.play(LaggedStart(*[FadeIn(c) for c in cells],lag_ratio=.015),run_time=1.6)
  self.show(line("90 válidos de 100 = 90 %",-1.23,44,A),line("Y = (N_buenos / N_evaluados) × 100 %",-2.20,37,W),run=.6)
  self.show(box("Encapsulado","Separación, montaje y prueba final",0,-3.85,7.55,1.3,C),line("Rendimiento de evaluación, no de toda fábrica.",-5.62,32,M),run=.65);self.wait(3.4);self.close()
