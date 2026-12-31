from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
O=Path('CS050');O.mkdir(exist_ok=True)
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
 tx(d,'INTELLECTA / MATEMÁTICA DISCRETA',60,30,25,C,True);tx(d,'CS050  ·  RECURRENCIAS APLICADAS',60,70,27,M);d.line((60,116,1020,116),fill=D,width=2);tx(d,title,60,148,55,W,True);tx(d,sub,60,222,32,M);d.line((60,1274,1020,1274),fill=D,width=2);tx(d,'CONOCIMIENTO EN MOVIMIENTO',60,1292,23,M);tx(d,f'{n:02d}/04',1020,1292,23,M,anchor='ra')
 return im,d
im,d=base(1,'Orden superior','Recurrencias lineales con coeficientes constantes')
card(d,275,230,'ECUACIÓN CARACTERÍSTICA')
tx(d,'rᵏ − c₁rᵏ⁻¹ − … − cₖ = 0',82,350,46,W,True);para(d,'cₖ ≠ 0; k datos iniciales. Raíces y multiplicidades determinan los modos.',82,410,28,M,leading=37)
card(d,526,275,'NO HOMOGÉNEA')
tx(d,'aₙ = aₕ + aₚ',82,600,60,C,True);para(d,'Resolver la homogénea. Hallar una particular que satisfaga la ecuación completa. Ajustar constantes a los datos iniciales.',82,674,30,W,leading=38)
card(d,820,213,'EJEMPLO')
tx(d,'aₙ = 2aₙ₋₁ + 1; a₀=0',82,893,42,W);tx(d,'→ aₙ = 2ⁿ − 1',82,964,43,C,True)
card(d,1053,188,'RESONANCIA',A);para(d,'Si la forma de prueba coincide con una solución homogénea, multiplicar por nᵐ, con m la multiplicidad.',82,1120,29,W,leading=39)
im.save(O/'CS050_01.png')
im,d=base(2,'Modelos de crecimiento','Exponencial y logístico discreto')
card(d,275,285,'EXPONENCIAL')
tx(d,'a₁=96;  aₙ=96·1,12ⁿ⁻¹',82,350,43,W,True);tx(d,'Año 21 ≈ 926; año 22 ≈ 1037',82,420,36,C,True);para(d,'Primer año entero con aₙ > 1000: 22. No supone saturación.',82,480,29,M)
card(d,581,376,'LOGÍSTICO · M > 0')
tx(d,'aₙ₊₁ = b aₙ(M−aₙ)',82,657,40,W,True);tx(d,'x=a/M; r=bM',82,726,36,M);tx(d,'xₙ₊₁ = r xₙ(1−xₙ)',82,793,50,C,True);para(d,'Modelo no lineal. [0,1] es invariante para 0 ≤ r ≤ 4.',82,872,29,M)
card(d,977,264,'PUNTO FIJO NO NULO',A)
tx(d,'x*=1−1/r;  f′(x*)=2−r',82,1054,43,W);para(d,'Estabilidad local para 1 < r < 3; en el ejemplo r=2,8, x*≈0,642857 y f′(x*)=−0,8.',82,1132,29,C)
im.save(O/'CS050_02.png')
im,d=base(3,'Préstamos con cuotas','Interés mensual y pago posterior')
card(d,275,235,'DINÁMICA')
tx(d,'Bₙ₊₁=(1+I)Bₙ−P; B₀=C',82,351,42,W,True);para(d,'C: deuda inicial; I: tasa por mes; P: pago periódico. Interés antes del pago.',82,433,29,M)
card(d,530,258,'SOLUCIÓN CERRADA')
tx(d,'Bₙ=(C−P/I)(1+I)ⁿ+P/I',82,604,43,C,True);para(d,'Si I ≠ 0, antes de ajustar la última cuota. Para I > 0, la deuda se extingue si P > IC.',82,688,30,W)
card(d,810,215,'CASO SIN INTERÉS',A)
tx(d,'I=0 → Bₙ=C−nP',82,887,48,W);tx(d,'Hasta cancelar el saldo.',82,960,31,M)
card(d,1044,198,'MODELO ILUSTRATIVO')
para(d,'C=1000; I=2% mensual; P=150. Mes 8: pago parcial final ≈ 34,21, saldo cero.',82,1112,31,C)
im.save(O/'CS050_03.png')
im,d=base(4,'Ordenamiento por burbuja','Comparaciones y cambios no son lo mismo')
card(d,275,275,'PASES DE DERECHA A IZQUIERDA')
for i,v in enumerate([5,2,4,1,3]):
 x=130+i*183;h=v*15;d.rectangle((x,453-h,x+110,453),fill=D,outline=C,width=3);tx(d,str(v),x+55,453-h-38,33,W,True,'ma')
tx(d,'5, 2, 4, 1, 3 → 1, 2, 3, 4, 5',82,476,36,C,True)
card(d,571,240,'RECURRENCIA · PASES COMPLETOS')
tx(d,'T(n)=T(n−1)+n−1; T(1)=0',82,649,40,W);tx(d,'T(n)=n(n−1)/2',82,718,53,C,True)
card(d,833,189,'COSTE EXACTO')
tx(d,'n=10: 45 comparaciones · Θ(n²)',82,907,39,W,True);tx(d,'El ejemplo de 5 datos: 10 comparaciones, 7 cambios.',82,968,29,M)
card(d,1044,198,'PARADA ANTICIPADA',A)
para(d,'Si no hay intercambios en un pase, termina. Mejor caso Θ(n), peor Θ(n²). Sin parada anticipada, siempre Θ(n²).',82,1112,29,W)
im.save(O/'CS050_04.png')
p=Image.new('RGB',(1080,1350),BG)
for i,f in enumerate(sorted(O.glob('*.png'))):
 a=Image.open(f);assert a.size==(1080,1350);p.paste(a.resize((540,675)),(540*(i%2),675*(i//2)))
p.save('CS050_contact_sheet.jpg',quality=92)
