from PIL import Image,ImageDraw,ImageFont
from model import *
from pathlib import Path
BG='#071A28';CY='#36E4DD';A='#FFC66D';WH='#F1FAFF';MU='#9CBBCB';R='#FF7A90';G='#88E8AD'
OUT=Path(__file__).parent.parent/'cs051';OUT.mkdir(exist_ok=True)
FNT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(s,b=False):return ImageFont.truetype(B if b else FNT,s)
def tx(d,x,y,s,size=30,c=WH,b=False):
 if x==62 and d.textlength(s,font=ft(size,b))>956:raise ValueError(s)
 d.text((x,y),s,font=ft(size,b),fill=c)
def page(n,title,sub):
 im=Image.new('RGB',(1080,1350),BG);d=ImageDraw.Draw(im);tx(d,62,52,'INTELLECTA  /  MATEMÁTICA DISCRETA',24,MU,True);d.line((62,108,1018,108),fill=CY,width=4)
 tx(d,62,142,title,54,CY,True);tx(d,62,218,sub,29,WH);d.line((62,1267,1018,1267),fill=CY,width=2);tx(d,62,1290,'CS051  •  ÁLGEBRA DE BOOLE',23,MU,True);tx(d,945,1290,f'{n}/7',23,MU,True);return im,d
def save(im,n):im.save(OUT/f'CS051_{n:02}.png')
def rows(d,lines,y=310):
 for s,size,c,b in lines:tx(d,62,y,s,size,c,b);y+=size+25
def table(d,head,data,y=350,step=75):
 xs=[120+i*820/(len(head)-1)for i in range(len(head))]
 for x,v in zip(xs,head):
  size=28
  while d.textlength(str(v),font=ft(size,True))> min(180,820/(len(head)-1)-10):size-=1
  d.text((x,y),str(v),font=ft(size,True),fill=A,anchor='mm')
 d.line((62,y+35,1018,y+35),fill=MU,width=2)
 for i,vals in enumerate(data):
  yy=y+(i+1)*step
  for x,v in zip(xs,vals):d.text((x,yy),str(v),font=ft(35,True),fill=CY if v else MU,anchor='mm')
  d.line((62,yy+step/2,1018,yy+step/2),fill='#264655',width=1)
def gate(d,kind,x,y,scale=1.):
 # Conventional distinctive-shape symbols. Body and exact leads, no artificial wire crossing.
 import numpy as np
 col=CY;P=lambda a,b:(x+a*scale,y-b*scale)
 def bez(points,N=28):
  q=np.array(points,float);return [tuple((1-t)**3*q[0]+3*(1-t)**2*t*q[1]+3*(1-t)*t*t*q[2]+t**3*q[3]) for t in np.linspace(0,1,N)]
 orlike=kind in ('OR','NOR','XOR','XNOR');neg=kind in ('NOT','NAND','NOR','XNOR')
 if kind=='NOT':body=[(-.9,.7),(.95,0),(-.9,-.7),(-.9,.7)];pins=[(-.9,0)]
 elif orlike:
  rear=[(-.95,-.7),(-.4,-.3),(-.4,.3),(-.95,.7)];body=bez([(-.95,.7),(-.1,.76),(.48,.54),(.95,0)])+bez([(.95,0),(.48,-.54),(-.1,-.76),(-.95,-.7)])+bez(rear)
  q=np.array(rear);ev=lambda t:(1-t)**3*q[0]+3*(1-t)**2*t*q[1]+3*(1-t)*t*t*q[2]+t**3*q[3]
  off=-.22 if kind in ('XOR','XNOR')else 0;pins=[tuple(ev(t)+[off,0])for t in (.75,.25)]
  if off:d.line([P(a+off,b)for a,b in bez(rear)],fill=col,width=4)
 else:
  body=[(-.95,.7),(0,.7)]+bez([(0,.7),(.57,.7),(.95,.32),(.95,0)])+bez([(.95,0),(.95,-.32),(.57,-.7),(0,-.7)])+[(-.95,-.7),(-.95,.7)];pins=[(-.95,.35),(-.95,-.35)]
 d.polygon([P(a,b)for a,b in body],fill='#132D3B');d.line([P(a,b)for a,b in body],fill=col,width=4,joint='curve')
 for i,(a,b)in enumerate(pins):
  d.line((P(-1.55,b),P(a,b)),fill=col,width=4);d.text(P(-1.83,b),'A'if i==0 else'B',font=ft(22),fill=WH,anchor='mm')
 out=.95
 if neg:
  d.ellipse((*P(.95,.13),*P(1.21,-.13)),outline=col,fill=BG,width=4);out=1.21
 d.line((P(out,0),P(1.65,0)),fill=col,width=4);d.text(P(1.9,0),'Y',font=ft(22),fill=A,anchor='mm')
im,d=page(1,'Operaciones básicas','B={0,1}: OR, AND y complemento')
table(d,['A','B','A+B','AB','A⊕B','XNOR'],[(a,b,a|b,a&b,a^b,1-(a^b))for a,b in BIN2],y=330,step=90)
rows(d,[('A+0=A  ·  A·1=A',41,CY,True),('A+1=1  ·  A·0=0',40,WH,True),('A+A=A  ·  AA=A',40,CY,True),('A+¬A=1  ·  A¬A=0  ·  ¬¬A=A',39,WH,True),('OR no es XOR: 1+1=1; 1⊕1=0.',35,A,True),('Complemento: 0→1; 1→0.',33,MU,False)],835)
save(im,1)
im,d=page(2,'Compuertas básicas','Símbolos distintivos: entradas y salida')
for i,(k,expr,desc)in enumerate([('AND','Y=AB','1 solo si A=B=1'),('OR','Y=A+B','1 si al menos una entrada es 1'),('XOR','Y=A⊕B','1 si A≠B')]):
 y=400+290*i;gate(d,k,287,y,96);tx(d,565,y-72,k,40,A,True);tx(d,565,y-12,expr,35,CY,True);tx(d,565,y+49,desc,25,MU)
save(im,2)
im,d=page(3,'Compuertas negadas','La burbuja en la salida significa complemento')
for i,(k,expr,desc)in enumerate([('NOT','Y=¬A','Una entrada; invierte el bit'),('XNOR','Y=¬(A⊕B)','1 si A=B'),('NAND','Y=¬(AB)','0 solo para 11'),('NOR','Y=¬(A+B)','1 solo para 00')]):
 y=365+227*i;gate(d,k,275,y,76);tx(d,530,y-57,k,36,A,True);tx(d,530,y-4,expr,32,CY,True);tx(d,530,y+43,desc,25,MU)
save(im,3)
im,d=page(4,'Tabla de verdad','Ejemplo exacto: f(x,y,z)=xy+¬z')
table(d,['x','y','z','xy','¬z','f'],[(x,y,z,x&y,1-z,fclass(x,y,z))for x,y,z in BIN3],y=340,step=78)
rows(d,[('f:B³→B  ·  2³=8 combinaciones',37,CY,True),('Salida 1 en 000,010,100,110,111.',34,A,True),('No confundir con xy+z: son funciones distintas.',29,WH,False),('n entradas → 2ⁿ filas; n=5 → 32 filas.',29,MU,False)],1050)
save(im,4)
im,d=page(5,'Leyes y dualidad','Propiedades para manipular expresiones')
rows(d,[('A+B=B+A ; AB=BA',35,CY,True),('Conmutatividad',28,MU,False),('(A+B)+C=A+(B+C) ; (AB)C=A(BC)',32,CY,True),('Asociatividad',28,MU,False),('A(B+C)=AB+AC',37,WH,True),('A+BC=(A+B)(A+C)',37,WH,True),('Distributividad dual',28,MU,False),('¬(A+B)=¬A·¬B ; ¬(AB)=¬A+¬B',37,A,True),('Leyes de De Morgan',28,MU,False),('A+AB=A ; A(A+B)=A',37,CY,True),('Absorción · par dual',28,MU,False),('x(y+1)=x ↔ x+y·0=x',37,G,True),('Intercambiar + ↔ · y 0 ↔ 1.',30,WH,False)])
save(im,5)
im,d=page(6,'Simplificación','Ejemplos exactos de tres y dos variables')
rows(d,[('(x+¬z)yz+¬(x+y)',39,CY,True),('= xyz+¬z·y·z+¬x¬y',37,WH,False),('= xyz+y·0+¬x¬y',37,WH,False),('= xyz+¬x¬y',40,A,True),('Distributividad, De Morgan y complemento.',29,MU,False),('[x+¬(¬x·y)·y]·¬[(¬x+y)·x]',35,CY,True),('= [x+(x+¬y)·y]·(x¬y+¬x)',35,WH,False),('= (x+xy+¬y·y)·(x¬y+¬x)',35,WH,False),('= x(x¬y+¬x)',37,WH,False),('= xx¬y+x¬x',37,WH,False),('= x¬y',42,A,True),('Se conserva exactamente la función original.',28,MU,False)])
save(im,6)
im,d=page(7,'Equivalencia','Dos expresiones son iguales para cada entrada')
rows(d,[('AB+A¬B=A(B+¬B)=A',40,CY,True),('(A+C)(B+C)=AB+AC+BC+C=AB+C',35,A,True)])
table(d,['A','B','C','AB+C','(A+C)(B+C)'],[(a,b,c,fplus(a,b,c),(a|c)&(b|c))for a,b,c in BIN3],y=510,step=66)
rows(d,[('Las ocho combinaciones dan exactamente lo mismo.',28,CY,True),('Exhaustividad: f(v)=g(v) para todo v∈Bⁿ.',31,WH,True),('Menos operaciones no implica menor retardo físico.',27,MU,False)],1120)
save(im,7)
