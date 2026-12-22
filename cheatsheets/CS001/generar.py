from pathlib import Path
import sys, math, json, hashlib
import numpy as np
from scipy import signal
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from style import *
OUT=Path(__file__).resolve().parent
CS="CS001"; TOTAL=10
WIRE=FG
# Original schematic primitives. Resistor rectangular (IEC); capacitor plates.
def wire(d,*p,color=WIRE,w=4):d.line(p,fill=color,width=w)
def node(d,x,y):d.ellipse((x-5,y-5,x+5,y+5),fill=TEAL)
def lab(d,x,y,s,size=26,color=MUTED,anchor="mm"):text(d,(x,y),s,size,color,anchor=anchor)
def ground(d,x,y):
    wire(d,(x,y),(x,y+12));wire(d,(x-15,y+12),(x+15,y+12));wire(d,(x-10,y+19),(x+10,y+19));wire(d,(x-5,y+26),(x+5,y+26))
def rh(d,x1,x2,y,s=None):
    c=(x1+x2)/2; w=min(42,(x2-x1)*.29)
    wire(d,(x1,y),(c-w,y));wire(d,(c+w,y),(x2,y))
    d.rectangle((c-w,y-10,c+w,y+10),outline=FG,width=4)
    if s:lab(d,c,y-28,s)
def rv(d,x,y1,y2,s=None,side=1):
    c=(y1+y2)/2; h=min(37,(y2-y1)*.3)
    wire(d,(x,y1),(x,c-h));wire(d,(x,c+h),(x,y2))
    d.rectangle((x-10,c-h,x+10,c+h),outline=FG,width=4)
    if s:lab(d,x+side*18,c,s,24,anchor="lm" if side==1 else "rm")
def ch(d,x1,x2,y,s=None):
    c=(x1+x2)/2
    wire(d,(x1,y),(c-8,y));wire(d,(c+8,y),(x2,y))
    wire(d,(c-8,y-23),(c-8,y+23));wire(d,(c+8,y-23),(c+8,y+23))
    if s:lab(d,c,y-37,s)
def cv(d,x,y1,y2,s=None,side=1):
    c=(y1+y2)/2
    wire(d,(x,y1),(x,c-8));wire(d,(x,c+8),(x,y2))
    wire(d,(x-23,c-8),(x+23,c-8));wire(d,(x-23,c+8),(x+23,c+8))
    if s:lab(d,x+side*33,c,s,24,anchor="lm" if side==1 else "rm")
def op(d,x,y,w=120,h=114,invfirst=False):
    # left x, center y; two input pin endpoints x,y±h/4
    d.polygon([(x,y-h/2),(x,y+h/2),(x+w,y)],outline=TEAL,width=4)
    lab(d,x+21,y-h/4,"−" if invfirst else "+",24,FG)
    lab(d,x+21,y+h/4,"+" if invfirst else "−",24,FG)
    return (x,y-h/4),(x,y+h/4),(x+w,y)
def follower(d,x,y,rx=None):
    p,m,o=op(d,x,y)
    a=o[0]+35
    wire(d,o,(a,y),(a,y+92),(x-30,y+92),(x-30,m[1]),m)
    node(d,a,y);wire(d,(a,y),(a+30,y))
    return p,(a+30,y)
def gbox(d,xy,title,body,color=TEAL):
    box(d,xy,title,color)
    y=xy[1]+67
    y=wrapped(d,(xy[0]+25,y),body,xy[2]-xy[0]-50,29,FG,spacing=8)
    assert y<=xy[3]-8,(title,y,xy)
def plot(d,rect,curves,xlim=(-2,2),ylim=(-80,5),xlabel="f / f₀",ticks=(-2,-1,0,1,2),ylabel=True,leg=True):
    x0,y0,x1,y1=rect
    # axes and grid
    for y in [0,-20,-40,-60,-80,-100,-10,-30,-50,-5,-4,-3,-2,-1]:
        if ylim[0]<=y<=ylim[1]:
            # fewer ticks for wide range
            if ylim[1]-ylim[0]>=50 and y not in [0,-20,-40,-60,-80,-100]: continue
            if 15<=ylim[1]-ylim[0]<50 and y not in [0,-10,-20,-30,-40,-50]: continue
            yy=y1-(y-ylim[0])/(ylim[1]-ylim[0])*(y1-y0)
            wire(d,(x0,yy),(x1,yy),color=BORDER,w=2)
            if ylabel:lab(d,x0-9,yy,str(y),22,anchor="rm")
    for t in ticks:
        xx=x0+(t-xlim[0])/(xlim[1]-xlim[0])*(x1-x0)
        wire(d,(xx,y0),(xx,y1),color=BORDER,w=2)
        lab(d,xx,y1+22,{ -3:"0,001",-2:"0,01",-1:"0,1",0:"1",1:"10",2:"100",3:"1000"}.get(t,f"{10**t:.2g}".replace(".",",")),21)
    wire(d,(x0,y0),(x0,y1),(x1,y1),color=MUTED,w=3)
    if ylabel:lab(d,x0-30,y0-18,"dB",22)
    lab(d,x1,y1+51,xlabel,22,anchor="rm")
    f=np.logspace(*xlim,501); s=1j*f
    for fn,color,label in curves:
        mag=np.clip(20*np.log10(np.maximum(np.abs(fn(s)),1e-10)),*ylim)
        xx=x0+(np.log10(f)-xlim[0])/(xlim[1]-xlim[0])*(x1-x0); yy=y1-(mag-ylim[0])/(ylim[1]-ylim[0])*(y1-y0)
        d.line(list(zip(xx,yy)),fill=color,width=5)
    if leg:
        x=x0+10
        for _,col,label in curves:
            wire(d,(x,y0-30),(x+26,y0-30),color=col,w=5);lab(d,x+33,y0-30,label,23,FG,"lm");x+=int(d.textlength(label,font=font(23)))+60
def pg(i,title,sub):return page(CS,title,sub,i,TOTAL,"ELECTRÓNICA")
def save(im,i):export(im,CS,i,OUT)
# 1 overview
im,d=pg(1,"Filtros activos","Qué dejan pasar, cómo se construyen y por qué")
for i,(title,color,fn,detail) in enumerate([
    ("Pasa bajos",TEAL,lambda s:1/(1+s),"Conserva bajas f."),
    ("Pasa altos",BLUE,lambda s:s/(1+s),"Conserva altas f."),
    ("Pasa banda",GOLD,lambda s:s/(s*s+s+1),"Conserva una banda."),
    ("Rechaza banda",RED,lambda s:(s*s+1)/(s*s+s+1),"Atenúa una banda."),
]):
    X=60+(i%2)*490;Y=270+(i//2)*335
    box(d,(X,Y,X+470,Y+315),title,color)
    # qualitative normalized real functions
    f=np.logspace(-2,2,240);v=np.abs(fn(1j*f));v=np.clip(v,0,1.01)
    x0,y0,x1,y1=X+55,Y+78,X+445,Y+218
    for yy in [y0,y1]:wire(d,(x0,yy),(x1,yy),color=BORDER,w=2)
    wire(d,(x0,y0),(x0,y1),(x1,y1),color=MUTED,w=3)
    lab(d,x0-9,y0,"1",21,anchor="rm");lab(d,x0-9,y1,"0",21,anchor="rm")
    d.line(list(zip(np.linspace(x0,x1,len(f)),y1-v*(y1-y0))),fill=color,width=5)
    lab(d,x1,y1+23,"f (log)",22,anchor="rm")
    text(d,(X+24,Y+269),detail,28,FG)
gbox(d,(60,955,1020,1240),"Tres decisiones distintas","TIPO: qué frecuencias pasan. ORDEN: polos (tras simplificar); banda y rechazo clásicos requieren ≥2. APROXIMACIÓN: Butterworth o Chebyshev I.")
save(im,1)
# 2 first-order LP & HP actual buffer schematics
im,d=pg(2,"Primer orden: la clave es C","i = C·dv/dt: su impedancia baja cuando aumenta la frecuencia")
for high,Y,col,title in [(False,260,TEAL,"Pasa bajos RC + buffer"),(True,730,BLUE,"Pasa altos RC + buffer")]:
    box(d,(60,Y,1020,Y+450),title,col)
    yy=Y+135
    lab(d,112,yy-30,"Vᵢ",27,FG);wire(d,(115,yy),(190,yy))
    (ch if high else rh)(d,190,405,yy,"C" if high else "R")
    wire(d,(405,yy),(590,yy))
    node(d,480,yy)
    (rv if high else cv)(d,480,yy,yy+130,"R" if high else "C",side=-1)
    ground(d,480,yy+130)
    p,o=follower(d,590,yy+28.5);assert p[1]==yy
    lab(d,o[0]+15,o[1]-24,"Vₒ",27,FG)
    formula="H(s) = sRC / (1 + sRC)" if high else "H(s) = 1 / (1 + sRC)"
    text(d,(85,Y+310),formula,33,col,True)
    body="Baja f: C serie casi abierto; R fija Vₒ ≈ 0. Alta f: C conduce y Vₒ ≈ Vᵢ." if high else "Baja f: C deriva poca corriente. Alta f: su baja impedancia reduce Vₒ respecto de tierra de señal."
    assert wrapped(d,(85,Y+361),body,910,27,FG,spacing=5)<Y+448
text(d,(75,1201),"|Zc| = 1 / (2πfC)  ;  f₀ = 1 / (2πRC)",32,GOLD,True)
text(d,(75,1241),"R = 15,915 kΩ; C = 10 nF → 1 kHz, −3 dB; 20 dB/década.",24,MUTED)
save(im,2)
# 3/4 unity-gain Sallen-Key
for i,high,col,title in [(3,False,TEAL,"Pasa bajos de segundo orden"),(4,True,BLUE,"Pasa altos de segundo orden")]:
    im,d=pg(i,title,"Sallen–Key con buffer de ganancia unitaria")
    box(d,(60,270,1020,700),"Esquema real (A.O. ideal)",col)
    yy=462;x1=130;xA=360;xB=610
    lab(d,108,yy-29,"Vᵢ",26,FG)
    (ch if high else rh)(d,x1,xA,yy,"C" if high else "R")
    (ch if high else rh)(d,xA,xB,yy,"C" if high else "R")
    p,o=follower(d,700,yy+28.5);wire(d,(xB,yy),p)
    node(d,xA,yy);node(d,xB,yy)
    # feedback from junction A to output, above.
    wire(d,(xA,yy),(xA,375));(rh if high else ch)(d,xA,885,375,"Rf" if high else "Cf")
    wire(d,(885,375),(885,o[1]),o);node(d,885,o[1]);wire(d,(885,o[1]),(956,o[1]));lab(d,970,o[1]-27,"Vₒ",28,FG)
    # shunt to ground away from negative feedback.
    (rv if high else cv)(d,xB,yy,yy+124,"Rg" if high else "Cg",side=-1);ground(d,xB,yy+124)
    text(d,(88,655),"La rama superior vuelve a la salida, no a tierra.",27,MUTED)
    box(d,(60,725,1020,963),"Función de transferencia",col)
    text(d,(84,797),"p = s / ω₀     ω₀ = 2πf₀",29,FG)
    text(d,(84,842),"H(p) = "+("p²" if high else "1")+" / (p² + p/Q + 1)",40,col,True)
    fform="f₀ = 1/[2πC√(Rg·Rf)]     Q = ½√(Rg/Rf)" if high else "f₀ = 1/[2πR√(Cg·Cf)]     Q = ½√(Cf/Cg)"
    text(d,(84,906),fform,28,FG)
    box(d,(60,988,1020,1245),"Ejemplo Butterworth: 1 kHz",GOLD)
    body="C = 10 nF en serie (ambos).\nRg = 22,508 kΩ; Rf = 11,254 kΩ." if high else "R = 15,915 kΩ (ambos).\nCg = 7,071 nF; Cf = 14,142 nF."
    wrapped(d,(85,1057),body,910,30,FG,spacing=7)
    text(d,(85,1150),"Q ≈ 0,7071; a 1 kHz, −3,01 dB.",30,col,True)
    text(d,(85,1201),"Pendiente asintótica: 40 dB/década de atenuación.",26,MUTED)
    save(im,i)
# 5 state variable circuit exact node labels. Three op amps in panels.
im,d=pg(5,"Pasa banda: variable de estado","Tres A.O. conectados; los rótulos H, B y L son nodos comunes")
# summer H
box(d,(60,262,1020,653),"A₁: sumador de entradas",TEAL)
p,m,o=op(d,650,430,120,114,invfirst=True)
# p is inverting upper. L input branch from above (via resistor)
rh(d,120,475,p[1]);lab(d,379,p[1]+22,"R",24);wire(d,(475,p[1]),p);lab(d,105,p[1]-2,"Vᵢ",26,FG,"rm")
rh(d,120,475,367,"R")
wire(d,(475,367),(475,p[1]));node(d,475,p[1]);lab(d,105,367,"L",28,FG,"rm")
# feedback from output on upper tier, return to same inverting node.
wire(d,(520,p[1]),(520,348));rh(d,520,835,348,"R");wire(d,(835,348),(835,o[1]),o);node(d,520,p[1]);node(d,835,o[1]);wire(d,(835,o[1]),(940,o[1]));lab(d,952,o[1],"H",27,FG,"lm")
# plus divider
rh(d,120,430,m[1],"2R");wire(d,(430,m[1]),m);lab(d,105,m[1],"B",26,FG,"rm")
node(d,430,m[1]);rv(d,430,m[1],m[1]+105,"R");ground(d,430,m[1]+105)
text(d,(555,548),"H = B − Vᵢ − L",31,TEAL,True)
text(d,(555,593),"Q = 1 en este ejemplo",23,MUTED)
def integrator(d,Y,name,inp,out):
    box(d,(60,Y,1020,Y+235),name,BLUE)
    p,m,o=op(d,620,Y+136,110,98,invfirst=True)
    rh(d,155,470,p[1],"R");wire(d,(470,p[1]),p);lab(d,130,p[1],inp,27,FG,"rm")
    wire(d,(490,p[1]),(490,Y+72));ch(d,490,800,Y+72,"C");wire(d,(800,Y+72),(800,o[1]),o);node(d,490,p[1]);node(d,800,o[1]);wire(d,(800,o[1]),(910,o[1]));lab(d,932,o[1],out,27,FG)
    wire(d,m,(590,m[1]),(590,Y+186));ground(d,590,Y+186)
    text(d,(85,Y+190),f"{out} = −{inp} / (sRC)",26,BLUE,True)
integrator(d,675,"A₂: integrador inversor","H","B")
integrator(d,932,"A₃: integrador inversor","B","L")
text(d,(78,1190),"R = 10 kΩ; C = 10 nF → f₀ ≈ 1,592 kHz.",29,GOLD,True)
text(d,(78,1232),"B es la salida pasa banda; H y L se usan en la 06.",25,MUTED)
save(im,5)
# 6 notch and transfers
im,d=pg(6,"Rechaza banda: suma de H y L","Con el mismo filtro de la lámina anterior, agregá un cuarto A.O.")
box(d,(60,262,1020,630),"A₄: sumador inversor",RED)
p,m,o=op(d,650,430,120,114,invfirst=True)
rh(d,130,475,p[1]);lab(d,379,p[1]+22,"R",24);wire(d,(475,p[1]),p);lab(d,105,p[1],"H",27,FG,"rm")
rh(d,130,475,367,"R");wire(d,(475,367),(475,p[1]));node(d,475,p[1]);lab(d,105,367,"L",27,FG,"rm")
wire(d,(520,p[1]),(520,348));rh(d,520,835,348,"R");wire(d,(835,348),(835,o[1]),o);node(d,520,p[1]);node(d,835,o[1]);wire(d,(835,o[1]),(940,o[1]));lab(d,952,o[1],"N",27,FG,"lm")
wire(d,m,(610,m[1]),(610,532));ground(d,610,532)
text(d,(100,562),"N = −(H + L)",37,RED,True)
text(d,(625,570),"R = 10 kΩ",26,MUTED)
box(d,(60,652,1020,1245),"Respuestas de segundo orden",GOLD)
text(d,(85,715),"p = s/ω₀  ;  D = p² + p/Q + 1",30,FG,True)
text(d,(85,759),"B/Vᵢ = p/D     N/Vᵢ = (p² + 1)/D",33,FG)
text(d,(85,806),"Caso Q = 1: f₀ = 1,592 kHz; ancho −3 dB = f₀.",26,MUTED)
plot(d,(150,909,978,1103),[(lambda p:p/(p*p+p+1),GOLD,"Pasa banda"),(lambda p:(p*p+1)/(p*p+p+1),RED,"Rechazo")],ylim=(-40,2))
text(d,(85,1204),"La muesca ideal en f₀ es cero; tolerancias limitan la real.",25,MUTED)
save(im,6)
# 7 cascade LP HP unity gain Butterworth
def qs_butter(n):return sorted(1/(2*np.sin((2*k+1)*np.pi/(2*n))) for k in range(n//2))
im,d=pg(7,"Del orden 2 al 4 y al 8","Butterworth pasa bajos / pasa altos, f₀ = 1 kHz")
box(d,(60,264,1020,520),"Cascada: salida de una etapa → entrada de otra",TEAL)
def chain(d,y,n,qs):
    x0=125; bw=153;gap=35
    lab(d,87,y,"Vᵢ",23,FG)
    for j,q in enumerate(qs):
        x=x0+j*(bw+gap)
        arrow(d,(x-26,y),(x,y),TEAL,3,9)
        d.rounded_rectangle((x,y-36,x+bw,y+36),radius=10,outline=TEAL,width=3)
        lab(d,x+bw/2,y-14,f"H{j+1}",23,FG)
        lab(d,x+bw/2,y+16,f"Q={q:.3f}".replace(".",","),22,TEAL)
    arrow(d,(x+bw,y),(x+bw+42,y),TEAL,3,9);lab(d,x+bw+54,y,"Vₒ",22,FG,"lm")
chain(d,365,4,qs_butter(4));chain(d,462,8,qs_butter(8))
box(d,(60,545,1020,929),"Ejemplo de componentes: pasa bajos (lámina 03)",GOLD)
text(d,(86,610),"R = 15,915 kΩ (ambos); C = 10 nF de referencia.",26,FG)
text(d,(86,650),"Cg = C / (2Q)     Cf = 2QC",32,GOLD,True)
rows=[(4,q) for q in qs_butter(4)]+[(8,q) for q in qs_butter(8)]
for j,(n,q) in enumerate(rows):
    yy=723+j*29
    for x,t in zip([98,285,509,762],[str(n),f"{q:.4f}",f"{10/(2*q):.3f}",f"{20*q:.3f}"]):text(d,(x,yy),t.replace(".",","),25,FG)
for x,t in zip([98,285,509,762],["Orden","Q","Cg (nF)","Cf (nF)"]):text(d,(x,686),t,25,TEAL,True)
box(d,(60,952,1020,1244),"Para pasa altos (lámina 04)",BLUE)
text(d,(85,1018),"C = 10 nF (ambos); R = 15,915 kΩ de referencia.",26,FG)
text(d,(85,1062),"Rg = 2QR     Rf = R / (2Q)",32,BLUE,True)
wrapped(d,(85,1110),"Usá los mismos Q de la tabla. Htotal = H₁·H₂·…; orden 4: 80 dB/década; orden 8: 160 dB/década en la zona de atenuación asintótica.",908,27,FG,spacing=6)
save(im,7)
# 8 transform BP notch tables
im,d=pg(8,"Cascada pasa banda / rechazo","El prototipo pasa bajos de orden n se transforma en orden 2n")
box(d,(60,264,1020,518),"Ejemplo Butterworth: f inferior = 500 Hz, f superior = 2 kHz",TEAL)
text(d,(85,335),"f₀ = √(fL·fH) = 1 kHz  ;  Δf = 1,5 kHz",30,FG,True)
text(d,(85,381),"Prototipo normalizado: p → (s²+ω₀²)/(Δω·s)",28,GOLD)
text(d,(85,425),"Pasa banda: expresión anterior. Rechazo: su recíproca.",27,FG)
text(d,(85,470),"Δω = 2πΔf; cada sección tiene sus propios fᵢ y Qᵢ.",26,MUTED)
box(d,(60,540,1020,904),"Paso 1: polos de las secciones (mismo denominador)",TEAL)
rows=[]
for n in (2,4):
    _,pp,_=signal.butter(n,[.5,2],"bandpass",analog=True,output="zpk")
    rows.extend((2*n, abs(x)*1000, abs(x)/(-2*x.real)) for x in sorted([p for p in pp if p.imag>0],key=abs))
for x,t in zip([100,320,665],["Orden final","fᵢ (Hz)","Qᵢ"]):text(d,(x,610),t,28,TEAL,True)
for j,(n,fi,q) in enumerate(rows):
    yy=653+j*39
    for x,t in zip([100,320,665],[str(n),f"{fi:.2f}".replace(".",","),f"{q:.4f}".replace(".",",")]):text(d,(x,yy),t,29,FG)
box(d,(60,928,1020,1244),"Paso 2: implementá y conectá las etapas",GOLD)
wrapped(d,(85,994),"Cada etapa usa A₁–A₃ (pág. 05): R = 10 kΩ; C = 1/(2πRfᵢ). Cambiá 2R del divisor B por (3Qᵢ − 1)R; A₂/A₃ comparten R y C.",910,28,FG,spacing=6)
wrapped(d,(85,1135),"Para cada orden, conectá las 2 o 4 secciones por sus salidas. La lámina 09 define qué salida y cómo ajustar ganancia.",910,27,GOLD,spacing=6)
save(im,8)
# 9 BP/notch cascades verification
im,d=pg(9,"Cascada: ganancia y muescas","Sin estos ajustes, apilar biquads no da la respuesta buscada")
box(d,(60,263,1020,580),"Paso 3: elegir salida de cada biquad",TEAL)
text(d,(85,334),"Banda: B (A₂); multiplicar el resultado por G.",30,GOLD,True)
text(d,(85,381),"G = 2,25 (orden 4); G = 5,0625 (orden 8).",30,FG)
text(d,(85,434),"Rechazo: N = −H − αL,   α = (f₀/fᵢ)².",30,RED,True)
wrapped(d,(85,487),"Usá el A₄ de pág. 06: entrada H y realimentación R; entrada L con R/α. Así cada muesca queda en 1 kHz.",910,26,FG,spacing=6)
box(d,(60,602,1020,1244),"Paso 4: respuestas calculadas",BLUE)
curves=[]
for n,col,col2 in [(2,GOLD,RED),(4,TEAL,BLUE)]:
    # scipy normalized analog transfer (actual numerical calculation)
    for btype,c,label in [("bandpass",col,f"PB {2*n}"),("bandstop",col2,f"RB {2*n}")]:
        z,p,k=signal.butter(n,[.5,2],btype,analog=True,output="zpk")
        def f(s,z=z,p=p,k=k):return k*np.prod(s[:,None]-z,axis=1)/np.prod(s[:,None]-p,axis=1)
        curves.append((f,c,label))
plot(d,(140,723,985,1098),curves,xlim=(-1,1),ylim=(-80,2),ticks=(-1,math.log10(.5),0,math.log10(2),1))
text(d,(85,1200),"PB = pasa banda; RB = rechaza banda. Bordes a −3 dB.",25,MUTED)
save(im,9)
# 10 comparison Butterworth / Chebyshev normalized passband edge, same n4 and n8
im,d=pg(10,"Butterworth vs. Chebyshev I","Pasa bajos: mismo orden y borde de banda pasante (1 kHz)")
box(d,(60,262,1020,725),"Comparación de magnitud: orden 4, rizado = 1 dB",TEAL)
cur=[]
for kind,col,label in [("but",BLUE,"Butterworth"),("ch",GOLD,"Chebyshev I")]:
    z,p,k=(signal.butter(4,1,analog=True,output="zpk") if kind=="but" else signal.cheby1(4,1,1,analog=True,output="zpk"))
    def f(s,z=z,p=p,k=k):return k*np.prod(s[:,None]-z,axis=1)/np.prod(s[:,None]-p,axis=1)
    cur.append((f,col,label))
plot(d,(140,388,615,625),cur,xlim=(-1,1),ylim=(-80,2),ticks=(-1,0,1))
plot(d,(720,388,978,625),cur,xlim=(-1,0),ylim=(-4,0.3),ticks=(-1,0),leg=False)
lab(d,850,358,"Zoom de banda",22,MUTED)
text(d,(85,694),"En Butterworth el borde es −3,01 dB; en Chebyshev I, −1 dB.",23,MUTED)
box(d,(60,747,1020,1009),"Paso a paso: Chebyshev I (1 dB), LP",GOLD)
for x,t in zip([90,245,470,705],["Orden","fᵢ/f₀ (arriba), Qᵢ (abajo)","",""]): 
    if t:text(d,(x,809),t,22,GOLD,True)
# compact stages inline as paired columns
for n,y in [(4,847),(8,912)]:
    z,p,k=signal.cheby1(n,1,1,analog=True,output="zpk")
    poles=sorted([x for x in p if x.imag>0],key=abs)
    ratios=" / ".join(f"{abs(x):.3f}".replace(".",",") for x in poles)
    qtxt=" / ".join(f"{abs(x)/(-2*x.real):.3f}".replace(".",",") for x in poles)
    text(d,(90,y),str(n),25,FG,True)
    text(d,(245,y),ratios,25,FG)
    text(d,(245,y+29),"Q: "+qtxt,24,TEAL)
text(d,(85,977),"Rᵢ = 1/(2πfᵢC), Cg/Cf según pág. 03; ganancia 10^(−1/20).",23,MUTED)
box(d,(60,1031,1020,1244),"Elegí según el requisito real",BLUE)
wrapped(d,(85,1097),"Butterworth: banda plana. Chebyshev I: rizado y transición más rápida. Circuitos ideales: verificá ancho de banda del A.O., amplitud, estabilidad, alimentación y tolerancias.",910,28,FG,spacing=6)
save(im,10)
