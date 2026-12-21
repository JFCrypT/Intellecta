"""EP002. Respuesta exacta de un RC serie ideal a un escalón de 5 V."""
import math
import os
from pathlib import Path
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W,H,FPS=1080,1920,30
R,C,V=1000.,.001,5.
TAU=R*C
DURATION=36.
RAIZ=Path(__file__).resolve().parents[3]
GUION=RAIZ/"episodes/EP002/subtitles/guion.srt"
CUES=[(i*4.5,(i+1)*4.5," ".join(b.splitlines()[2:]))
      for i,b in enumerate(GUION.read_text(encoding="utf-8").strip().split("\n\n"))]
HEAD=[("¿POR QUÉ NO DE GOLPE?","UN CAPACITOR NO CAMBIA SU TENSIÓN INSTANTÁNEAMENTE"),
      ("CERRAMOS EL CIRCUITO","UNA FUENTE CONTINUA APLICA UN ESCALÓN"),
      ("CARGA EXPONENCIAL","LA TENSIÓN SE ACERCA A LA FUENTE"),
      ("CONSTANTE DE TIEMPO","τ = R · C"),
      ("UNA CONSTANTE","63,2 % DEL VALOR FINAL"),
      ("MENOS CORRIENTE","LA CARGA SE VA DESACELERANDO"),
      ("CINCO CONSTANTES","99,3 % DEL VALOR FINAL"),
      ("CONTROLÁ EL TIEMPO","MAYOR RESISTENCIA → CARGA MÁS LENTA")]
WHITE='#F5F2E9';TEAL='#24DCCC';AMBER='#FFB547';MUTED='#9CB5C0';DIM='#365560'

def tension(t,r=R,c=C,v=V):
    return v*(-np.expm1(-np.asarray(t)/(r*c)))

def corriente(t,r=R,c=C,v=V):
    return v/r*np.exp(-np.asarray(t)/(r*c))

@lru_cache(maxsize=30)
def fuente(s,bold=False):
    carpeta=Path(os.environ.get("INTELLECTA_FONT_DIR","/usr/share/fonts/opentype/inter"))
    return ImageFont.truetype(str(carpeta/("Inter-Bold.otf" if bold else "Inter-Regular.otf")),s)

def txt(d,xy,s,size=34,color=WHITE,bold=False,anchor="la"):
    d.text(xy,s,font=fuente(size,bold),fill=color,anchor=anchor)

def wrap(text,ancho,size):
    salida=[]; linea=""
    for palabra in text.split():
        nueva=(linea+" "+palabra).strip()
        if linea and fuente(size).getlength(nueva)>ancho:
            salida.append(linea);linea=palabra
        else:linea=nueva
    return salida+[linea]

def linea(d,p,color=DIM,width=4):
    d.line(p,fill=color,width=width,joint="curve")

def caja(d,b,color="#102B38",outline=DIM,r=15):
    d.rounded_rectangle(b,radius=r,fill=color,outline=outline,width=2)

def fondo():
    im=Image.new("RGB",(W,H),"#0C1F2B");d=ImageDraw.Draw(im)
    for x in range(78,1010,54):linea(d,[(x,466),(x,1015)],"#143442",1)
    for y in range(466,1015,54):linea(d,[(78,y),(1007,y)],"#143442",1)
    d.ellipse((74,105,102,133),fill=TEAL);linea(d,[(88,132),(88,150),(118,150)],TEAL)
    d.ellipse((112,144,124,156),fill=AMBER)
    txt(d,(140,111),"INTELLECTA",34,bold=True);txt(d,(1007,119),"02 / ELECTRÓNICA",25,MUTED,anchor="ra")
    linea(d,[(72,173),(1008,173)])
    txt(d,(72,1657),"MODELO IDEAL · SIMULACIÓN",23,MUTED)
    txt(d,(1008,1657),"EP. 002",23,MUTED,anchor="ra")
    return im

@lru_cache(maxsize=8)
def escena(i):
    im=fondo();d=ImageDraw.Draw(im)
    title,sub=HEAD[i];size=56
    while fuente(size,True).getlength(title)>936:size-=1
    txt(d,(72,218),title,size,bold=True)
    for n,x in enumerate(wrap(sub,920,32)):txt(d,(72,294+n*39),x,32,TEAL)
    caja(d,(72,384,1008,450))
    txt(d,(96,405),"CIRCUITO RC SERIE",28,bold=True)
    txt(d,(984,408),"5 V · 1 kΩ · 1000 µF",27,MUTED,anchor="ra")
    caja(d,(72,1440,950,1596),"#081923")
    lineas=wrap(CUES[i][2],815,43)
    for j,x in enumerate(lineas):
        txt(d,(511,1518+(j-(len(lineas)-1)/2)*48),x,43,anchor="mm")
    return im

def circuito(d,t,i,f):
    cerrado=i!=0
    col=TEAL if cerrado else DIM
    # Fuente a la izquierda, interruptor y R en el conductor superior,
    # capacitor a la derecha. Las placas están separadas (dieléctrico).
    for pts in ([(200,725),(200,575),(318,575)],[(400,575),(490,575)],
                [(700,575),(860,575),(860,755)],
                [(860,817),(860,960),(200,960),(200,805)]):
        linea(d,pts,col,6)
    # batería ideal
    linea(d,[(153,725),(247,725)],WHITE,8)
    linea(d,[(172,805),(228,805)],WHITE,8)
    txt(d,(126,721),"+",39,AMBER,True,anchor="mm")
    txt(d,(126,807),"−",39,MUTED,True,anchor="mm")
    txt(d,(200,855),"5 V",33,WHITE,True,anchor="mm")
    # interruptor
    d.ellipse((308,565,328,585),fill=WHITE);d.ellipse((390,565,410,585),fill=WHITE)
    linea(d,[(318,575),(400,575 if cerrado else 520)],AMBER if not cerrado else TEAL,7)
    txt(d,(360,518 if cerrado else 490),"S",29,MUTED,True,anchor="mm")
    # resistor
    zig=[(490,575)]+[(505+j*20,575+(20 if j%2==0 else -20)) for j in range(10)]+[(700,575)]
    linea(d,zig,WHITE,7);txt(d,(595,520),"R = 1 kΩ",32,WHITE,True,anchor="mm")
    # placas y carga
    linea(d,[(792,755),(928,755)],WHITE,10);linea(d,[(792,817),(928,817)],WHITE,10)
    txt(d,(860,703),"C = 1000 µF",32,WHITE,True,anchor="mm")
    carga=float(tension(t)/V) if cerrado else 0.
    if carga>0:
        for j in range(min(6,math.ceil(carga*6))):
            x=802+j*22
            txt(d,(x,737),"+",21,AMBER,True,anchor="mm")
            txt(d,(x,836),"−",21,TEAL,True,anchor="mm")
    txt(d,(860,890),f"{float(tension(t)) if cerrado else 0.:.2f} V",42,TEAL,True,anchor="mm")
    # Flecha de corriente convencional; no dibujar corriente a través de placas.
    amp=float(corriente(t)*1000) if cerrado else 0.
    if cerrado and amp>.06:
        pos=420+44*(f%1)
        linea(d,[(pos,627),(pos+54,627)],AMBER,max(2,int(2+amp)))
        d.polygon([(pos+54,627),(pos+39,618),(pos+39,636)],fill=AMBER)
    txt(d,(510,651),f"I = {amp:.2f} mA",30,AMBER,True,anchor="mm")
    caja(d,(285,848,765,910),"#102B38")
    txt(d,(525,879),f"t = {t:.2f} s  ·  τ = {TAU:.0f} s",32,TEAL,True,anchor="mm")
    if i==0:txt(d,(540,995),"CAPACITOR INICIALMENTE DESCARGADO",25,MUTED,anchor="mm")
    elif i==7:txt(d,(540,995),"COMPARACIÓN DE RESPUESTAS",25,MUTED,anchor="mm")
    else:txt(d,(540,995),"CORRIENTE CONVENCIONAL · FUENTE IDEAL",25,MUTED,anchor="mm")

def grafico(d,t,i):
    caja(d,(72,1052,1008,1401),"#0B202B")
    txt(d,(99,1072),"RESPUESTA TEMPORAL",27,MUTED,True)
    txt(d,(980,1070),"Vc / V",27,TEAL,True,anchor="ra")
    x0,x1,y0,y1=145,968,1320,1133
    for j in range(6):
        x=x0+(x1-x0)*j/5
        linea(d,[(x,y1),(x,y0)],"#26424E",2)
        txt(d,(x,y0+25),str(j),23,MUTED,anchor="mm")
    for val,lab in [(0,"0"),(1,"1")]:
        y=y0-(y0-y1)*val
        linea(d,[(x0,y),(x1,y)],DIM,2)
        txt(d,(x0-14,y),lab,23,MUTED,anchor="rm")
    txt(d,(978,1374),"t / τ (R)",23,MUTED,anchor="ra")
    def punto(u,z):return (x0+(x1-x0)*u/5,y0-(y0-y1)*z)
    xs=np.linspace(0,5,220); vals=tension(xs)/V
    linea(d,[punto(x,y) for x,y in zip(xs,vals)],"#345B61",3)
    if i==7:
        lenta=tension(xs,r=2*R)/V
        linea(d,[punto(x,y) for x,y in zip(xs,lenta)],AMBER,5)
        linea(d,[punto(x,y) for x,y in zip(xs,vals)],TEAL,5)
        txt(d,(260,1358),"R",24,TEAL,True)
        txt(d,(382,1358),"2R",24,AMBER,True)
    else:
        xx=np.linspace(0,t,100);vv=tension(xx)/V
        linea(d,[punto(x,y) for x,y in zip(xx,vv)],TEAL,6)
        px,py=punto(t,float(tension(t)/V));d.ellipse((px-7,py-7,px+7,py+7),fill=TEAL)
    if i==4:
        x,y=punto(1,1-math.exp(-1));linea(d,[(x0,y),(x,y),(x,y0)],AMBER,3)
        txt(d,(x+24,y-35),"63,2 %",31,AMBER,True)
    if i==6:
        txt(d,(715,1169),"A 5τ: 99,3 %",31,TEAL,True)

def frame(t):
    i=min(7,max(0,int(t/4.5)));f=min(1,max(0,(t-i*4.5)/4.5))
    tiempos=[(0,0),(0,.35),(.35,.8),(.8,1),(1,1),(1,2.5),(2.5,5),(5,5)]
    a,b=tiempos[i];ts=a+(b-a)*f
    im=escena(i).copy();d=ImageDraw.Draw(im)
    circuito(d,ts,i,f);grafico(d,ts,i)
    linea(d,[(72,1629),(1008,1629)],DIM,3)
    linea(d,[(72,1629),(72+936*min(t/DURATION,1),1629)],TEAL,5)
    return im
