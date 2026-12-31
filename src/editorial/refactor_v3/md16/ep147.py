from logic_common import *
class EP147(Logic):
 ep='EP147';sub='MAPAS DE KARNAUGH'
 def outline(self,cs,group,col=A,buff=.05):
  m=groupbox(cs,group,col,buff);self.play(Create(m),run_time=.65);return m
 def mainmap(self):
  g,cs=kmap(self,cy=.25)
  c=[(1,2),(1,3),(2,2),(2,3)];ab=[(2,3),(2,4)]
  self.outline(cs,c,A,.09);self.add(line('4 celdas: A y B cambian → queda C',-2.57,32,A))
  self.wait(.75);self.outline(cs,ab,G,.02)
  self.add(line('2 celdas: C cambia → queda AB',-3.5,32,G))
  self.add(line('f = C + AB',-4.7,55,C),line('Cubre todos los 1 sin incluir ceros.',-5.7,31,M));self.wait(2.7)
 def wrapmap(self,ones,ri=1):
  g,cs=kmap(self,ones,cy=.25)
  m1=self.outline(cs,[(ri,1)],A,.06);m2=self.outline(cs,[(ri,4)],A,.06)
  p1=m1.get_left();p2=m2.get_right()
  # Two outward arrows and bottom connection depict the cyclic adjacency.
  # The separate border cells remain separate and the intervening zeros are not enclosed.
  left=Arrow(p1,p1+LEFT*.30,buff=0,color=A,stroke_width=4,max_tip_length_to_length_ratio=.35)
  right=Arrow(p2,p2+RIGHT*.30,buff=0,color=A,stroke_width=4,max_tip_length_to_length_ratio=.35)
  self.play(GrowArrow(left),GrowArrow(right),run_time=.48)
  return g,cs
 def construct(self):
  self.start()
  self.cut(title('¿Cómo reducir una función','con solo mirar sus unos?'),line('f = Σm(1,3,5,6,7)',3.90,43,C))
  self.mainmap()
  self.cut(title('Orden Gray: el truco','Dos filas A; cuatro columnas BC'),line('00 → 01 → 11 → 10',3.85,44,A))
  g,cs=kmap(self,cy=.25)
  for j in range(1,4):
   self.play(cs[0,j][0].animate.set_fill(A,.30),cs[0,j+1][0].animate.set_fill(A,.30),run_time=.38)
   self.play(cs[0,j][0].animate.set_fill(D,.20),cs[0,j+1][0].animate.set_fill(D,.20),run_time=.25)
  self.add(line('Una sola variable cambia entre vecinos.',-3.0,34,C),line('Primera y última columna también son vecinas.',-4.0,29,A),line('Cada celda representa un minitérmino.',-5.05,30,M));self.wait(2.25)
  self.cut(title('Agrupá en potencias de dos','En SOP solo se agrupan unos'),line('1, 2, 4, 8, … celdas',3.8,49,C))
  self.mainmap()
  self.cut(title('Regancho: ¿y los bordes?','Otro ejemplo: solo m₀ y m₂'),line('BC = 00 y 10',3.9,43,A))
  self.wrapmap({0,2})
  self.add(line('Difieren únicamente en B',-2.85,36,C),line('m₀ + m₂ = ¬A¬C',-4.0,50,A),line('A=0 y C=0 permanecen constantes.',-5.2,30,M));self.wait(2.8)
  self.cut(title('Otro mapa de tres variables','Caso del material de clase'),line('f = Σm(3,4,6,7)',3.9,44,C))
  g,cs=kmap(self,{3,4,6,7},cy=.25)
  self.outline(cs,[(1,3),(2,3)],A,.08);self.add(line('m₃ + m₇ → BC',-2.6,33,A));self.wait(.55)
  self.outline(cs,[(2,3),(2,4)],G,.01);self.add(line('m₆ + m₇ → AB',-3.35,33,G));self.wait(.55)
  self.outline(cs,[(2,1)],'#88BCD8',.03);self.outline(cs,[(2,4)],'#88BCD8',.03)
  self.add(line('m₄ + m₆ → A¬C (envoltura)',-4.15,33,'#88BCD8'),line('f = BC + AB + A¬C',-5.25,46,C));self.wait(2.5)
  self.cut(title('Verificá antes de construir','Volvemos al ejemplo inicial'),line('Σm(1,3,5,6,7) = AB+C',3.8,45,C))
  rows=[['ABC','Mapa','AB+C']]+[[f'{a}{b}{c}',f(a,b,c),f(a,b,c)]for a,b,c in BITS]
  g,cs=table_grid(rows,[2.1,1.9,2.9],cy=-.15,rh=.66);self.play(FadeIn(g),run_time=.5)
  for i in range(1,9):self.play(cs[i,2][0].animate.set_fill(G,.25),cs[i,2][1].animate.set_color(G),run_time=.15)
  self.add(line('Cinco unos, tres ceros: coincidencia 8/8.',-3.75,32,G),line('POS: agrupar ceros, no unos.',-4.65,34,A),line('Menos términos no garantiza menor retardo físico.',-5.55,29,M));self.wait(3.1);self.close()
