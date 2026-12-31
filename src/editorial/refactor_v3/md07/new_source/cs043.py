from PIL import Image,ImageDraw,ImageFont
from model import *
from pathlib import Path
BG='#071A28';CY='#36E4DD';A='#FFC66D';WH='#F1FAFF';MU='#9CBBCB';R='#FF7A90';GREEN='#88E8AD'
OUT=Path(__file__).parent.parent/'cs043';OUT.mkdir(exist_ok=True)
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(s,b=False):return ImageFont.truetype(B if b else F,s)
def tx(d,x,y,s,size=31,c=WH,b=False):
 if d.textlength(s,font=ft(size,b))>956 and x==62:raise ValueError(('overflow',s))
 d.text((x,y),s,font=ft(size,b),fill=c)
def page(n,title,sub):
 im=Image.new('RGB',(1080,1350),BG);d=ImageDraw.Draw(im)
 tx(d,62,52,'INTELLECTA  /  MATEMÁTICA DISCRETA',24,MU,True);d.line((62,108,1018,108),fill=CY,width=4)
 tx(d,62,142,title,54,CY,True);tx(d,62,218,sub,29,WH)
 d.line((62,1267,1018,1267),fill=CY,width=2);tx(d,62,1290,'CS043  •  ARITMÉTICA ENTERA',23,MU,True);tx(d,945,1290,f'{n}/6',23,MU,True)
 return im,d
def save(im,n):im.save(OUT/f'CS043_{n:02}.png')
im,d=page(1,'Divisibilidad y primos','a divide a b si el cociente es entero')
for y in range(5):
 for x in range(7):
  X=300+x*69;Y=300+y*65;d.rounded_rectangle((X,Y,X+60,Y+57),radius=5,outline=CY,fill='#185052',width=2)
tx(d,62,677,'5 | 35 porque 35 = 5·7',44,A,True)
tx(d,62,742,'a | b ⇔ b=a·k, k∈ℤ, a≠0.',36,CY,True)
tx(d,62,805,'21 | −84 porque −84=21·(−4).',32)
tx(d,62,875,'13 es primo: divisores positivos 1 y 13.',31)
tx(d,62,933,'28 es compuesto: 1, 2, 4, 7, 14, 28.',31)
tx(d,62,1000,'Todo n>1 se factoriza en primos de forma única',29)
tx(d,62,1044,'salvo el orden. El número 1 no es primo.',29)
tx(d,62,1120,'|a|≤|b| si a|b y b≠0; todo a≠0 divide a 0.',27,MU)
save(im,1)
im,d=page(2,'Factorización prima','Los exponentes permiten contar divisores positivos')
tx(d,62,330,'84 = 2²·3·7',64,CY,True);tx(d,62,423,'126 = 2·3²·7',56,WH,True)
# Explicit nested exponent subscripts: r_1, r_2, r_k (not r raised to 1).
x=62;y=528
def segment(s,size,xx,yy):
 d.text((xx,yy),s,font=ft(size,True),fill=A)
 return xx+d.textlength(s,font=ft(size,True))
x=segment('n = ',38,x,y)
for j,index in enumerate(['1','2','k']):
 if j:x=segment(' · … · ' if index=='k' else ' · ',38,x,y)
 x=segment('p',38,x,y)
 endsub=segment(index,22,x,y+23)
 expr=segment('r',26,x+1,y-9)
 endexp=segment(index,16,expr,y+4)
 x=max(endsub,endexp)+3
# Count choices as three boxes for class 126
for j,(p,e) in enumerate([(2,1),(3,2),(7,1)]):
 x=62+j*320;d.rounded_rectangle((x,635,x+295,815),radius=15,outline=CY,width=3)
 tx(d,x+20,656,'Primo '+str(p),31,CY,True);tx(d,x+20,718,'Exponentes: '+' '.join(map(str,range(e+1))),24)
tx(d,62,876,'Cantidad de divisores de 126:',33)
tx(d,62,936,'(1+1)(2+1)(1+1) = 12',48,A,True)
tx(d,62,1026,'En general: ∏(rᵢ+1).',35,CY,True)
tx(d,62,1100,'Buscar parejas i y n/i hasta √n para n>0.',30)
tx(d,62,1158,'En un cuadrado perfecto no se duplica √n.',29,MU)
save(im,2)
im,d=page(3,'Fermat','Factorización como diferencia de cuadrados')
# exact 6x6 less one, and rectangle 7x5
for y in range(6):
 for x in range(6):
  X=90+x*51;Y=305+y*51
  d.rectangle((X,Y,X+46,Y+46),outline=R if (x,y)==(5,0) else CY,fill=BG if (x,y)==(5,0) else '#185052',width=2)
for y in range(5):
 for x in range(7):
  X=594+x*51;Y=330+y*51
  d.rectangle((X,Y,X+46,Y+46),outline=A,fill='#3C392A',width=2)
tx(d,62,650,'35 = 6²−1² = (6−1)(6+1)=5·7',36,A,True)
tx(d,62,728,'n impar >0: iniciar a=⌈√n⌉ y calcular a²−n.',29)
tx(d,62,780,'Aumentar a hasta que a²−n=b² (cuadrado).',29)
tx(d,62,838,'n=(a−b)(a+b).',41,CY,True)
tx(d,62,930,'Ejemplo de clase: n=4.425.439',34,A,True)
tx(d,62,985,'a=2104, …, 2108; 2108²−n=135².',30)
tx(d,62,1045,'(2108−135)(2108+135)=1973·2243.',28)
tx(d,62,1125,'Los factores no son necesariamente primos;',27,MU)
tx(d,62,1172,'es favorable si los factores están cercanos.',27,MU)
save(im,3)
im,d=page(4,'MCD y MCM','Factores primos: menores y mayores exponentes')
tx(d,62,315,'84 = 2²·3·7; 60 = 2²·3·5',43,CY,True)
cols=[350,535,720,905]
for x,p in zip(cols,[2,3,5,7]):tx(d,x,435,str(p),39,A,True)
for i,(lab,vals) in enumerate([('84',[2,1,0,1]),('60',[2,1,1,0]),('Mínimo',[2,1,0,0]),('Máximo',[2,1,1,1])]):
 y=520+i*95;tx(d,62,y,lab,34,WH if i<2 else A,True);d.line((60,y+63,1010,y+63),fill='#33505B',width=2)
 for x,val in zip(cols,vals):tx(d,x,y,str(val),38,WH if i<2 else A,True)
tx(d,62,944,'MCD = 2²·3 = 12',43,CY,True)
tx(d,62,1012,'MCM = 2²·3·5·7 = 420',43,CY,True)
tx(d,62,1085,'MCD·MCM = |ab|: 12·420=84·60=5040.',29)
tx(d,62,1151,'Clase: MCD(45,20)=5; MCM(45,20)=180.',29,MU)
save(im,4)
im,d=page(5,'Euclides: división','a=bq+r, b>0 y 0≤r<b (resto único)')
scale=8.5;x0=170;y0=317
palette=['#185052','#5A4629','#275842'];st=tiles(84,60)[1]
for i,stage in enumerate(st):
 for x,y,b in stage['cells']:
  X=x0+x*scale;Y=y0+(60-y-b)*scale
  d.rectangle((X,Y,X+b*scale,Y+b*scale),outline=[CY,A,GREEN][i],fill=palette[i],width=4)
  d.text((X+b*scale/2,Y+b*scale/2),str(b),font=ft(29 if b<30 else 50,True),fill=WH,anchor='mm')
tx(d,456,276,'84',30,CY,True);tx(d,102,545,'60',29,CY,True)
tx(d,62,862,'84 = 60·1+24 → 60 = 24·2+12',34,A,True)
tx(d,62,923,'24 = 12·2+0 → MCD(84,60)=12',34,CY,True)
tx(d,62,988,'El teselado agrupa restas repetidas en un paso',28)
tx(d,62,1033,'de cociente y resto. Los lados no se reescalan.',28)
tx(d,62,1100,'MCD(a,b)=MCD(b,r).',36,A,True)
tx(d,62,1161,'d|a,b ⇔ d|b,r porque a=bq+r.',31,MU)
save(im,5)
im,d=page(6,'Euclides extendido','Las divisiones exactas permiten recuperar Bézout')
tx(d,62,319,'1820 = 7·231 + 203',44,CY,True)
tx(d,62,390,'231 = 1·203 + 28',44,WH,True)
tx(d,62,461,'203 = 7·28 + 7',44,A,True)
tx(d,62,532,'28 = 4·7 + 0',44,WH,True)
tx(d,62,617,'MCD(1820,231)=7',45,CY,True)
tx(d,62,704,'7 = 203 − 7·28',39,A,True)
tx(d,62,770,'7 = 8·1820 − 63·231',46,GREEN,True)
tx(d,62,850,'Bézout: a·x + b·y = MCD(a,b).',32)
tx(d,62,930,'Con b>0: q=⌊a/b⌋, r=a−bq.',34,CY,True)
tx(d,62,988,'−100 = (−15)·7+5 → resto positivo.',30)
tx(d,62,1060,'Para entradas negativas, Euclides usa |a| y |b|.',27)
tx(d,62,1114,'Si b=0 y a≠0, MCD(a,0)=|a|.',31,MU)
tx(d,62,1170,'Si a,b≠0: MCM=|ab|/MCD.',30,MU)
save(im,6)
