from pathlib import Path
import sys, ipaddress
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from style import *
def pill(d,r,label,c=TEAL,size=26):
    d.rounded_rectangle(r,radius=13,fill=BG,outline=c,width=2)
    text(d,((r[0]+r[2])/2,(r[1]+r[3])/2),label,size,c,True,"mm")
def fact(d,r,title,body,size=28):
    box(d,r,title)
    yy=wrapped(d,(r[0]+25,r[1]+65),body,r[2]-r[0]-50,size,FG,spacing=7)
    assert yy<r[3]+1,(title,yy,r)
# 01 layers
im,d=page("CS013","TCP/IP: las cuatro capas","Conjunto de protocolos para comunicar redes",1,4,"REDES")
layers=[("4","Aplicación","Servicios para aplicaciones","HTTP, DNS, MQTT","Datos / mensajes",TEAL),
("3","Transporte","Comunicación entre extremos","TCP, UDP","Segmento TCP / datagrama UDP",BLUE),
("2","Internet","Direccionamiento y encaminamiento","IP, ICMP","Paquete IP",GOLD),
("1","Acceso a red","Entrega en el enlace local","Ethernet, Wi-Fi","Trama / señal física",MUTED)]
for i,(n,title,desc,examples,pdu,c) in enumerate(layers):
    yy=260+i*224
    box(d,(60,yy,1020,yy+204))
    pill(d,(82,yy+24,146,yy+85),n,c,31)
    text(d,(172,yy+22),title,36,c,True)
    text(d,(172,yy+72),desc,28,FG)
    text(d,(172,yy+116),examples,27,FG,True)
    text(d,(172,yy+158),pdu,24,MUTED)
    if i<3:arrow(d,(99,yy+204),(99,yy+221),c,2,8)
text(d,(60,1180),"Modelo de 4 capas de la arquitectura Internet (RFC 1122).",25,MUTED)
text(d,(60,1221),"El modelo OSI tiene 7 capas: no son equivalentes una a una.",24,MUTED)
export(im,"CS013",1)
# 02 comparación de arquitecturas
im,d=page("CS013","OSI frente a TCP/IP","Comparación funcional aproximada, no igualdad exacta",2,4,"REDES")
box(d,(60,255,1020,1082),"Siete capas frente a cuatro")
text(d,(109,329),"Modelo OSI",30,TEAL,True)
text(d,(758,329),"TCP/IP",30,BLUE,True)
osi=[("7 Aplicación","Servicios al usuario"),("6 Presentación","Formato y representación"),("5 Sesión","Gestión del diálogo"),("4 Transporte","Extremo a extremo"),("3 Red","Encaminamiento lógico"),("2 Enlace","Tramas y acceso al medio"),("1 Física","Bits y señales")]
for i,(nombre,desc) in enumerate(osi):
    y=385+94*i
    d.rounded_rectangle((89,y,640,y+83),radius=10,fill=BG,outline=TEAL,width=2)
    text(d,(108,y+8),nombre,27,TEAL,True)
    text(d,(108,y+43),desc,23,FG)
for inicio,fin,nombre in [(0,2,"Aplicación"),(3,3,"Transporte"),(4,4,"Internet"),(5,6,"Acceso a red")]:
    y0=385+94*inicio;y1=385+94*fin+83
    d.rounded_rectangle((687,y0,990,y1),radius=10,fill=BG,outline=BLUE,width=2)
    text(d,(838,(y0+y1)/2),nombre,28,BLUE,True,"mm")
    for i in range(inicio,fin+1):
        arrow(d,(641,426+94*i),(682,426+94*i),MUTED,2,8)
fact(d,(60,1100,1020,1245),"¿Dónde se cifra?","Depende del protocolo: por ejemplo TLS sobre transporte, IPsec en red y MACsec en enlace.",24)
export(im,"CS013",2)
# 02 Encapsulation
im,d=page("CS013","Encapsulación de datos","Cada capa agrega su información de control",3,4,"REDES")
box(d,(60,255,1020,860),"Ejemplo: 100 B de datos en un segmento TCP")
# symbolic bars, proportions for clarity, not scaled
bars=[("Datos",[(100,"Datos",TEAL)],"100 B"),
("Segmento TCP",[(20,"TCP",BLUE),(100,"Datos",TEAL)],"120 B"),
("Paquete IPv4",[(20,"IP",GOLD),(20,"TCP",BLUE),(100,"Datos",TEAL)],"140 B"),
("Trama Ethernet II",[(14,"Eth.",MUTED),(20,"IP",GOLD),(20,"TCP",BLUE),(100,"Datos",TEAL),(4,"FCS",RED)],"158 B")]
for i,(label,fields,tot) in enumerate(bars):
    y=327+i*124
    text(d,(87,y),label,24,FG,True)
    text(d,(989,y),tot,24,TEAL,True,"ra")
    x=87
    # fixed label-readable minimum width, remaining scaled for payload
    ws={"Eth.":110,"IP":123,"TCP":134,"Datos":455,"FCS":102}
    for n,key,c in fields:
        w=ws[key]
        if key=="Datos" and len(fields)<=3:w=455
        d.rounded_rectangle((x,y+38,x+w-4,y+96),radius=10,fill=BG,outline=c,width=2)
        text(d,(x+(w-4)/2,y+43),key,22,c,True,"ma")
        text(d,(x+(w-4)/2,y+70),f"{n} B",19,FG,False,"ma")
        x+=w
    assert x<=1020
text(d,(86,823),"Cabeceras mínimas; sin VLAN, preámbulo ni intervalo entre tramas.",22,MUTED)
fact(d,(60,880,1020,1067),"TCP y UDP no son lo mismo","TCP ofrece un flujo fiable en orden; UDP entrega datagramas sin garantía propia de llegada, orden o retransmisión. Cabecera UDP: 8 B.",27)
fact(d,(60,1084,1020,1246),"En el receptor","Se verifica y desencapsula en orden inverso. TCP entrega un flujo de bytes, no conserva los límites de mensajes de la aplicación.",27)
export(im,"CS013",3)
# 03 flow
im,d=page("CS013","De un host a otro","Ejemplo IPv4: dos redes, un router y sin NAT",4,4,"REDES")
box(d,(60,255,1020,595),"Recorrido entre redes")
# endpoints and router
for rect,ttl,c in [((86,353,322,462),"Host A",TEAL),((404,353,676,462),"Router",GOLD),((758,353,994,462),"Host B",BLUE)]:
    d.rounded_rectangle(rect,radius=17,fill=BG,outline=c,width=3)
    text(d,((rect[0]+rect[2])/2,rect[1]+19),ttl,29,c,True,"ma")
text(d,(204,411),"192.0.2.10/24",24,FG,False,"ma")
text(d,(540,410),"Encamina por IP",23,FG,False,"ma")
text(d,(876,411),"198.51.100.20/24",21,FG,False,"ma")
arrow(d,(324,391),(401,391),TEAL,3);arrow(d,(679,391),(755,391),BLUE,3)
text(d,(365,320),"LAN 1",21,MUTED,True,"ma");text(d,(716,320),"LAN 2",21,MUTED,True,"ma")
text(d,(388,481),"192.0.2.1",22,GOLD,False,"ma");text(d,(694,481),"198.51.100.1",22,GOLD,False,"ma")
text(d,(90,528),"IP de origen: 192.0.2.10; IP de destino: 198.51.100.20",24,FG)
box(d,(60,614,1020,1048),"Tres pasos en el camino")
steps=[("1","Host A resuelve por ARP la MAC del router (gateway), porque la IP destino está fuera de su subred."),
("2","El router extrae el paquete, consulta su tabla de rutas y resta al menos uno al TTL."),
("3","El router genera otra trama para la segunda red y resuelve por ARP la MAC de Host B.")]
for i,(n,s) in enumerate(steps):
    yy=687+i*108
    pill(d,(85,yy,135,yy+52),n,TEAL,27)
    y=wrapped(d,(158,yy),s,830,26,FG,spacing=6)
    assert y<=yy+104
fact(d,(60,1067,1020,1246),"¿Qué cambia?","En este ejemplo: MAC de cada salto y TTL. Las IP de origen y destino permanecen. Los puertos TCP/UDP identifican extremos de transporte.",27)
export(im,"CS013",4)
# Verificaciones de tamaños y redes didácticas
assert 100+20==120 and 120+20==140 and 140+14+4==158
A=ipaddress.ip_interface("192.0.2.10/24");B=ipaddress.ip_interface("198.51.100.20/24")
assert A.network!=B.network and ipaddress.ip_address("192.0.2.1") in A.network and ipaddress.ip_address("198.51.100.1") in B.network
assert B.ip not in A.network
