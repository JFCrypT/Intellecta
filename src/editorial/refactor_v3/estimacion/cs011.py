"""Original 1080x1350 static technical drawings, faithful to approved CS011 v1.1."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import math
from models import *
BASE=Path(__file__).parent;OUT=BASE/'CS011';OUT.mkdir(exist_ok=True)
BG='#071A28';TEAL='#35E4DE';AMBER='#FFC66D';WHITE='#F5F8FA';MUTED='#9CB8C6';GRID='#315568';PANEL='#102B3B';BLUE='#79CFFC';GREEN='#9DEB75'
def f(sz,b=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',sz)
def tx(d,s,x,y,sz=36,col=WHITE,b=False,anchor='la',maxw=None):
 font=f(sz,b)
 while maxw and d.textlength(s,font=font)>maxw and sz>12:sz-=1;font=f(sz,b)
 d.text((x,y),s,font=font,fill=col,anchor=anchor)
def base(n,title,subtitle):
 im=Image.new('RGB',(1080,1350),BG);d=ImageDraw.Draw(im)
 tx(d,'INTELLECTA',60,42,26,MUTED,True);tx(d,'COMUNICACIONES • CS011',1020,42,25,MUTED,anchor='ra')
 tx(d,title,60,103,58,WHITE,True,maxw=960);tx(d,subtitle,60,182,34,TEAL,maxw=960)
 d.line((60,234,1020,234),fill=GRID,width=3);d.line((60,1286,1020,1286),fill=GRID,width=2)
 tx(d,'INTERFACES EMBEBIDAS',60,1304,25,MUTED,True);tx(d,f'{n}/4',1020,1304,25,MUTED,True,anchor='ra')
 return im,d
def save(im,n):im.save(OUT/f'CS011_{n:02}.png',optimize=True)
def card(d,box,fill=PANEL,outline=GRID):d.rounded_rectangle(box,radius=20,fill=fill,outline=outline,width=2)
def rows(d,lines,x,y,sz=33,dy=48,col=WHITE,w=950):
 for i,s in enumerate(lines):tx(d,s,x,y+i*dy,sz,col,maxw=w)
def line(d,x1,y1,x2,y2,col=TEAL,w=5):d.line((x1,y1,x2,y2),fill=col,width=w)
def arrow(d,x1,y1,x2,y2,col=TEAL,w=5):
 line(d,x1,y1,x2,y2,col,w);a=math.atan2(y2-y1,x2-x1);l=15
 d.polygon([(x2,y2),(x2-l*math.cos(a-.45),y2-l*math.sin(a-.45)),(x2-l*math.cos(a+.45),y2-l*math.sin(a+.45))],fill=col)
def dot(d,x,y,col=WHITE,r=7):d.ellipse((x-r,y-r,x+r,y+r),fill=col)
def stepwave(d,bits,x0,y0,dx=74,amp=51,col=TEAL,idle=None,tail=False):
 # High level at y0-amp. Low at y0. All transitions idealized instantaneous.
 prev=bits[0] if idle is None else idle
 if idle is not None:line(d,x0-36,y0-amp*idle,x0,y0-amp*idle,col,5)
 for i,b in enumerate(bits):
  x=x0+dx*i
  if b!=prev:line(d,x,y0-amp*prev,x,y0-amp*b,col,5)
  line(d,x,y0-amp*b,x+dx,y0-amp*b,col,5);prev=b
 if tail:line(d,x0+len(bits)*dx,y0-amp*prev,x0+len(bits)*dx+31,y0-amp*prev,col,5)
def zigzag(d,x,y1,y2,col=WHITE):
 span=y2-y1;pts=[(x,y1)]
 for i in range(1,10):pts.append((x+(-1 if i%2 else 1)*10,y1+i*span/10))
 pts.append((x,y2));d.line(pts,fill=col,width=4)
# 01 UART
im,d=base(1,'UART: serie asíncrona','Punto a punto · dúplex completo.')
card(d,(60,260,1020,567))
card(d,(92,318,330,535),fill=BG);card(d,(750,318,988,535),fill=BG)
tx(d,'Dispositivo A',211,339,33,WHITE,True,anchor='ma',maxw=215);tx(d,'MCU',211,385,29,MUTED,anchor='ma')
tx(d,'Dispositivo B',869,339,33,WHITE,True,anchor='ma',maxw=215);tx(d,'Módulo UART',869,385,29,MUTED,anchor='ma')
for y,l,r,c,forward in [(437,'TX','RX',TEAL,True),(477,'RX','TX',BLUE,False),(515,'GND','GND',MUTED,None)]:
 tx(d,l,309,y,28,c,True,anchor='rm');tx(d,r,770,y,28,c,True,anchor='lm')
 if forward is True:arrow(d,330,y,750,y,c)
 elif forward is False:arrow(d,750,y,330,y,c)
 else:line(d,330,y,750,y,c)
tx(d,'Trama 8N1 · ejemplo 0xA5',60,598,43,TEAL,True)
x0=144;dx=81;y0=778
for i,name in enumerate(['Inicio']+[f'b{k}' for k in range(8)]+['Parada']):
 x=x0+dx*i+dx/2;tx(d,name,x,672,25,MUTED,anchor='ma')
 tx(d,str(UART_FRAME[i]),x,807,34,WHITE,True,anchor='ma')
 line(d,x0+dx*i,711,x0+dx*i,797,GRID,2)
tx(d,'1',86,725,25,MUTED,anchor='lm');tx(d,'0',86,778,25,MUTED,anchor='lm')
stepwave(d,UART_FRAME,x0,y0,dx,51,TEAL,idle=1,tail=True)
tx(d,'Inicio=0; LSB primero; parada=1; sin paridad.',540,873,31,MUTED,anchor='ma',maxw=960)
card(d,(60,931,1020,1069))
tx(d,'9600 baud ÷ 10 bits/trama = 960 bytes/s',540,948,41,TEAL,True,anchor='ma',maxw=930)
tx(d,'Misma velocidad y formato en ambos equipos; sin pausas.',540,1014,29,MUTED,anchor='ma',maxw=930)
rows(d,['Sin reloj compartido. Consola, GPS o Bluetooth.','Verificar niveles eléctricos: UART TTL no es RS-232.'],60,1121,34,59)
save(im,1)
# 02 SPI
im,d=base(2,'SPI: serie síncrona','Controlador ↔ periférico; datos simultáneos.')
card(d,(60,260,1020,562))
card(d,(93,301,325,529),fill=BG);card(d,(755,301,987,529),fill=BG)
tx(d,'Controlador',209,329,34,WHITE,True,anchor='ma',maxw=210);tx(d,'MCU',209,377,29,MUTED,anchor='ma')
tx(d,'Periférico',871,329,34,WHITE,True,anchor='ma');tx(d,'Memoria',871,377,29,MUTED,anchor='ma')
for y,s,c,di in [(370,'SCLK',AMBER,1),(411,'MOSI',TEAL,1),(452,'MISO',BLUE,-1),(493,'CS_n',WHITE,1),(520,'GND',MUTED,0)]:
 line(d,325,y,472,y,c);line(d,608,y,755,y,c)
 tx(d,s,540,y,29,c,True,anchor='mm')
 if di==1:arrow(d,608,y,755,y,c)
 if di==-1:arrow(d,472,y,325,y,c)
tx(d,'Modo 0: CPOL=0, CPHA=0',60,587,43,TEAL,True)
xstart=242;rise=[321,474,627,780];fall=[397,550,703,856]
# Each bit sampled on rising edge; falling edges precede data transition. CS stays asserted until after final fall.
sclk=[(xstart,738)]
for a,b in zip(rise,fall):sclk.extend([(a,738),(a,696),(b,696),(b,738)])
sclk.append((937,738));d.line(sclk,fill=AMBER,width=5)
for a in rise:
 arrow(d,a,685,a,655,AMBER,3);line(d,a,689,a,818,GRID,2)
tx(d,'SCLK',70,716,31,AMBER,True,anchor='lm')
# Original timing sequence 1,0,1,1. Data changes at falling edges only.
mosi=[(xstart,795-42*SPI_BITS[0])]
for i,b in enumerate(fall):
 prev=SPI_BITS[i];mosi.append((b,795-42*prev))
 if i+1<len(SPI_BITS):mosi.append((b,795-42*SPI_BITS[i+1]))
mosi.append((937,795-42*SPI_BITS[-1]));d.line(mosi,fill=TEAL,width=5)
for x,b in zip(rise,SPI_BITS):tx(d,str(b),x,815,27,TEAL,True,anchor='ma')
tx(d,'MOSI',70,776,31,TEAL,True,anchor='lm')
# CS high idle, low for all 4 pulses, releases AFTER final falling edge.
cs=[(xstart-30,865),(xstart,865),(xstart,907),(898,907),(898,865),(937,865)]
d.line(cs,fill=WHITE,width=5);tx(d,'CS_n',70,884,31,WHITE,True,anchor='lm')
tx(d,'↑ Muestreo en flanco ascendente. Ejemplo de 4 bits.',540,948,30,MUTED,anchor='ma',maxw=950)
rows(d,['CS_n activo bajo selecciona el periférico.','MOSI y MISO: transmiten y reciben a la vez.','Pantallas, ADC y memorias; sin direccionamiento estándar.'],60,1034,33,62)
save(im,2)
# 03 I2C
im,d=base(3,'I²C: bus direccionado','SDA y SCL compartidas, con resistencias pull-up.')
card(d,(60,260,1020,657))
tx(d,'VDD',540,285,35,WHITE,True,anchor='ma')
line(d,340,335,677,335,WHITE,4)
# SDA, SCL and both resistors. Crosses without connection have a white-space gap.
sda=410;scl=466
line(d,151,sda,983,sda,TEAL);line(d,151,scl,983,scl,AMBER)
tx(d,'SDA',80,sda,32,TEAL,True,anchor='lm');tx(d,'SCL',80,scl,32,AMBER,True,anchor='lm')
line(d,340,335,340,349,WHITE,4);zigzag(d,340,349,389,TEAL);line(d,340,389,340,sda,TEAL,4);dot(d,340,sda,TEAL)
line(d,677,335,677,349,WHITE,4);zigzag(d,677,349,389,AMBER);line(d,677,389,677,sda-8,AMBER,4);line(d,677,sda+8,677,scl,AMBER,4);dot(d,677,scl,AMBER)
tx(d,'Rp',355,354,26,TEAL);tx(d,'Rp',692,354,26,AMBER)
for x,n,s in [(123,'MCU','Controlador'),(429,'Sensor','Dir. 0x48'),(735,'EEPROM','Dir. 0x50')]:
 card(d,(x,518,x+225,621),fill=BG)
 tx(d,n,x+112,535,33,WHITE,True,anchor='ma');tx(d,s,x+112,578,27,MUTED,anchor='ma')
 # SDA crosses SCL without joint: gap only in vertical SDA lead.
 xx=x+65;line(d,xx,sda,xx,scl-8,TEAL,4);line(d,xx,scl+8,xx,518,TEAL,4);dot(d,xx,sda,TEAL)
 xx2=x+146;line(d,xx2,scl,xx2,518,AMBER,4);dot(d,xx2,scl,AMBER)
tx(d,'Cruce sin punto = sin unión. Masa común omitida.',540,623,26,MUTED,anchor='ma',maxw=950)
tx(d,'Escritura simplificada',60,703,42,TEAL,True)
labels=[('S',82),('Dirección 7 bits',223),('W=0',120),('ACK',112),('Dato + ACK',242),('P',82)]
x=65
for i,(s,w) in enumerate(labels):
 card(d,(x,775,x+w,855),fill=BG,outline=AMBER if i in (0,5) else TEAL)
 tx(d,s,x+w/2,815,27,WHITE,True,anchor='mm',maxw=w-12);x+=w+8
rows(d,['S = START, P = STOP; ACK confirma recepción.','SDA cambia con SCL bajo, salvo START/STOP.','Durante SCL alto, el dato se mantiene estable.','Drenador abierto: ambas líneas requieren pull-up.','Múltiples dispositivos/controladores; arbitraje.','Sensores, RTC y EEPROM; direcciones usuales de 7 bits.'],60,896,32,58)
save(im,3)
# 04 CAN
im,d=base(4,'CAN: bus diferencial','Alta velocidad · línea terminada en los extremos.')
card(d,(60,260,1020,636))
for x,name in [(180,'Nodo A'),(440,'Nodo B'),(700,'Nodo C')]:
 card(d,(x,296,x+200,385),fill=BG);tx(d,name,x+100,321,32,WHITE,True,anchor='ma')
 tx(d,'Transceptor',x+100,360,23,MUTED,anchor='ma')
line(d,135,435,945,435,TEAL,6);line(d,135,514,945,514,BLUE,6)
for x in [280,540,800]:
 line(d,x-28,385,x-28,435,TEAL,4);dot(d,x-28,435,TEAL)
 line(d,x+28,385,x+28,427,BLUE,4);line(d,x+28,443,x+28,514,BLUE,4);dot(d,x+28,514,BLUE)
for x in [135,945]:
 line(d,x,435,x,450,WHITE,4);zigzag(d,x,450,499,WHITE);line(d,x,499,x,514,WHITE,4)
 dot(d,x,435,TEAL);dot(d,x,514,BLUE);tx(d,'120 Ω',x,536,29,WHITE,anchor='ma')
tx(d,'CAN_H',162,397,29,TEAL,True);tx(d,'CAN_L',254,530,29,BLUE,True)
tx(d,'Terminadores entre ambas líneas, solo en extremos físicos.',540,586,29,MUTED,anchor='ma',maxw=950)
tx(d,'Arbitraje no destructivo',60,681,43,TEAL,True)
tx(d,'Dos tramas de datos estándar · identificador de 11 bits',60,741,31,WHITE,maxw=960)
x0=286;dx=65
for i in range(11):
 x=x0+i*dx;tx(d,str(10-i),x,807,26,MUTED,anchor='ma')
 for r,bits in enumerate(CAN_BITS):
  y=854+r*74
  if i==CAN_DIFF:card(d,(x-27,y-9,x+27,y+50),fill=AMBER,outline=AMBER)
  tx(d,str(bits[i]),x,y,39,BG if i==CAN_DIFF else WHITE,True,anchor='ma')
for r,a in enumerate(CAN_IDS):tx(d,f'0x{a:03X}',64,855+r*74,38,TEAL if r==0 else BLUE,True)
tx(d,'0x120 gana: bit 3, 0 domina a 1.',540,1016,41,AMBER,True,anchor='ma',maxw=960)
rows(d,['Sin línea de reloj separada; bit timing común.','ID identifica al mensaje, no la dirección del nodo.','Industria y automoción; detección de errores.'],60,1103,33,54)
save(im,4)
print('CS011 4 PNG 1080×1350')
