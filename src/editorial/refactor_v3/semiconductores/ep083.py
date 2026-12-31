from semi_common import *
from decimal import Decimal
CD=[.33*193/1.35,13.5,8.1]
def bars(ylist,all3=True):
 g=VGroup();ds=[]
 for lab,val,col,y in zip(["DUV ArF · NA 1,35","EUV NXE · NA 0,33","EUV High-NA · NA 0,55"],CD,[A,C,BLUE],ylist):
  g.add(Lb(lab,-2.7,y+.48,30,M,5).align_to([-3.55,0,0],LEFT),Lb(f'{val:.2f}'.replace('.',',')+" nm",3.52,y+.48,34,col,2.0).align_to([3.52,0,0],RIGHT),rect(7.1,.58,0,y,D,BG,1,1.5))
  width=7.1*val/50;ds.append(rect(width,.55,-3.55+width/2,y,col,col,1,0))
 return g,ds
def duv(immersion=False):
 g=VGroup(Lb("Máscara",0,3.37,31,A),*[rect(w,.22,x,2.95,A,GATE) for x,w in [(-2.48,1.6),(0,.8),(2.48,1.6)]],Ellipse(width=5.3,height=.65,color=BLUE,fill_color="#274B6A",fill_opacity=1).move_to([0,1.04,0]),Lb("Óptica refractiva",0,1.06,29,W),
   rect(6.3,.27,0,-1.35,RESIST,RESIST),rect(6.3,.32,0,-1.64,SI,SI),rect(6.3,.43,0,-2.00,SUB,SUB),Lb("Fotoresist sobre oblea",0,-2.65,31,M))
 if immersion:g.add(rect(5.1,.46,0,-.92,BLUE,"#274B6A",.4,1),Lb("Agua",2.94,-.9,23,BLUE))
 rays=VGroup(*[Arrow([x,3.85,0],[x,1.41,0],color=A,buff=0,stroke_width=4) for x in [-1.4,1.4]],*[Arrow([x,.66,0],[x*.3,-1.21,0],color=A,buff=0,stroke_width=4) for x in [-1.4,1.4]])
 return g,rays
def euv():
 pts=np.array([[-3.2,2.8,0],[-.7,1.65,0],[2.35,2.49,0],[1.7,-.8,0],[-1.9,-1.65,0],[1.0,-2.8,0]])
 g=VGroup(Lb("Fuente",-2.9,3.28,28,A),Lb("Máscara reflectiva",-.65,.99,25,C),Lb("Espejos",1.9,3.2,27,C),rect(2.65,.25,1,-2.96,SUB,BLUE),Lb("Oblea",1,-3.35,26,W))
 for i in range(1,len(pts)-1):
  incoming=pts[i]-pts[i-1];incoming/=np.linalg.norm(incoming);out=pts[i+1]-pts[i];out/=np.linalg.norm(out)
  tangent=incoming+out;tangent/=np.linalg.norm(tangent)
  g.add(Line(pts[i]-.50*tangent,pts[i]+.50*tangent,color=C,stroke_width=8))
 rays=VGroup(*[Arrow(a,b,color=A,buff=.015,stroke_width=4,max_tip_length_to_length_ratio=.14) for a,b in zip(pts[:-1],pts[1:])])
 return g,rays
class EP083(Base):
 ep="EP083";section="SEMICONDUCTORES";sub="LITOGRAFÍA DUV Y EUV"
 def construct(self):
  self.start();g,ds=bars([2.0,.15,-1.7])
  self.cut(title("¿Cómo imprimís detalles nanométricos?","CD calculada · mismo k₁=0,33"),g,*ds,line("47,18 → 13,50 → 8,10 nm",-3.52,46,C),line("No son nombres de nodos.",-4.60,38,A),line("Rayleigh, no medición.",-5.63,31,M))
  self.play(*[Indicate(d,color=W,scale_factor=1) for d in ds],run_time=1.2);self.wait(3.6)
  g,r=duv();self.cut(title("Imprimí a escala nanométrica","La máscara transfiere un patrón óptico"),g)
  self.play(LaggedStart(*[GrowArrow(a) for a in r],lag_ratio=.25),run_time=2.2)
  self.play(FadeIn(line("Máscara → lentes → fotoresist",-3.75,39,C)),FadeIn(line("Después, se revela el material fotosensible.",-5.0,33,W)),run_time=.7);self.wait(3.4)
  self.cut(title("De la máscara al material","Resist positivo · corte esquemático"))
  for j,(label,y) in enumerate([("1. Exposición",3.0),("2. Revelado",.25),("3. Grabado y retiro",-2.50)]):
   base=rect(6.8,.43,0,y-.45,D,SUB);mat=rect(6.8,.30,0,y-.10,SI,SI);lab=Lb(label,-2.05,y+.88,32,M)
   cols=[(-2.8,1.2),(0,1.75),(2.8,1.2)]
   self.play(FadeIn(lab),FadeIn(base),run_time=.45)
   if j==0:
    self.play(FadeIn(mat),FadeIn(rect(6.8,.25,0,y+.18,RESIST,RESIST)),run_time=.5)
    self.play(*[GrowArrow(Arrow([x,y+.65,0],[x,y+.32,0],color=A,buff=0)) for x in [-1.56,1.56]],run_time=.55)
   elif j==1:self.play(FadeIn(mat),*[FadeIn(rect(w,.25,x,y+.18,RESIST,RESIST)) for x,w in cols],run_time=.65)
   else:self.play(*[FadeIn(rect(w,.30,x,y-.10,SI,SI)) for x,w in cols],run_time=.65)
  self.play(FadeIn(line("Las zonas expuestas se eliminan al revelar.",-4.54,34,C)),FadeIn(line("El material se graba en las aperturas.",-5.42,34,W)),run_time=.6);self.wait(2.1)
  g,r=duv(True);self.cut(title("DUV: ultravioleta profundo","Ejemplo ArF por transmisión"),g)
  self.play(LaggedStart(*[GrowArrow(a) for a in r],lag_ratio=.22),run_time=1.9)
  self.play(FadeIn(line("λ_ArF = 193 nm",-3.87,48,A)),FadeIn(line("Inmersión óptica: NA hasta 1,35",-4.93,37,C)),FadeIn(line("En los sistemas de ASML.",-5.83,31,M)),run_time=.7);self.wait(3.2)
  g,r=euv();self.cut(title("EUV: ultravioleta extremo","La óptica es reflectiva y trabaja en vacío"),g)
  self.play(LaggedStart(*[GrowArrow(a) for a in r],lag_ratio=.26),run_time=2.5)
  self.play(FadeIn(line("λ_EUV = 13,5 nm",-4.37,47,C)),FadeIn(line("NXE: NA 0,33 · High-NA: NA 0,55",-5.32,37,W)),FadeIn(line("Esquema de rayos, no diseño óptico real.",-6.18,29,M)),run_time=.65);self.wait(2.8)
  g,ds=bars([1.9,-.10]);self.cut(title("Resolución: criterio de Rayleigh","CD depende de λ, NA y el proceso"),g)
  self.play(LaggedStart(*[GrowFromEdge(b,LEFT) for b in ds],lag_ratio=.35),run_time=1.3)
  self.play(FadeIn(line("CD = k₁ λ / NA",-2.2,54,W)),FadeIn(line("k₁ = 0,33 · factor de proceso ilustrativo",-3.37,35,M)),run_time=.65)
  self.play(FadeIn(line("DUV ≈ 47,18 nm · EUV = 13,50 nm",-4.52,36,C)),FadeIn(line("CD no es una medición de nodo.",-5.65,32,A)),run_time=.65);self.wait(3)
  g,ds=bars([2.0,.15,-1.7]);self.cut(title("Mayor apertura, menor CD","A λ y k₁ constantes: más NA → menor CD"),g,ds[0],ds[1])
  self.play(GrowFromEdge(ds[2],LEFT),run_time=1.3)
  self.play(FadeIn(line("CD = 0,33 × 13,5 / 0,55 = 8,1 nm",-3.15,40,C)),FadeIn(line("ASML declara resolución nominal de 8 nm.",-4.4,32,M)),run_time=.7)
  self.play(FadeIn(line("Resolución de litografía ≠ nodo tecnológico.",-5.62,35,A)),run_time=.6);self.wait(3.5);self.close()
