from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
from fractions import Fraction
O=Path('CS031');O.mkdir(exist_ok=True)
BG='#071A28';C='#35E4DE';A='#FFC66D';W='#F5F8FA';M='#9EB2C4';D='#294455';PANEL='#102B3B'
REG='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def F(n,b=False):return ImageFont.truetype(BOLD if b else REG,n)
def tx(d,s,x,y,size=37,c=W,b=False,anchor='la',maxw=958):
 f=F(size,b)
 while d.textlength(s,font=f)>maxw and size>20:size-=1;f=F(size,b)
 d.text((x,y),s,font=f,fill=c,anchor=anchor)
def para(d,s,x,y,size=30,c=M,maxw=920,leading=39):
 ls=[];l=''
 for word in s.split():
  z=(l+' '+word).strip()
  if d.textlength(z,font=F(size))>maxw and l:ls.append(l);l=word
  else:l=z
 if l:ls.append(l)
 for i,l in enumerate(ls):tx(d,l,x,y+i*leading,size,c,maxw=maxw)
def card(d,y,h,title,col=C):
 d.rounded_rectangle((55,y,1025,y+h),radius=24,fill=PANEL,outline=D,width=2);tx(d,title,80,y+20,31,col,True,maxw=920)
def base(n,title,sub):
 im=Image.new('RGB',(1080,1350),BG);d=ImageDraw.Draw(im)
 tx(d,'INTELLECTA / MICROCHIPS',60,30,25,C,True);tx(d,'CS031  ·  SEMICONDUCTORES',60,70,28,M);d.line((60,116,1020,116),fill=D,width=2);tx(d,title,60,148,55,W,True);tx(d,sub,60,222,32,M);d.line((60,1274,1020,1274),fill=D,width=2);tx(d,'CONOCIMIENTO EN MOVIMIENTO',60,1292,23,M);tx(d,f'{n:02d}/04',1020,1292,23,M,anchor='ra')
 return im,d
def rect(d,coords,col,outline=None,w=2):
 d.rectangle(coords,fill=col,outline=outline,width=w)
def center(d,s,x,y,size=30,c=W,b=False):tx(d,s,x,y,size,c,b,'ma',maxw=850)
def arrow(d,a,b,col=C):
 import math
 d.line((a,b),fill=col,width=5);v=math.atan2(b[1]-a[1],b[0]-a[0]);d.polygon([b,(b[0]-18*math.cos(v-.45),b[1]-18*math.sin(v-.45)),(b[0]-18*math.cos(v+.45),b[1]-18*math.sin(v+.45))],fill=col)
def pill(d,x,y,s,c):
 d.rounded_rectangle((x,y,x+100,y+84),radius=22,fill=D);center(d,s,x+50,y+16,46,c,True)
im,d=base(1,'Silicio, dopaje y obleas','01 / Fundamentos de semiconductores')
card(d,275,208,'CONDUCTIVIDAD · MODELO DE DERIVA')
center(d,'σ = q(n μₙ + p μₚ)',540,350,62,W,True)
center(d,'n, p: densidad de portadores · μ: movilidad',540,437,28,M)
card(d,505,384,'DOPAJE EN SILICIO')
for x,lab,ineq,col,ion in [(290,'Fósforo donador','n > p',C,'P⁺'),(805,'Boro aceptor','p > n',A,'B⁻')]:
 pill(d,x-50,580,ion,col);center(d,lab,x,685,32,col,True);center(d,ineq,x,742,44,W,True)
center(d,'Iones fijos; los portadores mayoritarios son móviles.',540,835,27,M)
card(d,913,323,'OBLEA · ÁREA GEOMÉTRICA',A)
d.ellipse((85,984,255,1154),fill=D,outline=C,width=4);d.line((85,1069,255,1069),fill=A,width=4);center(d,'D = 300 mm',170,1173,25,A)
tx(d,'A = π(D/2)²',308,981,53,W,True);tx(d,'≈ 70 686 mm²',308,1063,49,C,True);tx(d,'Área circular ideal; área útil menor.',308,1136,29,M)
center(d,'La conductividad también depende de temperatura y movilidad.',540,1200,24,M)
im.save(O/'CS031_01.png')
im,d=base(2,'Fabricación por capas','02 / Procesos e interconexión')
card(d,275,333,'PATRÓN · FOTORESIST POSITIVO')
for x,lab in [(220,'Deposición'),(540,'Litografía'),(860,'Grabado')]:
 rect(d,(x-105,395,x+105,430),D)
 if x==220:rect(d,(x-105,375,x+105,395),C)
 elif x==540:
  rect(d,(x-105,375,x+105,395),C)
  for xx in [x-105,x+25]:rect(d,(xx,357,xx+80,375),'#A293D1')
  arrow(d,(x,326),(x,360),A)
 else:
  for xx in [x-105,x+25]:rect(d,(xx,375,xx+80,395),C)
 center(d,lab,x,458,34,W,True)
arrow(d,(343,402),(405,402));arrow(d,(663,402),(725,402))
para(d,'Fotoresist: exposición, revelado y transferencia por grabado. Se repiten procesos según la capa.',82,527,28,M,920,36)
card(d,629,277,'INTERCONEXIONES · BEOL')
rect(d,(99,709,472,854),D)
for y in [724,789,840]:rect(d,(119,y,454,y+13),A)
for x,y in [(170,737),(387,802),(247,737)]:rect(d,(x,y,x+18,y+52),A)
tx(d,'Metal + vías',526,711,45,W,True);para(d,'Niveles separados por dieléctrico; vías conectan verticalmente.',526,774,28,M,467,35)
card(d,929,307,'TEST Y RENDIMIENTO',A)
center(d,'Y = 100 · N_buenos / N_evaluados',540,1001,43,W,True);center(d,'90 de 100 dies válidos → Y = 90 %',540,1078,43,C,True)
para(d,'Ejemplo hipotético. Se evalúa y corta la oblea; los dies se encapsulan y vuelven a probar.',80,1150,28,M,920,35)
im.save(O/'CS031_02.png')
im,d=base(3,'DUV y EUV: resolución','03 / Criterio de Rayleigh')
card(d,275,220,'CD CALCULADA · NO MEDICIÓN')
center(d,'CD = k₁ λ / NA',540,345,64,W,True);center(d,'λ: longitud de onda · NA: apertura numérica',540,430,28,M);center(d,'k₁: factor del proceso',540,463,27,M)
card(d,516,500,'MISMO k₁ = 0,33 · ESCALA COMÚN')
for y,name,expr,val,col in [(606,'DUV ArF','λ = 193 nm · NA = 1,35',47.1777778,A),(748,'EUV NXE','λ = 13,5 nm · NA = 0,33',13.5,C),(890,'EUV High-NA','λ = 13,5 nm · NA = 0,55',8.1,'#88BCD8')]:
 tx(d,name,84,y,34,W,True);tx(d,expr,84,y+45,28,M);tx(d,f'{val:.2f} nm'.replace('.',','),997,y,39,col,True,'ra')
 rect(d,(85,y+89,85+val/47.1777778*890,y+105),col)
card(d,1038,199,'RESOLUCIÓN ≠ NODO TECNOLÓGICO',A)
para(d,'ASML declara una resolución nominal de 8 nm para High-NA. El ejercicio de Rayleigh no es una medición ni un nombre de nodo.',80,1107,28,W,920,36)
im.save(O/'CS031_03.png')
im,d=base(4,'Arquitecturas MOSFET','04 / Control electrostático')
for y,title,desc,typ in [(275,'PLANAR','Compuerta aislada en la cara superior; efecto de campo.',0),(593,'FINFET','Canal en aleta; compuerta en laterales y cara superior.',1),(911,'GAAFET','Rodea cada nanosheet; dieléctrico entre gate y canal.',2)]:
 card(d,y,292,title)
 x=250;yy=y+155
 if typ==0:
  rect(d,(x-102,yy-10,x+102,yy+45),C);rect(d,(x-110,yy-28,x+110,yy-10),W);rect(d,(x-120,yy-74,x+120,yy-28),A)
 elif typ==1:
  rect(d,(x-94,yy-74,x+94,yy+77),A);rect(d,(x-57,yy-42,x+57,yy+79),W);rect(d,(x-38,yy-23,x+38,yy+79),C);rect(d,(x-112,yy+79,x+112,yy+98),D)
 else:
  for off in [-65,0,65]:
   rect(d,(x-108,yy+off-26,x+108,yy+off+26),A);rect(d,(x-86,yy+off-17,x+86,yy+off+17),W);rect(d,(x-70,yy+off-10,x+70,yy+off+10),C)
 para(d,desc,447,y+100,35,W,537,45)
 tx(d,'Corte esquemático',447,y+237,25,M)
for x,col,lab in [(80,C,'Canal'),(350,W,'Dieléctrico'),(670,A,'Gate')]:
 rect(d,(x,1220,x+32,1248),col);tx(d,lab,x+42,1219,25,M)
center(d,'Nodo: generación de proceso, no medida universal.',540,1250,23,M)
im.save(O/'CS031_04.png')
sheet=Image.new('RGB',(1080,1350),BG)
for i,p in enumerate(sorted(O.glob('*.png'))):
 im=Image.open(p);assert im.size==(1080,1350);sheet.paste(im.resize((540,675)),(540*(i%2),675*(i//2)))
sheet.save('CS031_contact_sheet.jpg',quality=92)
