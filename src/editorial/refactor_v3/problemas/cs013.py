from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
BG='#071A28';C='#35E4DE';A='#FFC66D';W='#F5F8FA';M='#9CB8C6';E='#315568';PN='#102B3B';G='#9DEB75';P='#F687BE'
def f(n,b=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
def tx(s,x,y,n=37,col=W,b=False,w=960):
 font=f(n,b)
 while d.textlength(s,font=font)>w:n-=1;font=f(n,b)
 d.text((x,y),s,font=font,fill=col)
def card(y,h,title,lines,col=C):
 d.rounded_rectangle((60,y,1020,y+h),radius=18,fill=PN,outline=E,width=2);tx(title,86,y+20,42,col,True,900)
 for i,l in enumerate(lines):tx(l,86,y+82+i*50,36,W,False,900)
def start(n,title,sub):
 global im,d
 im=Image.new('RGB',(1080,1350),BG);d=ImageDraw.Draw(im);tx('INTELLECTA',60,35,26,M,True);tx('REDES · CS013',820,35,26,M)
 tx(title,60,100,59,W,True);tx(sub,60,185,37,C);d.line((60,245,1020,245),fill=E,width=3)
 tx('TCP/IP',60,1290,26,M,True);tx(f'{n}/4',955,1290,26,M)
def end(n):Path('CS013').mkdir(exist_ok=True);im.save(f'CS013/CS013_{n:02}.png',optimize=True)
start(1,'TCP/IP: cuatro capas','Conjunto de protocolos para comunicar redes')
card(270,220,'4 · Aplicación',['Servicios a aplicaciones: HTTP, DNS, MQTT.','Datos / mensajes.'],C)
card(510,220,'3 · Transporte',['Extremo a extremo: TCP, UDP.','Segmentos TCP / datagramas UDP.'],G)
card(750,220,'2 · Internet',['Direccionamiento y encaminamiento: IP, ICMP.','Paquetes IP.'],A)
card(990,220,'1 · Acceso a red',['Entrega local: Ethernet, Wi-Fi.','Tramas / señales físicas.'],M);end(1)
start(2,'OSI frente a TCP/IP','Correspondencia funcional aproximada')
names=['7 Aplicación','6 Presentación','5 Sesión','4 Transporte','3 Red','2 Enlace','1 Física'];groups=[(0,2,'Aplicación'),(3,3,'Transporte'),(4,4,'Internet'),(5,6,'Acceso a red')]
tx('Modelo OSI',75,275,39,C,True);tx('Modelo TCP/IP',680,275,39,C,True,w=320)
for i,z in enumerate(names):
 y=350+i*95;d.rounded_rectangle((60,y,560,y+82),radius=12,fill=PN,outline=C,width=2);tx(z,84,y+22,37,W)
for i,j,n in groups:
 y1=350+i*95;y2=350+j*95+82;yc=(y1+y2)//2;d.rounded_rectangle((680,y1,1020,y2),radius=12,fill=PN,outline=A,width=3)
 tx(n,705,yc-22,36,W,w=290)
 for k in range(i,j+1):
  y=350+k*95+41;d.line((560,y,610,y,610,yc,680,yc),fill=M,width=2)
card(1050,175,'¿Dónde se cifra?',['TLS sobre transporte, IPsec en red, MACsec en enlace.']);end(2)
start(3,'Encapsulación de datos','Ejemplo: 100 bytes sobre TCP/IPv4/Ethernet II')
colors={'Datos':C,'TCP':G,'IP':A,'Eth':M,'FCS':P}
r=[('Datos',100,[('Datos',100)]),('Segmento TCP',120,[('TCP',20),('Datos',100)]),('Paquete IPv4',140,[('IP',20),('TCP',20),('Datos',100)]),('Trama Ethernet II',158,[('Eth',14),('IP',20),('TCP',20),('Datos',100),('FCS',4)])]
for i,(lab,tot,parts)in enumerate(r):
 y=275+i*130;tx(lab,65,y,33,W,True);tx(f'{tot} B',855,y,33,A,True,w=160)
 x=65
 for name,n in parts:
  width=n*5.85;d.rounded_rectangle((x,y+48,x+width,y+103),radius=4,outline=colors[name],fill=PN,width=2)
  if n>=14:tx(f'{name} {n}',x+4,y+62,24,colors[name],w=width-8)
  x+=width
 if tot==158:tx('FCS 4 B',900,y+105,25,P)
tx('Cabeceras mínimas; sin VLAN, preámbulo ni IFG.',65,815,34,M)
card(865,180,'TCP y UDP',['TCP: flujo fiable y ordenado; UDP: datagramas','sin garantía de entrega, orden o retransmisión.'])
card(1065,170,'En el receptor',['Desencapsulación inversa; TCP no conserva límites','de mensajes de aplicación. UDP: cabecera 8 B.']);end(3)
start(4,'De un host a otro','Ejemplo IPv4: dos redes, router, sin NAT')
d.rounded_rectangle((60,270,1020,560),radius=18,fill=PN,outline=E,width=2)
tx('LAN 1',250,315,31,C);tx('LAN 2',760,315,31,C)
for x,l,ip in [(80,'Host A','192.0.2.10/24'),(408,'Router','Encamina IP'),(737,'Host B','198.51.100.20/24')]:
 d.rounded_rectangle((x,370,x+245,460),radius=10,outline=A if l=='Router'else C,fill=BG,width=3);tx(l,x+15,380,35,W,w=220);tx(ip,x+15,425,27,M,w=220)
for x,z in [(325,408),(653,737)]:d.line((x,415,z,415),fill=A,width=4);d.polygon([(z,415),(z-12,409),(z-12,421)],fill=A)
tx('192.0.2.1',315,468,27,M);tx('198.51.100.1',635,468,27,M)
tx('IP origen 192.0.2.10; destino 198.51.100.20',80,515,33,W)
card(580,175,'1 · Host A',['Resuelve por ARP la MAC del gateway (si no en caché).'])
card(770,175,'2 · Router',['Extrae IP, consulta ruta y decrementa TTL.'])
card(960,175,'3 · Router a Host B',['Nueva trama; ARP para MAC destino si hace falta.'])
tx('MAC cambia por salto; IP/puertos se mantienen sin NAT.',65,1190,34,A,True);end(4)
