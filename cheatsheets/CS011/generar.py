from pathlib import Path
import sys,math
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from style import *

def node(d,rect,title,sub=None):
    d.rounded_rectangle(rect,radius=15,outline=BORDER,fill=BG,width=3)
    text(d,((rect[0]+rect[2])/2,rect[1]+18),title,27,FG,True,"ma")
    if sub:text(d,((rect[0]+rect[2])/2,rect[1]+55),sub,21,MUTED,False,"ma")
def dot(d,x,y,color=TEAL): d.ellipse((x-5,y-5,x+5,y+5),fill=color)
def rvert(d,x,y1,y2,color=FG):
    a=y1+(y2-y1)*.24;b=y1+(y2-y1)*.76
    line(d,(x,y1),(x,a),color,3)
    pts=[(x,a)]
    for i in range(1,8):pts.append((x+(8 if i%2 else -8),a+(b-a)*i/8))
    pts.append((x,b));d.line(pts,fill=color,width=3)
    line(d,(x,b),(x,y2),color,3)
def digit_wave(d,values,x,y,dx,h,color=TEAL,idle=None):
    pts=[]
    if idle is not None:pts.append((x,y+(1-idle)*h))
    for i,val in enumerate(values):pts.extend([(x+i*dx,y+(1-val)*h),(x+(i+1)*dx,y+(1-val)*h)])
    d.line(pts,fill=color,width=4,joint="curve")
def fact(d,rect,title,body,size=28):
    box(d,rect,title)
    y=wrapped(d,(rect[0]+25,rect[1]+(56 if rect[3]-rect[1]<125 else 65)),body,rect[2]-rect[0]-50,size,FG,spacing=6)
    assert y<=rect[3]+1,(title,y,rect)
def label(d,x,y,s,c=FG,sz=24):text(d,(x,y),s,sz,c,False,"ma")
# UART
im,d=page("CS011","UART: serie asíncrona","Comparación de interfaces embebidas",1,4,"COMUNICACIONES")
box(d,(60,255,1020,577),"Punto a punto, dúplex completo")
node(d,(90,343,335,543),"Dispositivo A","MCU")
node(d,(745,343,990,543),"Dispositivo B","Módulo UART")
for y,l,r,col,reverse in [(420,"TX","RX",TEAL,False),(475,"RX","TX",BLUE,True),(525,"GND","GND",MUTED,None)]:
    text(d,(321,y-12),l,22,col,True,"ra");text(d,(760,y-12),r,22,col,True)
    if reverse is None:line(d,(335,y),(745,y),col,3)
    elif reverse:arrow(d,(745,y),(335,y),col,3)
    else:arrow(d,(335,y),(745,y),col,3)
box(d,(60,598,1020,922),"Trama 8N1: ejemplo 0xA5")
bits=[0,1,0,1,0,0,1,0,1,1]
x=143;dx=78;y=716;h=62
label(d,94,y-6,"1",MUTED);label(d,94,y+h-8,"0",MUTED)
digit_wave(d,bits,x,y,dx,h,TEAL,idle=1)
for i,b in enumerate(bits):
    xx=x+(i+.5)*dx
    label(d,xx,665,("Inicio" if i==0 else "Fin" if i==9 else f"b{i-1}"),MUTED,20)
    label(d,xx,799,str(b),FG,24)
text(d,(89,855),"Inicio = 0;   datos LSB primero;   parada = 1",25,MUTED)
fact(d,(60,943,1020,1104),"Sin reloj compartido","Ambos equipos configuran igual baud rate y formato. Ejemplo: 9600 baud, 8N1 (960 bytes/s sin pausas).",27)
fact(d,(60,1120,1020,1251),"Aplicación","Consola de depuración, GPS o módulo Bluetooth. Verificá niveles: UART TTL no es RS-232.",26)
export(im,"CS011",1)
# SPI
im,d=page("CS011","SPI: serie síncrona","Comparación de interfaces embebidas",2,4,"COMUNICACIONES")
box(d,(60,255,1020,607),"Un controlador y un periférico")
node(d,(90,340,320,578),"Controlador","MCU")
node(d,(760,340,990,578),"Periférico","Ej. memoria")
for i,(s,col,rev) in enumerate([("SCLK",GOLD,False),("MOSI",TEAL,False),("MISO",BLUE,True),("CS_n",FG,False),("GND",MUTED,None)]):
    yy=405+38*i
    if rev is None:line(d,(320,yy),(760,yy),col,3)
    elif rev:arrow(d,(760,yy),(320,yy),col,3)
    else:arrow(d,(320,yy),(760,yy),col,3)
    d.rectangle((486,yy-13,594,yy+13),fill=PANEL)
    label(d,540,yy-12,s,col,22)
box(d,(60,627,1020,973),"Reloj y datos: modo 0 (ejemplo)")
x=234;dx=156;top=711;h=36
for k,(name,vals,c) in enumerate([("SCLK",[0,1]*4,GOLD),("MOSI",[1,1,0,0,1,1,1,1],TEAL),("CS_n",[0]*8,FG)]):
    yy=top+k*72
    text(d,(90,yy+9),name,25,c,True)
    digit_wave(d,vals,x,yy,dx/2,h,c,idle=1 if k==2 else None)
    end=x+4*dx
    if k==0:
        # Complete the last falling edge and return to CPOL=0 before deselection.
        line(d,(end,yy),(end,yy+h),c,4)
        line(d,(end,yy+h),(end+52,yy+h),c,4)
    elif k==1:
        line(d,(end,yy),(end+52,yy),c,4)
    else:
        line(d,(end,yy+h),(end+32,yy+h),c,4)
        line(d,(end+32,yy+h),(end+32,yy),c,4)
        line(d,(end+32,yy),(end+52,yy),c,4)
for i in range(4):
    xx=x+(i+.5)*dx
    d.line((xx,698,xx,822),fill=BORDER,width=2)
    label(d,xx,682,"↑",GOLD,23)
text(d,(88,938),"↑ muestreo en flanco ascendente; CPOL = 0, CPHA = 0",23,MUTED)
fact(d,(60,993,1020,1144),"Selección y simultaneidad","CS_n selecciona un dispositivo (activo bajo). MOSI y MISO permiten transmitir y recibir a la vez.",26)
fact(d,(60,1160,1020,1250),"Aplicación","Pantallas, ADC y memorias. Sin direccionamiento estándar.",25)
export(im,"CS011",2)
# I2C
im,d=page("CS011","I²C: bus direccionado","Comparación de interfaces embebidas",3,4,"COMUNICACIONES")
box(d,(60,255,1020,658),"Dos líneas compartidas, con pull-up")
# bus, vertical taps and visible junction dots
text(d,(89,401),"SDA",24,TEAL,True);text(d,(89,466),"SCL",24,GOLD,True)
line(d,(176,413),(975,413),TEAL,4);line(d,(176,478),(975,478),GOLD,4)
line(d,(350,345),(640,345),FG,3);text(d,(495,307),"VDD",26,FG,True,"ma")
rvert(d,350,345,413,TEAL);dot(d,350,413,TEAL);text(d,(363,364),"Rp",20,TEAL)
rvert(d,640,345,398,GOLD);line(d,(640,398),(640,478),GOLD,3)
# crossing of SCL resistor vertical and upper SDA rail no junction dot; mask visible bridge
d.rectangle((634,405,646,421),fill=PANEL);line(d,(628,413),(652,413),TEAL,4)
dot(d,640,478,GOLD);text(d,(655,365),"Rp",20,GOLD)
for x,name,sub in [(225,"MCU","Controlador"),(510,"Sensor","Dir. 0x48"),(810,"EEPROM","Dir. 0x50")]:
    node(d,(x-102,527,x+102,622),name,sub)
    line(d,(x-32,413),(x-32,527),TEAL,3);dot(d,x-32,413,TEAL)
    d.rectangle((x-38,472,x-26,484),fill=PANEL);line(d,(x-44,478),(x-20,478),GOLD,4)
    line(d,(x+32,478),(x+32,527),GOLD,3);dot(d,x+32,478,GOLD)
    label(d,x-47,500,"D",TEAL,18);label(d,x+47,500,"C",GOLD,18)
text(d,(90,632),"Cruce sin punto = sin unión. Masa común omitida.",19,MUTED)
box(d,(60,670,1020,985),"Ejemplo simplificado de escritura")
# frame sequence
xs=[85,172,401,489,620,865];ws=[75,216,75,119,229,120]
names=["S","Dirección","W","ACK","Dato + ACK","P"];cols=[GOLD,TEAL,BLUE,FG,TEAL,GOLD]
for xx,ww,n,c in zip(xs,ws,names,cols):
    d.rounded_rectangle((xx,749,xx+ww,817),radius=11,fill=BG,outline=c,width=2)
    label(d,xx+ww/2,770,n,c,24)
text(d,(90,837),"S = START;   W = 0;   ACK = confirmación;   P = STOP",23,MUTED)
wrapped(d,(90,895),"SDA cambia con SCL bajo, excepto START y STOP. Durante SCL alto el dato se mantiene estable.",897,25,FG,spacing=6)
fact(d,(60,1004,1020,1135),"Arbitraje y direccionamiento","Bus síncrono de drenador abierto. Cada línea requiere pull-up. Múltiples dispositivos y controladores.",26)
fact(d,(60,1153,1020,1251),"Aplicación","Sensores, RTC, EEPROM. Direcciones usuales de 7 bits.",25)
export(im,"CS011",3)
# CAN
im,d=page("CS011","CAN: bus diferencial","Comparación de interfaces embebidas",4,4,"COMUNICACIONES")
box(d,(60,255,1020,644),"CAN de alta velocidad: línea terminada")
x1,x2=135,945;yh,yl=439,499
line(d,(x1,yh),(x2,yh),TEAL,4);line(d,(x1,yl),(x2,yl),BLUE,4)
for xx in (x1,x2):
    rvert(d,xx,yh,yl,FG);dot(d,xx,yh,TEAL);dot(d,xx,yl,BLUE)
label(d,135,512,"120 Ω",FG,23);label(d,945,512,"120 Ω",FG,23)
text(d,(162,yh-25),"CAN_H",22,TEAL,True);text(d,(225,yl+9),"CAN_L",22,BLUE,True)
for xx,title in [(280,"Nodo A"),(540,"Nodo B"),(800,"Nodo C")]:
    node(d,(xx-105,336,xx+105,412),title)
    line(d,(xx-24,412),(xx-24,yh),TEAL,3);dot(d,xx-24,yh,TEAL)
    line(d,(xx+24,412),(xx+24,yl),BLUE,3)
    d.rectangle((xx+18,yh-6,xx+30,yh+6),fill=PANEL);line(d,(xx+13,yh),(xx+35,yh),TEAL,4)
    dot(d,xx+24,yl,BLUE)
wrapped(d,(88,565),"Cada nodo usa un transceptor. Los terminadores conectan ambas líneas, solo en los extremos físicos.",904,26,FG,spacing=6)
box(d,(60,665,1020,969),"Arbitraje no destructivo")
text(d,(90,735),"Dos tramas estándar de datos compiten (ID de 11 bits):",25,FG)
for n,id_,c in [(0,0x120,TEAL),(1,0x128,BLUE)]:
    yy=788+n*55
    text(d,(90,yy),f"0x{id_:03X}",30,c,True)
    for i,b in enumerate(f"{id_:011b}"):
        xx=250+i*64
        if i==7:
            d.rounded_rectangle((xx-12,yy-5,xx+36,yy+40),radius=6,fill=GOLD)
            text(d,(xx+12,yy),b,27,BG,True,"ma")
        else:text(d,(xx+12,yy),b,27,FG,False,"ma")
text(d,(90,917),"Gana 0x120: en la primera diferencia, 0 domina a 1.",25,GOLD,True)
fact(d,(60,987,1020,1139),"Sin línea de reloj separada","Todos los nodos configuran el bit timing. El identificador corresponde al mensaje, no a la dirección del nodo.",26)
fact(d,(60,1157,1020,1251),"Aplicación","Redes industriales y automoción; detección de errores.",25)
export(im,"CS011",4)
assert [int(b) for b in f"{0xA5:08b}"[::-1]]==bits[1:9]
assert 9600/(1+8+1)==960
a,b=f"{0x120:011b}",f"{0x128:011b}"
assert next(i for i,(x,y) in enumerate(zip(a,b)) if x!=y)==7 and a[7]=="0" and b[7]=="1"
