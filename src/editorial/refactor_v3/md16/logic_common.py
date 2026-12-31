from common import *
from itertools import product
BITS=list(product((0,1),repeat=3));GRAY=['00','01','11','10'];ONES={1,3,5,6,7};ZEROS={0,2,4}
def f(a,b,c):return (a&b)|c
def term(bits,kind='min'):
 return ''.join(k if bit else '¬'+k for bit,k in zip(bits,'ABC')) if kind=='min' else ' + '.join('¬'+k if bit else k for bit,k in zip(bits,'ABC'))
class Logic(Base):section='MATEMÁTICA DISCRETA'
def table_grid(rows,widths,cy=-.15,rh=.68):
 n=len(rows);total=sum(widths);y0=cy+n*rh/2;g=VGroup();cells={}
 for i,row in enumerate(rows):
  xx=-total/2
  for j,(v,w) in enumerate(zip(row,widths)):
   x=xx+w/2;y=y0-(i+.5)*rh;xx+=w
   rr=Rectangle(width=w,height=rh,stroke_color=D,stroke_width=2,fill_color=D,fill_opacity=.24 if i==0 else .08).move_to([x,y,0])
   m=Lb(str(v),x,y,30 if i==0 else 29,C if i==0 else W,maxw=w-.2)
   cells[i,j]=VGroup(rr,m);g.add(cells[i,j])
 return g,cells
def showtable(s,kind=None,cy=-.1):
 rows=[['ABC','f','Término']]+[[f'{a}{b}{c}',f(a,b,c),term((a,b,c),kind) if kind and f(a,b,c)==(kind=='min') else '—'] for a,b,c in BITS]
 g,cells=table_grid(rows,[1.55,1.1,4.6],cy=cy,rh=.66)
 s.play(FadeIn(g),run_time=.55)
 for i in range(1,9):
  if kind and rows[i][-1]!='—':
   s.play(cells[i,1][0].animate.set_fill(A,.24),cells[i,2][0].animate.set_fill(A,.17),cells[i,2][1].animate.set_color(A),run_time=.27)
 return g,cells
def kmap(s,ones=ONES,cy=.25):
 rows=[['A / BC']+GRAY]+[[str(a)]+[str(int(4*a+int(bc,2) in ones)) for bc in GRAY] for a in [0,1]]
 g,cells=table_grid(rows,[1.5]+[1.55]*4,cy=cy,rh=1.45)
 for a in [0,1]:
  for j,bc in enumerate(GRAY):
   k=4*a+int(bc,2)
   cell=cells[a+1,j+1];m=cell[1];m.set_color(C if k in ones else M)
   label=Lb(f'm{k}',m.get_center()[0],m.get_center()[1]-.47,19,M)
   cell.add(label)
 s.play(FadeIn(g),run_time=.55)
 return g,cells
def groupbox(cells,indices,col=A,buff=.08):
 group=VGroup(*[cells[i,j] for i,j in indices])
 return RoundedRectangle(width=group.width+buff*2,height=group.height+buff*2,corner_radius=.16,stroke_width=4,stroke_color=col,fill_opacity=0).move_to(group.get_center())
