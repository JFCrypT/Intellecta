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
    if kind=="R":resistor(d,(x,upper),(xo,upper),name,"up" if upper<y else "down",FB)
    elif kind=="C":capacitor(d,(x,upper),(xo,upper),name,"up" if upper<y else "down",FB)
    else:wire(d,(x,upper),(xo,upper),color=FB)
    dot(d,n,FB);dot(d,o,FB)
def schematic(d,kind,top,practico=False):
    """Connected circuits, every branch ending at explicit node; no power pins in closed-loop examples."""
    y=top+112+(40 if kind=="sumnon" else 0)
    a,b,c=amp(d,330,y,("+","-") if kind=="sumnon" else ("-","+"))
    o=(491,y); n=(276,y-24); wire(d,c,o,color=SIG)
    label(d,(o[0]+11,y),"Vo")
    if kind in ("inv","sum","integ","diff","trans"):
        wire(d,n,a)
        wire(d,b,(294,b[1]))
        if practico:
            resistor(d,(294,b[1]),(294,b[1]+75),"R3","left");gnd(d,294,b[1]+75)
        else:
            wire(d,(294,b[1]),(294,b[1]+30));gnd(d,294,b[1]+30)
        if kind=="sum":
            # two independent signals via resistors; meet at inverting node
            label(d,(80,y-48),"V1");label(d,(80,y+15),"V2");label(d,(80,y+74),"V3")
            resistor(d,(122,y-48),(242,y-48),"R1",color=SIG);wire(d,(242,y-48),(276,y-48),n,color=SIG)
            resistor(d,(122,y+15),(242,y+15),"R2","down",SIG);wire(d,(242,y+15),(276,y+15),n,color=SIG)
            resistor(d,(122,y+74),(242,y+74),"R3","down",SIG);wire(d,(242,y+74),(276,y+74),(276,y+15),n,color=SIG)
            dot(d,(276,y-48));dot(d,(276,y+15));dot(d,n)
        elif kind=="trans":
            label(d,(86,n[1]-16),"Ii")
            arrow(d,(125,n[1]),n,SIG);dot(d,n)
        else:
            label(d,(79,n[1]),"Vi")
            if kind=="diff":capacitor(d,(124,n[1]),n,"C",color=SIG)
            else:resistor(d,(124,n[1]),n,"R1" if kind=="inv" or practico else "R",color=SIG)
        fb(d,n,o,y-94,"C" if kind=="integ" else ("R" if kind in ("diff","trans") else ("R2" if kind=="inv" else "Rf")),"C" if kind=="integ" else "R")
    elif kind=="sumnon":
        m=(276,a[1]);wire(d,m,a)
        for k,yy in enumerate((y-120,y-60,y)):
            label(d,(80,yy),f"V{k+1}");resistor(d,(122,yy),(242,yy),f"R{k+1}","up",SIG)
            wire(d,(242,yy),(260,yy),(260,m[1]),m,color=SIG);dot(d,(260,yy))
        dot(d,(260,m[1]));n=(276,b[1]);wire(d,n,b)
        resistor(d,(140,n[1]),n,"R4","down",color=FG);wire(d,(140,n[1]),(108,n[1]));gnd(d,108,n[1])
        fb(d,n,o,y+94,"Rf","R")
    elif kind in ("noninv","follower"):
        label(d,(80,b[1]),"Vi")
        wire(d,(123,b[1]),b,color=SIG);wire(d,n,a)
        if kind=="noninv":
            # Rg on top-left horizontal branch; ground is distinct from Vi
            resistor(d,(140,n[1]),n,"R1",color=FG);wire(d,(140,n[1]),(108,n[1]),(108,n[1]+3));gnd(d,108,n[1]+3)
            fb(d,n,o,y-94,"R2","R")
        else:fb(d,n,o,y-85,kind="wire")
    elif kind=="difference":
        # matched ratios R2/R1 and R4/R3; R2 feedback; lower leg to 0
        label(d,(78,n[1]),"V1")
        resistor(d,(123,n[1]),n,"R1",color=SIG);wire(d,n,a);fb(d,n,o,y-94,"R2","R")
        m=(276,b[1]);label(d,(78,m[1]),"V2")
        resistor(d,(123,m[1]),m,"R1","down",SIG);wire(d,m,b)
        # resistor R4 below noninverting node, horizontal branch to ground right
        wire(d,m,(276,y+71))
        resistor(d,(276,y+71),(393,y+71),"R2","down")
        wire(d,(393,y+71),(414,y+71),(414,y+83));gnd(d,414,y+83);dot(d,m)
    elif kind in ("cmp","cmpinv"):
        label(d,(78,a[1]),"Vi" if kind=="cmpinv" else "Vref");wire(d,(153,a[1]),a,color=SIG)
        label(d,(78,b[1]),"Vref" if kind=="cmpinv" else "Vi");wire(d,(153,b[1]),b,color=SIG)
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
im,d=page(CS,"Amplificadores operacionales","01: Ganancia y realimentación negativa",1,7,"ELECTRÓNICA")
box(d,(60,260,1020,520),"El modelo ideal")
a,b,c=amp(d,260,393,supply=True)
label(d,(82,a[1]),"V−");wire(d,(128,a[1]),a);label(d,(82,b[1]),"V+");wire(d,(128,b[1]),b);wire(d,c,(405,c[1]),color=SIG);label(d,(420,c[1]),"Vo")
text(d,(520,330),"Vo = Aol (V+ − V−)",32,TEAL,True)
wrapped(d,(520,375),"Con realimentación negativa y operación lineal: V+ ≈ V−; i+ ≈ i− ≈ 0.",466,26,FG)
wrapped(d,(520,456),"No vale si la salida satura.",466,25,GOLD,True)
card(d,537,891,"1: Amplificador inversor","inv",["Vo = −(R2/R1) · Vi"],"Invierte polaridad. |Av| = R2/R1; Zin ≈ R1.","Escalado, sensores, señal bipolar.")
card(d,909,1252,"2: Amplificador no inversor","noninv",["Vo = (1 + R2/R1) · Vi"],"Conserva polaridad; Av ≥ 1.","Sensores de alta impedancia.")
export(im,CS,1,OUT)
# P2
im,d=page(CS,"Sumadores inversor y no inversor","02: Combinación lineal de señales",2,7,"ELECTRÓNICA")
card(d,259,705,"3: Sumador inversor","sum",["Vo = −Rf · S","S = V1/R1 + V2/R2 + V3/R3"],"Cada resistencia fija el peso. Si R1 = R2 = R3 = Rf, Vo = −(V1+V2+V3).","Caso promedio negativo: R1 = R2 = R3 = 3Rf.")
card(d,725,1252,"4: Sumador no inversor","sumnon",["Vo = (1 + Rf/R4) · S/G","G = 1/R1 + 1/R2 + 1/R3"],"S: suma ponderada anterior. Si R1 = R2 = R3, la entrada + es el promedio.","Si Rf=0 y R1=R2=R3, Vo=(V1+V2+V3)/3.")
export(im,CS,2,OUT)
# P3
im,d=page(CS,"Buffer y diferencial","03: Impedancia y tensión diferencial",3,7,"ELECTRÓNICA")
card(d,259,700,"5: Seguidor de tensión","follower",["Vo = Vi"],"Rf = 0 y Ri abierto en el no inversor. Ganancia unitaria.","Aislamiento, adaptación de impedancias y refuerzo de corriente.")
card(d,720,1252,"6: Amplificador diferencial","difference",["Vo = (R2/R1) · (V2 − V1)"],"Las parejas R1 y R2 deben estar ajustadas.","Rechazo de la señal común, limitado por tolerancias y CMRR.")
export(im,CS,3,OUT)
# P4
im,d=page(CS,"Integrar y derivar","04: Operaciones analógicas dependientes del tiempo",4,7,"ELECTRÓNICA")
card(d,259,639,"7: Integrador inversor","integ",["H(s) = −1/(R·C·s)","Vo(t) = Vo(0) − (1/RC)∫Vi dt"],"Integral entre 0 y t. C en la realimentación.","Rampas, PI y acondicionamiento.",None)
card(d,656,1035,"8: Derivador inversor","diff",["H(s) = −R·C·s","Vo = −R·C·dVi/dt"],"Capacitor en la entrada; mide rapidez de cambio.","Detección de flancos y componente D.",None)
box(d,(60,1052,1020,1252),"Implementación práctica",GOLD)
wrapped(d,(85,1111),"Integrador: R2 en paralelo con C limita la ganancia de continua. Derivador: R1 en serie con C limita la ganancia a frecuencias altas.",905,25,FG,False,6)
export(im,CS,4,OUT)

# P5
im,d=page(CS,"Integrador y derivador reales","05: Limitar ganancia fuera de la banda útil",5,7,"ELECTRÓNICA")
box(d,(60,260,1020,730),"Integrador práctico")
schematic(d,"integ",385,practico=True)
# diagram feedback C from n->o at top; second resistor in parallel
y=497;n=(276,y-24);o=(491,y);yy=355
wire(d,n,(276,yy),color=FB);wire(d,o,(491,yy),color=FB);dot(d,(276,403),FB);dot(d,(491,403),FB);resistor(d,(276,yy),(491,yy),"R2",color=FB)
text(d,(570,343),"H(s) = −R2/R1",30,TEAL,True)
text(d,(570,387),"           ÷ (1 + R2Cs)",30,TEAL,True)
wrapped(d,(570,445),"fc = 1/(2πR2C). Si f muy superior a fc, integra; si f muy inferior a fc, amplifica con ganancia −R2/R1.",420,26)
wrapped(d,(85,650),"Criterio de diseño: R2·C ≥ T/10. R3 = R1 || R2 (compensa corrientes de polarización). T: período de entrada.",900,26,MUTED)
box(d,(60,750,1020,1252),"Derivador práctico")
y=970;a,b,c=amp(d,330,y);n=(276,y-24);o=(491,y);wire(d,c,o,color=SIG);label(d,(o[0]+10,y),"Vo");wire(d,n,a)
wire(d,b,(294,b[1]));resistor(d,(294,b[1]),(294,b[1]+75),"R3","left");gnd(d,294,b[1]+75)
label(d,(76,n[1]),"Vi");resistor(d,(120,n[1]),(201,n[1]),"R1",color=SIG);capacitor(d,(201,n[1]),n,"C","down",SIG);fb(d,n,o,y-94,"R2","R")
text(d,(570,835),"H(s) = −R2Cs",30,TEAL,True);text(d,(570,877),"           ÷ (1 + R1Cs)",30,TEAL,True)
wrapped(d,(570,928),"fc = 1/(2πR1C). Si f muy inferior a fc, deriva; si f muy superior a fc, amplifica con ganancia −R2/R1.",420,26)
wrapped(d,(85,1148),"R1·C < T/10. R3 = R1 || R2 según el esquema. En CC, con C abierto, R3 ≈ R2 compensa corrientes de polarización.",900,25,MUTED)
export(im,CS,5,OUT)

im,d=page(CS,"Comparadores","06: Operación sin lazo negativo",6,7,"ELECTRÓNICA")
card(d,259,700,"9: Comparador no inversor","cmp",["Vi > Vref → +Vsat","Vi < Vref → −Vsat"],"Si Vref = 0, detecta paso por cero.","En igualdad, el estado depende del dispositivo.")
card(d,720,1252,"10: Comparador inversor","cmpinv",["Vi < Vref → +Vsat","Vi > Vref → −Vsat"],"Con Vref ajustable cambia el umbral.","Compare señales triangulares para generar PWM. Preferir comparador dedicado.")
export(im,CS,6,OUT)

im,d=page(CS,"Instrumentación y límites","07: Acondicionamiento diferencial y parámetros reales",7,7,"ELECTRÓNICA")
box(d,(60,260,1020,800),"Amplificador de instrumentación")
# Top and bottom noninverting amplifiers, coupled at inverting input.
a,b,c=amp(d,300,420,("+","-"));e,f,g=amp(d,300,630,("-","+"))
label(d,(86,a[1]),"V1");wire(d,(130,a[1]),a,color=SIG);label(d,(86,f[1]),"V2");wire(d,(130,f[1]),f,color=SIG)
n1=(240,b[1]);n2=(240,e[1]);wire(d,n1,b);wire(d,n2,e);wire(d,n1,(192,n1[1]));wire(d,n2,(192,n2[1]));resistor(d,(192,n1[1]),(192,n2[1]),"Rg","left",FG);dot(d,n1);dot(d,n2)
o1=(446,c[1]);o2=(446,g[1]);wire(d,c,o1);wire(d,g,o2);fb(d,n1,o1,477,"R2");fb(d,n2,o2,566,"R2")
a3,b3,c3=amp(d,755,526);x=(704,a3[1]);z=(704,b3[1]);wire(d,o1,(480,o1[1]),(480,x[1]));resistor(d,(480,x[1]),x,"R1");wire(d,x,a3);wire(d,o2,(480,o2[1]),(480,z[1]));resistor(d,(480,z[1]),z,"R1");wire(d,z,b3)
o3=(900,c3[1]);wire(d,c3,o3,color=SIG);label(d,(912,c3[1]),"Vo");fb(d,x,o3,405,"R1")
wire(d,z,(704,665));resistor(d,(704,665),(704,720),"R1","right");gnd(d,704,720);dot(d,z)
text(d,(85,750),"Vo = (1 + 2R2/Rg) · (V2 − V1)",31,TEAL,True)
box(d,(60,812,1020,1252),"Modelo ideal y operación real",GOLD)
wrapped(d,(85,876),"Ideal: impedancia de entrada infinita, impedancia de salida nula, ganancia y ancho de banda infinitos. En lazo negativo y región lineal: V+ ≈ V−; i+, i− ≈ 0.",905,26)
text(d,(85,1019),"SR ≥ 2πfVp  ;  BW ≈ 0,35/tr",33,TEAL,True)
wrapped(d,(85,1075),"Para una senoide se exige SR ≥ 2πfVp. SR: pendiente máxima de salida. tr: tiempo de subida (10–90 %), relación aproximada de polo dominante. Verificar saturación, modo común, carga y alimentación simétrica o referencia adecuada. Pines de alimentación omitidos en los circuitos de aplicación.",905,26)
export(im,CS,7,OUT)
