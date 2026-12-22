"""Original Intellecta CS002; idealized op-amp schematics and equations.
Run with Python, Pillow and the shared style.py. No external graphics.
"""
from pathlib import Path
import sys,math
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from style import *
OUT=Path(__file__).resolve().parent
CS="CS002"
WIRE=MUTED; COMP=FG; SIG=TEAL; FB=BLUE
def wire(d,*pts,color=WIRE,w=3):
    d.line(pts,fill=color,width=w)
def dot(d,p,color=FG):
    x,y=p; d.ellipse((x-5,y-5,x+5,y+5),fill=color)
def resistor(d,a,b,name,side="up",color=COMP):
    x1,y1=a;x2,y2=b
    dx=x2-x1;dy=y2-y1;length=math.hypot(dx,dy);ux=dx/length;uy=dy/length;nx=-uy;ny=ux
    center=(x1+dx*.5,y1+dy*.5); hw=min(43,length*.31); hh=9
    vertices=[(center[0]+sign*hw*ux+normal*hh*nx,center[1]+sign*hw*uy+normal*hh*ny) for sign,normal in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    e1=(center[0]-hw*ux,center[1]-hw*uy); e2=(center[0]+hw*ux,center[1]+hw*uy)
    wire(d,a,e1,color=color);wire(d,e2,b,color=color); d.polygon(vertices,outline=color,fill=PANEL,width=3)
    if abs(dx)>abs(dy): text(d,(center[0],center[1]-28 if side=="up" else center[1]+24),name,23,color,True,"mm")
    else: text(d,(center[0]+23 if side=="right" else center[0]-23,center[1]),name,22,color,True,"lm" if side=="right" else "rm")
def capacitor(d,a,b,name,side="up",color=COMP):
    x1,y1=a;x2,y2=b;dx=x2-x1;dy=y2-y1;length=math.hypot(dx,dy);ux=dx/length;uy=dy/length;nx=-uy;ny=ux
    c=((x1+x2)/2,(y1+y2)/2);gap=11;half=19
    for s in [-1,1]:
      p=(c[0]+s*gap*ux,c[1]+s*gap*uy)
      wire(d,a if s==-1 else b,p,color=color)
      wire(d,(p[0]-half*nx,p[1]-half*ny),(p[0]+half*nx,p[1]+half*ny),color=color,w=4)
    if abs(dx)>abs(dy):text(d,(c[0],c[1]-32 if side=="up" else c[1]+31),name,23,color,True,"mm")
    else:text(d,(c[0]+30,c[1]),name,23,color,True,"lm")
def gnd(d,x,y):
    wire(d,(x,y),(x,y+10));wire(d,(x-13,y+10),(x+13,y+10));wire(d,(x-9,y+16),(x+9,y+16));wire(d,(x-4,y+22),(x+4,y+22))
def amp(d,x,y,signs=("-", "+"),supply=False):
    # ideal symbol: inputs upper and lower, output right; supply pins optional
    d.polygon([(x,y-48),(x,y+48),(x+116,y)],fill="#173B47",outline=FG,width=3)
    text(d,(x+13,y-24),"−" if signs[0]=="-" else "+",28,FG,True,"mm")
    text(d,(x+13,y+24),"+" if signs[1]=="+" else "−",28,FG,True,"mm")
    if supply:
        wire(d,(x+46,y-29),(x+46,y-55));text(d,(x+46,y-70),"+Vs",23,BLUE,True,"mm")
        wire(d,(x+46,y+29),(x+46,y+55));text(d,(x+46,y+70),"−Vs",23,BLUE,True,"mm")
    return (x,y-24),(x,y+24),(x+116,y)
def label(d,p,s,color=SIG,anchor="lm"):text(d,p,s,23,color,True,anchor)
def fb(d,n,o,upper,name="Rf",kind="R"):
    x,y=n; xo,yo=o
    wire(d,(x,y),(x,upper),color=FB)
    wire(d,(xo,yo),(xo,upper),color=FB)
    if kind=="R":resistor(d,(x,upper),(xo,upper),name,"up",FB)
    elif kind=="C":capacitor(d,(x,upper),(xo,upper),name,"up",FB)
    else:wire(d,(x,upper),(xo,upper),color=FB)
    dot(d,n,FB);dot(d,o,FB)
def schematic(d,kind,top):
    """Connected circuits, every branch ending at explicit node; no power pins in closed-loop examples."""
    y=top+112
    a,b,c=amp(d,330,y)
    o=(491,y); n=(276,y-24); wire(d,c,o,color=SIG)
    label(d,(o[0]+11,y),"Vo")
    if kind in ("inv","sum","integ","diff","trans"):
        wire(d,n,a)
        wire(d,b,(294,b[1]),(294,b[1]+30));gnd(d,294,b[1]+30)
        if kind=="sum":
            # two independent signals via resistors; meet at inverting node
            label(d,(80,y-48),"V1");label(d,(80,y+15),"V2")
            resistor(d,(122,y-48),(242,y-48),"R1",color=SIG);wire(d,(242,y-48),(276,y-48),n,color=SIG)
            resistor(d,(122,y+15),(242,y+15),"R2","down",SIG);wire(d,(242,y+15),(276,y+15),n,color=SIG)
            dot(d,(276,y-48));dot(d,(276,y+15));dot(d,n)
        elif kind=="trans":
            label(d,(86,n[1]-16),"Ii")
            arrow(d,(125,n[1]),n,SIG);dot(d,n)
        else:
            label(d,(79,n[1]),"Vi")
            if kind=="diff":capacitor(d,(124,n[1]),n,"C",color=SIG)
            else:resistor(d,(124,n[1]),n,"R1" if kind=="inv" else "R",color=SIG)
        fb(d,n,o,y-94,"C" if kind=="integ" else ("R" if kind in ("diff","trans") else "Rf"),"C" if kind=="integ" else "R")
    elif kind in ("noninv","follower"):
        label(d,(80,b[1]),"Vi")
        wire(d,(123,b[1]),b,color=SIG);wire(d,n,a)
        if kind=="noninv":
            # Rg on top-left horizontal branch; ground is distinct from Vi
            resistor(d,(140,n[1]),n,"Rg",color=FG);wire(d,(140,n[1]),(108,n[1]),(108,n[1]+3));gnd(d,108,n[1]+3)
            fb(d,n,o,y-94,"Rf","R")
        else:fb(d,n,o,y-85,kind="wire")
    elif kind=="difference":
        # matched ratios R2/R1 and R4/R3; R2 feedback; lower leg to 0
        label(d,(78,n[1]),"V1")
        resistor(d,(123,n[1]),n,"R1",color=SIG);wire(d,n,a);fb(d,n,o,y-94,"R2","R")
        m=(276,b[1]);label(d,(78,m[1]),"V2")
        resistor(d,(123,m[1]),m,"R3","down",SIG);wire(d,m,b)
        # resistor R4 below noninverting node, horizontal branch to ground right
        wire(d,m,(276,y+71))
        resistor(d,(276,y+71),(393,y+71),"R4","down")
        wire(d,(393,y+71),(414,y+71),(414,y+83));gnd(d,414,y+83);dot(d,m)
    elif kind=="cmp":
        label(d,(78,a[1]),"Vref");wire(d,(153,a[1]),a,color=SIG)
        label(d,(78,b[1]),"Vi");wire(d,(123,b[1]),b,color=SIG)
    else:raise ValueError(kind)
def card(d,top,bottom,title,kind,formula,extra,application,comment=None):
    box(d,(60,top,1020,bottom),title)
    schematic(d,kind,top+89)
    x=570;y=top+64
    for f in formula:
        if d.textlength(f,font(30,True))>425: raise ValueError(f)
        text(d,(x,y),f,30,TEAL,True);y+=40
    y=wrapped(d,(x,y+9),extra,420,25,FG,False,6)
    wrapped(d,(x,y+12),application,420,24,MUTED,False,5)
    if comment:wrapped(d,(85,bottom-57),comment,905,23,GOLD,False,3)
def plain(d,top,bottom,title,s,accent=TEAL):
    box(d,(60,top,1020,bottom),title,accent)
    return wrapped(d,(85,top+65),s,910,27,FG,False,6)

# P1 
im,d=page(CS,"Amplificadores operacionales","01: Ganancia y realimentación negativa",1,4,"ELECTRÓNICA")
box(d,(60,260,1020,520),"El modelo ideal")
a,b,c=amp(d,260,393,supply=True)
label(d,(82,a[1]),"V−");wire(d,(128,a[1]),a);label(d,(82,b[1]),"V+");wire(d,(128,b[1]),b);wire(d,c,(405,c[1]),color=SIG);label(d,(420,c[1]),"Vo")
text(d,(520,330),"Vo = Aol (V+ − V−)",32,TEAL,True)
wrapped(d,(520,375),"Con realimentación negativa y operación lineal: V+ ≈ V−; i+ ≈ i− ≈ 0.",466,26,FG)
wrapped(d,(520,456),"No vale si la salida satura.",466,25,GOLD,True)
card(d,537,891,"1: Amplificador inversor","inv",["Vo = −(Rf/R1) · Vi"],"Invierte polaridad. |Av| = Rf/R1.","Escalado, sensores, señal bipolar.")
card(d,909,1252,"2: Amplificador no inversor","noninv",["Vo = (1 + Rf/Rg) · Vi"],"Conserva polaridad; Av ≥ 1.","Sensores de alta impedancia.")
export(im,CS,1,OUT)
# P2
im,d=page(CS,"Buffer, suma y diferencia","02: Adaptación y combinación de señales",2,4,"ELECTRÓNICA")
card(d,259,573,"3: Seguidor de tensión","follower",["Vo = Vi"],"Ganancia unitaria ideal.","Aislar etapas sin cargar la fuente.")
card(d,590,913,"4: Sumador inversor","sum",["Vo = −Rf(V1/R1 + V2/R2)"],"Cada resistencia fija el peso.","Mezcla de señales o sumas analógicas.")
card(d,930,1252,"5: Amplificador diferencial","difference",["Vo = k(V2 − V1)","k = R2/R1 = R4/R3"],"Igualar las dos razones.","Medir diferencias respecto del ruido común.")
export(im,CS,2,OUT)
# P3
im,d=page(CS,"Integrar y derivar","03: Operaciones analógicas dependientes del tiempo",3,4,"ELECTRÓNICA")
card(d,259,639,"6: Integrador inversor","integ",["H(s) = −1/(R·C·s)","Vo(t) = Vo(0) − (1/RC)∫Vi dt"],"Integral entre 0 y t. C en la realimentación.","Rampas, PI y acondicionamiento.",None)
card(d,656,1035,"7: Derivador inversor","diff",["H(s) = −R·C·s","Vo = −R·C·dVi/dt"],"Capacitor en la entrada; mide rapidez de cambio.","Detección de flancos y componente D.",None)
box(d,(60,1052,1020,1252),"Implementación práctica",GOLD)
wrapped(d,(85,1111),"Integrador: resistor paralelo a C limita la ganancia de continua. Derivador: limitar banda con R serie a C y C paralelo a la realimentación; evita amplificar ruido de alta frecuencia.",905,25,FG,False,6)
export(im,CS,3,OUT)
# P4
im,d=page(CS,"Corriente, umbral y límites","04: Aplicaciones y restricciones reales",4,4,"ELECTRÓNICA")
card(d,259,583,"8: Convertidor corriente–tensión","trans",["Vo = −R · Ii"],"Ii positiva hacia nodo inversor.","Fotodiodos y medición de corrientes.")
card(d,600,923,"9: Comparador (sin realimentación)","cmp",["Vi > Vref → VOH","Vi < Vref → VOL"],"VOH: nivel alto; VOL: nivel bajo. Vi = Vref: indeterminado.","Umbrales. Preferí un comparador dedicado.")
box(d,(60,940,1020,1252),"Antes de montar un circuito",GOLD)
wrapped(d,(85,1005),"• Alimentación ±Vs o fuente simple con referencia adecuada. Los pines de alimentación se omiten en los esquemas 1–9.",900,25,FG,False,5)
wrapped(d,(85,1086),"• Comprobar rango de modo común de entrada, excursión de salida, corriente de carga, ancho de banda y slew rate.",900,25,FG,False,5)
wrapped(d,(85,1165),"• Saturación: la salida queda limitada por el dispositivo; no necesariamente llega a los rieles.",900,25,FG,False,5)
export(im,CS,4,OUT)
