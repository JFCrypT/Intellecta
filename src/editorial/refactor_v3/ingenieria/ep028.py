from common import *
def tank(x,y,width=2.8,height=3.1):
 a=np.array([x,y,0]);b=RoundedRectangle(width=width,height=height,corner_radius=.17,color=M,stroke_width=4).move_to(a);top=y+height/2;bottom=y-height/2
 pipe=VGroup(Line([x-.65,top,0],[x-.65,top+.65,0],color=M,stroke_width=8),Line([x-.65,top+.65,0],[x-width/2-.45,top+.65,0],color=M,stroke_width=8))
 high=DashedLine([x-width/2+.12,top-.65,0],[x+width/2-.12,top-.65,0],color=A,stroke_width=3)
 return VGroup(b,pipe,high,Lb("Límite alto",x,top-.32,24,A)),bottom,top
def liquid(x,b,frac,w=2.5,h=2.86,col=C):return Rectangle(width=w,height=max(.02,frac*h),fill_color=col,fill_opacity=.38,stroke_width=0).move_to([x,b+.11,0],aligned_edge=DOWN)
class EP028(Base):
 ep="EP028";sub="SAFETY Y SECURITY EN AUTOMATIZACIÓN"
 def construct(self):
  self.start();ta,b,top=tank(0,.95,3.0,3.7)
  self.cut(title("¿Es lo mismo Safety que Security?","Un tanque. Dos problemas diferentes."),ta,liquid(0,b,.68,2.7,3.45),Lb("SAFETY",-2.55,3.9,35,C),Lb("SECURITY",2.55,3.9,35,A),line("Reducir riesgo de daño físico a nivel tolerable",-2.35,36,C),line("Proteger sistemas de amenazas",-3.38,41,A),line("Complementarias, no equivalentes.",-5.65,36,W))
  alert=Circle(radius=.22,color=A).move_to([1.56,top-.65,0]);self.play(Create(alert),run_time=.6);self.play(Indicate(alert),run_time=.7);self.wait(3.5)
  ta,b,top=tank(-.2,.55,4.25,4.45);u=ValueTracker(.30);l=always_redraw(lambda:liquid(-.2,b,u.get_value(),3.97,4.15))
  self.cut(title("Safety: seguridad funcional","Ejemplo conceptual de protección por nivel alto"),ta);self.add(l,ta)
  self.play(u.animate.set_value(.90),run_time=2.8,rate_func=linear)
  self.play(FadeIn(line("Nivel alto: función de protección prevista",-2.62,36,A)),run_time=.55)
  self.play(FadeIn(line("Reducir el riesgo de desborde",-3.73,44,C)),run_time=.55)
  self.play(FadeIn(line("La protección debe operar correctamente.",-5.1,33,W)),FadeIn(line("No es un diseño de seguridad certificado.",-6.0,32,M)),run_time=.55);self.wait(2.8);self.remove(l)
  self.cut(title("Security: proteger OT","Confidencialidad, integridad y disponibilidad"))
  for group in [box("C · Confidencialidad","Acceso autorizado",0,3.08,7.55,1.35,C),box("I · Integridad","Dato correcto y protegido",0,.78,7.55,1.35,A),box("D · Disponibilidad","Servicio disponible",0,-1.52,7.55,1.35,C)]:self.play(FadeIn(group),run_time=.7)
  self.play(FadeIn(line("Proteger información y sistemas.",-3.45,42,W)),FadeIn(line("Evitar que amenazas afecten sus funciones.",-4.78,33,M)),run_time=.6);self.wait(3.4)
  self.cut(title("¿Por qué se necesitan ambas?","El dato medido influye en la acción física"))
  gs=[box("Medición","Dato de nivel",0,3.0,7.55,1.35,C),box("Decisión","Control",0,.8,7.55,1.35,A),box("Proceso","Efecto físico",0,-1.40,7.55,1.35,C)]
  self.play(FadeIn(gs[0]),run_time=.5)
  for aa,bb in zip(gs[:-1],gs[1:]):self.play(GrowArrow(Arrow(aa[0].get_bottom(),bb[0].get_top(),color=M,buff=.1)),FadeIn(bb),run_time=.7)
  self.play(FadeIn(line("Una medición errónea puede causar",-3.55,37,A)),FadeIn(line("una acción de control inadecuada.",-4.38,37,W)),run_time=.65)
  self.play(FadeIn(line("Safety y Security tienen que coordinarse.",-5.92,34,C)),run_time=.5);self.wait(3.5)
  b1=box("Safety","Análisis de peligros",-2.03,2.52,3.8,1.7,C);b2=box("Security","Amenazas y vulnerabilidad",2.03,2.52,3.8,1.7,A);b3=box("Validación","Coordinada · verificar funciones",0,-.20,7.55,1.6,W)
  self.cut(title("Protecciones complementarias","Cada control debe cumplir su propio propósito"),b1,b2)
  self.play(GrowArrow(Arrow(b1[0].get_bottom(),b3[0].get_top()+LEFT*1.9,color=C,buff=.1)),GrowArrow(Arrow(b2[0].get_bottom(),b3[0].get_top()+RIGHT*1.9,color=A,buff=.1)),FadeIn(b3),run_time=1.2)
  self.play(FadeIn(line("Una protección digital no sustituye",-2.48,39,A)),FadeIn(line("la función de seguridad.",-3.30,42,W)),run_time=.6);self.wait(4)
  ta,b,top=tank(0,1.4,2.9,2.9);self.cut(title("Gestionar el riesgo conjuntamente","Identificar · diseñar · verificar"),ta,liquid(0,b,.56,2.65,2.65))
  self.play(FadeIn(Lb("Nivel",-2.64,1.2,33,C)),FadeIn(Lb("Dato íntegro",2.76,1.2,31,A)),run_time=.6)
  self.play(FadeIn(line("Verificá la protección de nivel.",-1.72,40,C)),FadeIn(line("Verificá la integridad del dato.",-2.67,40,A)),run_time=.65)
  self.play(FadeIn(line("Operación segura, confiable y protegida.",-4.35,37,W)),FadeIn(line("Sin afirmar una solución certificada.",-5.65,31,M)),run_time=.65);self.wait(4.1);self.close()
