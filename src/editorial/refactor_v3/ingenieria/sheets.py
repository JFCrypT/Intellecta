from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
from fractions import Fraction
O=Path('CS010');O.mkdir(exist_ok=True)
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
 tx(d,'INTELLECTA / ELECTRÓNICA',60,30,25,C,True);tx(d,'CS010  ·  PWM',60,70,28,M);d.line((60,116,1020,116),fill=D,width=2);tx(d,title,60,148,55,W,True);tx(d,sub,60,222,32,M);d.line((60,1274,1020,1274),fill=D,width=2);tx(d,'CONOCIMIENTO EN MOVIMIENTO',60,1292,23,M);tx(d,f'{n:02d}/02',1020,1292,23,M,anchor='ra')
 return im,d
def pulse(d,x,y,w,h,duty,col=C):
 per=w/2;pts=[(x,y+h)]
 for i in range(2):
  a=x+i*per;pts.extend([(a,y+h),(a,y),(a+per*duty,y),(a+per*duty,y+h),(a+per,y+h)])
 d.line(pts,fill=col,width=5)
def arrow2(d,a,b,col=W):
 d.line([a,b],fill=col,width=3);d.polygon([(a[0],a[1]),(a[0]+12,a[1]-7),(a[0]+12,a[1]+7)],fill=col);d.polygon([(b[0],b[1]),(b[0]-12,b[1]-7),(b[0]-12,b[1]+7)],fill=col)
im,d=base(1,'PWM: ancho de pulso','PWM / PDM: modulación por duración del pulso')
card(d,282,345,'TREN DE PULSOS · EJEMPLO DIGITAL');pulse(d,176,395,740,100,.4);tx(d,'V_H',166,384,28,M,anchor='ra');tx(d,'V_L',166,488,28,M,anchor='ra')
arrow2(d,(176,365),(324,365),C);tx(d,'t_ON',250,331,28,C,True,anchor='ma');arrow2(d,(176,552),(546,552),W);tx(d,'T = t_ON + t_OFF',361,568,29,W,True,anchor='ma');tx(d,'t',928,523,25,M)
card(d,650,332,'TRES MAGNITUDES')
for yy,formula,desc in [(716,'T = t_ON + t_OFF','Período [s]'),(806,'f = 1/T','Frecuencia [Hz]'),(896,'D = t_ON/T','Ciclo de trabajo [0,1]')]:
 tx(d,formula,81,yy,43,W,True,maxw=570);tx(d,desc,1010,yy+8,26,M,anchor='ra',maxw=330)
card(d,1003,237,'¿QUÉ SE MODULA?',A)
para(d,'La información modifica la duración (PWM/PDM por duración), no la amplitud (PAM) ni la posición (PPM). En control digital, con T fijo se ajusta D.',80,1060,30,W,920,40);im.save(O/'CS010_01.png')
im,d=base(2,'PWM: valor medio','Ejemplo: señal ideal 0–5 V a 1 kHz');card(d,282,470,'MISMO PERÍODO · CAMBIA EL DUTY')
for duty,y,v in [(.25,360,'1,25 V'),(.5,474,'2,50 V'),(.75,588,'3,75 V')]:
 tx(d,f'{int(duty*100)} %',82,y+20,34,W,True);pulse(d,237,y,455,77,duty,C);tx(d,v,731,y+5,42,C,True);tx(d,'valor medio',733,y+62,26,M)
tx(d,'T = 1 ms      V_H = 5 V      V_L = 0 V',540,705,28,M,anchor='ma')
card(d,771,235,'CÁLCULO IDEAL DE LA MEDIA',A);tx(d,'V_med = D·V_H + (1−D)·V_L',81,832,46,W);tx(d,'Si V_L = 0:  V_med = D·V_H',81,905,37,C)
card(d,1026,214,'¿ES UNA TENSIÓN ANALÓGICA?');para(d,'La salida sigue siendo pulsante. Un filtro pasa bajos puede aproximar la media si f_PWM ≫ f_c; hay rizado y retardo. En motores y LEDs, la respuesta depende del circuito.',80,1081,29,W,920,37);im.save(O/'CS010_02.png')
for duty,V in [(Fraction(1,4),Fraction(5,4)),(Fraction(1,2),Fraction(5,2)),(Fraction(3,4),Fraction(15,4))]:
 T=Fraction(1,1000);on=duty*T;off=T-on;assert (5*on+0*off)/T==V
sheet=Image.new('RGB',(1080,675),BG)
for i,p in enumerate(sorted(O.glob('*.png'))):
 im=Image.open(p);assert im.size==(1080,1350);sheet.paste(im.resize((540,675)),(540*i,0))
sheet.save('CS010_contact_sheet.jpg',quality=92)
