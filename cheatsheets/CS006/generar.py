"""CS006: PID y Ziegler–Nichols. Láminas 1080×1350 vectoriales/código, v1."""
from pathlib import Path
import sys
import math
import numpy as np
from PIL import ImageDraw
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from style import *
CS="CS006"; TOTAL=3

def centered(d,xy,s,size=30,color=FG,bold=False):
    text(d,xy,s,size,color,bold,"mm")

def label(d,x,y,s,size=27,color=MUTED,bold=False):
    text(d,(x,y),s,size,color,bold)

def formula(d,x,y,s,size=34,color=FG):
    text(d,(x,y),s,size,color,True)

def source(d,y,s):
    text(d,(63,y),s,23,MUTED)

def mkpage(title,sub,idx): return page(CS,title,sub,idx,TOTAL,"CONTROL")
def save(im,i): return export(im,CS,i)

def fmt(x,n=3):
    return f"{x:.{n}f}".replace(".",",")

# Valores EP030: dos modelos distintos, ambas ganancias estáticas normalizadas.
T=math.e**2/2; L=(9-math.e**2)/2
K1=1.2*T/L; Ti1=2*L; Td1=.5*L
Ku=10.; dt=.005; peaks=(599,978,1357,1735,2114)
Tu=(peaks[-1]-peaks[0])*dt/4; K2=.6*Ku; Ti2=Tu/2; Td2=Tu/8

def y_open(t):return 1-np.exp(-t)*(1+t+t*t/2)
def y_closed(kp,t):
    poles=np.roots([1,6,11,6*(1+kp)])
    res=6*kp/(poles*(3*poles*poles+12*poles+11))
    return kp/(1+kp)+np.sum(res[:,None]*np.exp(poles[:,None]*t),axis=0).real

def table(d,rect,rows,widths,head,fontsize=27):
    x0,y0,x1,y1=rect
    edges=np.r_[x0,x0+np.cumsum(widths)]
    assert edges[-1]==x1
    rh=(y1-y0)/len(rows)
    for i,row in enumerate(rows):
        y=int(y0+i*rh)
        if i==0:
            d.rounded_rectangle((x0,y,x1,int(y+rh)),12,fill="#164249")
        elif i==len(rows)-1:
            d.rounded_rectangle((x0,y,x1,int(y+rh)),10,fill="#173D47")
        for j,cell in enumerate(row):
            centered(d,((edges[j]+edges[j+1])/2,y+rh/2),str(cell),fontsize,TEAL if i==0 else FG,i==0 or i==len(rows)-1)
        if i>0:
            line(d,(x0,y),(x1,y),BORDER,2)

def page1():
    im,d=mkpage("Controlador PID","Tres acciones; dos formas de escribir sus ganancias",1)
    box(d,(60,258,1020,455),"REALIMENTACIÓN NEGATIVA")
    y=360
    label(d,82,y-42,"r(t)",27)
    arrow(d,(88,y),(190,y),BLUE)
    d.ellipse((190,y-27,244,y+27),outline=FG,width=3)
    centered(d,(217,y),"+",32,FG,True)
    label(d,188,y+30,"−",27,FG,True)
    arrow(d,(244,y),(349,y),BLUE)
    label(d,273,y-42,"e(t)",27,BLUE)
    for a,b,ttl,c in [(350,550,"PID",TEAL),(665,865,"Planta",BLUE)]:
        d.rounded_rectangle((a,y-36,b,y+36),14,fill=BG,outline=c,width=3)
        centered(d,((a+b)/2,y),ttl,30,c,True)
    arrow(d,(550,y),(665,y),BLUE)
    label(d,575,y-42,"u(t)",27,BLUE)
    arrow(d,(865,y),(987,y),BLUE)
    label(d,916,y-42,"y(t)",27)
    line(d,(933,y),(933,y+70),MUTED,3)
    line(d,(933,y+70),(217,y+70),MUTED,3)
    arrow(d,(217,y+70),(217,y+27),MUTED,3)
    d.ellipse((927,y-6,939,y+6),fill=BLUE)
    box(d,(60,477,1020,755),"FORMA PARALELA")
    formula(d,85,532,"u = Kp·e + Ki·∫e dt + Kd·de/dt",40)
    for y,h,v,c in [(610,"P","Responde al error presente",TEAL),(651,"I","Acumula error para corregir sesgo",GOLD),(692,"D","Actúa sobre la tasa de cambio",BLUE)]:
        d.rounded_rectangle((85,y-4,130,y+34),8,fill=c)
        centered(d,(107,y+15),h,28,BG,True)
        label(d,149,y,v,28,FG)
    box(d,(60,776,1020,974),"FORMA IDEAL (ESTÁNDAR)")
    formula(d,85,832,"u = Kp·[e + (1/Ti)·∫e dt + Td·de/dt]",36)
    formula(d,85,904,"Ki = Kp/Ti",37,TEAL)
    formula(d,605,904,"Kd = Kp·Td",37,TEAL)
    box(d,(60,994,1020,1228),"UNIDADES Y LÍMITES")
    y=1049
    y=wrapped(d,(85,y),"e = r − y. Kp: [u]/[e]; Ki: [u]/([e]·s); Kd: [u]·s/[e]. Ti y Td: segundos.",890,28,FG,False,7)
    y=wrapped(d,(85,y+12),"En práctica: limitar salida, integrar con anti-windup y filtrar la derivada. Verificar estabilidad y unidades.",890,28,MUTED,False,7)
    source(d,1240,"Forma ideal y reglas: Ogata, 5.ª edición, § 8-2.")
    return save(im,1)

def open_graph(d):
    # Plot with actual tangency and intercepts: t 0..8; y 0..1.1.
    x0,x1=140,970; y0,y1=555,334
    xx=lambda t: x0+(x1-x0)*t/8
    yy=lambda v: y0-(y0-y1)*v/1.10
    for val in (0,.5,1):
        y=yy(val); line(d,(x0,y),(x1,y),BORDER,2)
        text(d,(x0-15,y),fmt(val,1),23,MUTED,False,"rm")
    for t in (0,2,4,6,8):
        x=xx(t); line(d,(x,y0),(x,y1),BORDER,2)
        centered(d,(x,y0+20),str(t),22,MUTED)
    arrow(d,(x0,y0),(x1+10,y0),MUTED,3,10)
    arrow(d,(x0,y0),(x0,y1-5),MUTED,3,10)
    label(d,83,310,"y",23,MUTED)
    label(d,937,581,"t [s]",22,MUTED)
    ts=np.linspace(0,8,320)
    d.line([(xx(t),yy(float(y_open(t)))) for t in ts],fill=TEAL,width=5,joint="curve")
    slope=2*math.exp(-2); yt=float(y_open(2))
    line(d,(xx(L),yy(0)),(xx(L+T),yy(1)),GOLD,4)
    for t,v in [(L,0),(2,yt),(L+T,1)]:
        d.ellipse((xx(t)-6,yy(v)-6,xx(t)+6,yy(v)+6),fill=GOLD)
    text(d,(xx(2)+10,yy(yt)-26),"Inflexión",23,GOLD,True)
    # Baseline dimensions (not time tick at L)
    for a,b,lbl in [(0,L,"L"),(L,L+T,"T")]:
        y=610; line(d,(xx(a),y),(xx(b),y),GOLD,2)
        for z in (a,b): line(d,(xx(z),y-7),(xx(z),y+7),GOLD,2)
        centered(d,((xx(a)+xx(b))/2,y+18),lbl,22,GOLD,True)
    label(d,640,312,"Respuesta",22,TEAL,True)
    label(d,797,312,"Tangente",22,GOLD,True)

def page2():
    im,d=mkpage("Ziegler–Nichols: método 1","Curva de reacción en lazo abierto",2)
    box(d,(60,258,1020,655),"ESCALÓN UNITARIO → PLANTA ESTABLE")
    open_graph(d)
    box(d,(60,672,1020,887),"REGLAS DE AJUSTE (GANANCIA ESTÁTICA = 1)")
    table(d,(85,738,995,874),[["Tipo","Kp","Ti","Td"],["P","T/L","∞","0"],["PI","0,9·T/L","L/0,3","0"],["PID","1,2·T/L","2·L","0,5·L"]],[200,280,225,205],True,25)
    box(d,(60,905,1020,1230),"EJEMPLO SIMULADO: G(s) = 1/(s+1)³")
    label(d,85,961,"L: 0,805 s     T: 3,695 s",29,FG,True)
    label(d,85,1004,"1. Trazá la tangente en el punto de inflexión.",27,FG)
    label(d,85,1043,"2. L y T son intervalos aparentes de la curva.",27,FG)
    formula(d,85,1090,f"Kp: {fmt(K1)}   Ti: {fmt(Ti1)} s   Td: {fmt(Td1)} s",31,TEAL)
    formula(d,85,1139,f"Ki: {fmt(K1/Ti1)} s⁻¹     Kd: {fmt(K1*Td1)} s",31,TEAL)
    wrapped(d,(85,1181),"Si no aparece una curva en S, esta regla no aplica.",885,26,GOLD,True)
    source(d,1241,"Ogata, 5.ª ed., tabla 8-1; variables normalizadas.")
    return save(im,2)

def closed_graph(d):
    x0,x1=137,969; y0,y1=558,362
    ts=np.linspace(0,9,300)
    ys1=y_closed(6,ts); ys2=y_closed(Ku,ts)
    vmin=0; vmax=1.80
    xx=lambda t:x0+(x1-x0)*t/9
    yy=lambda v:y0-(y0-y1)*(v-vmin)/(vmax-vmin)
    for val in (0,0.5,1,1.5):
        y=yy(val);line(d,(x0,y),(x1,y),BORDER,2)
        text(d,(x0-15,y),fmt(val,1),23,MUTED,False,"rm")
    for val in (0,2,4,6,8):
        x=xx(val);line(d,(x,y0),(x,y1),BORDER,2)
        centered(d,(x,y0+20),str(val),22,MUTED)
    arrow(d,(x0,y0),(x1+10,y0),MUTED,3,10)
    arrow(d,(x0,y0),(x0,y1-7),MUTED,3,10)
    d.line([(xx(t),yy(v)) for t,v in zip(ts,ys1)],fill=BLUE,width=4,joint="curve")
    d.line([(xx(t),yy(v)) for t,v in zip(ts,ys2)],fill=GOLD,width=5,joint="curve")
    label(d,83,310,"y",23,MUTED)
    label(d,939,585,"t [s]",22,MUTED)
    label(d,472,311,"Kp = 6: amortiguada",22,BLUE,True)
    label(d,709,311,"Ku = 10: sostenida",22,GOLD,True)
    p1,p2=peaks[0]*dt,peaks[1]*dt
    for tp in (p1,p2):
        v=float(y_closed(Ku,np.array([tp]))[0]); x=xx(tp); y=yy(v)
        d.ellipse((x-6,y-6,x+6,y+6),fill=GOLD)
        line(d,(x,y-7),(x,yy(1.77)),GOLD,2)
    line(d,(xx(p1),yy(1.77)),(xx(p2),yy(1.77)),GOLD,3)
    centered(d,((xx(p1)+xx(p2))/2,yy(1.77)-16),"Tu",22,GOLD,True)
    label(d,150,597,"Aumentá sólo Kp hasta el límite de oscilación sostenida.",24,FG)

def page3():
    im,d=mkpage("Ziegler–Nichols: método 2","Ganancia última en lazo cerrado: Ki = Kd = 0 al ensayar",3)
    box(d,(60,258,1020,655),"CONTROL PROPORCIONAL PURO; LAZO UNITARIO")
    closed_graph(d)
    box(d,(60,672,1020,887),"REGLAS: MEDIR Ku Y Tu ANTES DE AJUSTAR")
    table(d,(85,738,995,874),[["Tipo","Kp","Ti","Td"],["P","0,5·Ku","∞","0"],["PI","0,45·Ku","Tu/1,2","0"],["PID","0,6·Ku","Tu/2","Tu/8"]],[200,280,225,205],True,25)
    box(d,(60,905,1020,1230),"EJEMPLO SIMULADO: G(s) = 6/[(s+1)(s+2)(s+3)]")
    label(d,85,960,"Ku: 10     Tu: 1,89375 s (cinco picos)",29,FG,True)
    formula(d,85,1007,f"Kp: {fmt(K2)}   Ti: {fmt(Ti2)} s   Td: {fmt(Td2)} s",31,TEAL)
    formula(d,85,1056,f"Ki: {fmt(K2/Ti2)} s⁻¹     Kd: {fmt(K2*Td2)} s",31,TEAL)
    wrapped(d,(85,1103),"Si no hay oscilación sostenida, no aplica. Es un punto de partida, no una garantía de estabilidad.",885,27,GOLD,True)
    wrapped(d,(85,1180),"No provocar oscilaciones en una planta real sin evaluación de seguridad.",885,23,MUTED)
    source(d,1241,"Ogata, 5.ª ed., tabla 8-2; variables normalizadas.")
    return save(im,3)

def main():
    for p in (page1(),page2(),page3()): print(p)

if __name__=="__main__": main()
