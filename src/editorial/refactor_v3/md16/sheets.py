from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
O=Path('CS052');O.mkdir(exist_ok=True)
BG='#071A28';C='#35E4DE';A='#FFC66D';W='#F5F8FA';M='#9EB2C4';D='#294455';PANEL='#102B3B'
REG='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def F(n,b=False):return ImageFont.truetype(BOLD if b else REG,n)
def tx(d,s,x,y,size=37,c=W,b=False,anchor='la',maxw=958):
 f=F(size,b)
 while d.textlength(s,font=f)>maxw and size>20:size-=1;f=F(size,b)
 d.text((x,y),s,font=f,fill=c,anchor=anchor)
def para(d,s,x,y,size=30,c=M,maxw=920,leading=40):
 ls=[];l=''
 for word in s.split():
  z=(l+' '+word).strip()
  if d.textlength(z,font=F(size))>maxw and l:ls.append(l);l=word
  else:l=z
 if l:ls.append(l)
 for i,l in enumerate(ls):tx(d,l,x,y+i*leading,size,c,maxw=maxw)
def card(d,y,h,title,col=C):
 d.rounded_rectangle((55,y,1025,y+h),radius=24,fill=PANEL,outline=D,width=2);tx(d,title,80,y+22,32,col,True,maxw=920)
def base(n,title,sub):
 im=Image.new('RGB',(1080,1350),BG);d=ImageDraw.Draw(im)
 tx(d,'INTELLECTA / MATEMÁTICA DISCRETA',60,30,25,C,True);tx(d,'CS052  ·  DISEÑO LÓGICO DIGITAL',60,70,27,M);d.line((60,116,1020,116),fill=D,width=2);tx(d,title,60,148,55,W,True);tx(d,sub,60,222,32,M);d.line((60,1274,1020,1274),fill=D,width=2);tx(d,'CONOCIMIENTO EN MOVIMIENTO',60,1292,23,M);tx(d,f'{n:02d}/05',1020,1292,23,M,anchor='ra')
 return im,d
import math
def gate(d,x,y,kind,sc=1):
 # Geometry follows ANSI distinctive shapes; rear pin intersections sampled from cubic.
 def p(a,b):return (x+sc*a,y+sc*b)
 def cubic(a,b,c,e,n=26):
  return [p(*[sum(math.comb(3,i)*(1-t)**(3-i)*t**i*q[i][j]for i in range(4))for j in range(2)])for q in [(a,b,c,e)]for t in [k/n for k in range(n+1)]]
 orlike=kind in ('OR','NOR','XOR')
 if orlike:
  v=cubic((-.95,.70),(-.10,.76),(.48,.54),(.95,0))+cubic((.95,0),(.48,-.54),(-.10,-.76),(-.95,-.70))+cubic((-.95,-.70),(-.4,-.3),(-.4,.3),(-.95,.70))
  off=-.22 if kind=='XOR' else 0
  q=[(-.95,-.70),(-.40,-.30),(-.40,.30),(-.95,.70)]
  ins=[tuple(sum(math.comb(3,i)*(1-t)**(3-i)*t**i*q[i][j]for i in range(4)) for j in range(2))for t in [.25,.75]]
 else:
  v=[p(-.95,-.70),p(0,-.70)]+cubic((0,-.70),(.57,-.70),(.95,-.32),(.95,0))+cubic((.95,0),(.95,.32),(.57,.70),(0,.70))+[p(-.95,.70),p(-.95,-.70)]
  off=0;ins=[(-.95,-.35),(-.95,.35)]
 d.polygon(v,fill=D);d.line(v,fill=C,width=4)
 if off:d.line(cubic((-.95+off,-.70),(-.40+off,-.30),(-.40+off,.30),(-.95+off,.70)),fill=C,width=4)
 for j,(xx,yy)in enumerate(ins):
  d.line((p(-1.55,yy),p(xx+off,yy)),fill=C,width=4);tx(d,'AB'[j],*p(-1.78,yy),25,M,anchor='mm')
 o=.95
 if kind in ('NAND','NOR'):
  a,b=p(1.08,0);r=.13*sc;d.ellipse((a-r,b-r,a+r,b+r),fill=BG,outline=C,width=4);o=1.21
 d.line((p(o,0),p(1.65,0)),fill=C,width=4);tx(d,'Y',*p(1.87,0),25,A,anchor='mm')
def kmap(d,x,y,w=700,h=200,ones={1,3,5,6,7},groups=True,wrap=False):
 cw=w/5;rh=h/3;gray=['00','01','11','10']
 rows=[['A / BC']+gray]+[[str(a)]+[str(int(4*a+int(b,2) in ones))for b in gray]for a in [0,1]]
 for i,row in enumerate(rows):
  for j,v in enumerate(row):
   lx=x+j*cw;ty=y+i*rh;d.rectangle((lx,ty,lx+cw,ty+rh),fill=D if not i else PANEL,outline=M,width=2);tx(d,v,lx+cw/2,ty+rh/2,31,C if v=='1'else W,True,'mm')
 if groups:
  d.rounded_rectangle((x+2*cw+7,y+rh+6,x+4*cw-7,y+3*rh-6),radius=16,outline=A,width=5)
  d.rounded_rectangle((x+3*cw+12,y+2*rh+12,x+5*cw-9,y+3*rh-12),radius=16,outline='#85DE91',width=5)
 if wrap:
  for j in [1,4]:d.rounded_rectangle((x+j*cw+7,y+rh+6,x+(j+1)*cw-7,y+2*rh-6),radius=16,outline=A,width=5)
im,d=base(1,'Formas normales','Minitérminos y maxitérminos')
card(d,275,235,'SOP · FORMA DISYUNTIVA')
tx(d,'OR de minitérminos de filas f=1',82,350,38,W,True);para(d,'Cada término incluye todas las variables. Bit 1 directo; bit 0 negado.',82,430,29,M)
card(d,530,235,'POS · FORMA CONJUNTIVA')
tx(d,'AND de maxitérminos de filas f=0',82,604,36,W,True);para(d,'Cada factor incluye todas las variables. Bit 0 directo; bit 1 negado.',82,682,29,M)
card(d,785,274,'EJEMPLO')
tx(d,'Σm(1,3,5,6,7) = ΠM(0,2,4)',82,862,43,C,True);tx(d,'f = AB + C',82,947,53,A,True)
card(d,1079,158,'VALIDEZ',A);para(d,'Canónica ≠ mínima. Para funciones constantes, usar 0 o 1.',82,1140,29,W)
im.save(O/'CS052_01.png')
im,d=base(2,'Símbolos NAND y NOR','Entradas, salida y burbuja de inversión')
for y,kind,formula,truth in [(275,'NAND','Y = ¬(AB)','00, 01, 10 → 1; 11 → 0'),(603,'NOR','Y = ¬(A+B)','00 → 1; 01, 10, 11 → 0')]:
 card(d,y,305,kind);gate(d,260,y+149,kind,92);tx(d,formula,580,y+95,43,W,True);para(d,truth,580,y+178,30,C,414)
card(d,930,307,'OTRAS COMPUERTAS',A)
for i,(kind,formula)in enumerate([('AND','Y=AB'),('OR','Y=A+B'),('XOR','Y=A⊕B')]):
 x=225+i*315;gate(d,x,1076,kind,57);tx(d,formula,x,1175,28,W,True,'ma')
im.save(O/'CS052_02.png')
im,d=base(3,'Completitud funcional','Una sola clase de compuerta basta')
card(d,275,445,'CON NAND')
tx(d,'NOT = NAND(A,A)',82,349,45,C,True);tx(d,'t = NAND(A,B)',82,432,40,W);tx(d,'AND = NAND(t,t)',82,495,40,W);tx(d,'OR = NAND(NAND(A,A),NAND(B,B))',82,600,37,A,True)
card(d,743,455,'CON NOR')
tx(d,'NOT = NOR(A,A)',82,818,45,C,True);tx(d,'t = NOR(A,B)',82,903,40,W);tx(d,'OR = NOR(t,t)',82,965,40,W);tx(d,'AND = NOR(NOR(A,A),NOR(B,B))',82,1070,37,A,True)
im.save(O/'CS052_03.png')
im,d=base(4,'Mapas de Karnaugh','Agrupaciones y orden Gray')
card(d,275,495,'EJEMPLO · Σm(1,3,5,6,7)');kmap(d,101,353,870,285);tx(d,'Grupo ámbar: C · Grupo verde: AB',82,659,32,W,True);tx(d,'f = C + AB',82,716,40,C,True)
card(d,790,291,'REGLAS')
para(d,'Columnas Gray 00,01,11,10; filas A=0,1. Agrupar 1, 2, 4… celdas adyacentes; se admite superposición y envoltura.',82,857,31,W,leading=43)
card(d,1100,138,'POS',A);tx(d,'Agrupar ceros para obtener producto de sumas.',82,1166,29,C)
im.save(O/'CS052_04.png')
im,d=base(5,'Comprobar y construir','Bordes, equivalencias y circuito')
card(d,275,390,'ENVOLTURA · FUNCIÓN DISTINTA');kmap(d,101,353,870,210,ones={0,2},groups=False,wrap=True);tx(d,'m₀+m₂ = ¬A¬C; cambia B',82,601,38,A,True)
card(d,689,270,'RED NAND · EJEMPLO PRINCIPAL')
tx(d,'Y = NAND(NAND(A,B),NAND(C,C))',82,760,38,W,True);tx(d,'Y = AB + C',82,839,50,C,True);tx(d,'C alimenta ambas entradas del segundo NAND.',82,914,28,M)
card(d,982,254,'VERIFICACIÓN Y PRECISIÓN',A)
para(d,'Comparar tabla completa antes y después. Menos términos no garantiza menor retardo físico: considerar tecnología y riesgos.',82,1051,31,W,leading=43)
im.save(O/'CS052_05.png')
p=Image.new('RGB',(1080,2025),BG)
for i,f in enumerate(sorted(O.glob('*.png'))):
 a=Image.open(f);assert a.size==(1080,1350);p.paste(a.resize((540,675)),(540*(i%2),675*(i//2)))
p.save('CS052_contact_sheet.jpg',quality=92)
