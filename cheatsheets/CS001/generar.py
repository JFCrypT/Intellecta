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
    ("Pasa banda",GOLD,lambda s:(1/(1+s/2))*(s/(s+.5)),"PB + PA en cascada."),
    ("Rechaza banda",RED,lambda s:1/(1+s/.1)+s/(s+10),"PB + PA en paralelo."),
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
    (ch if high else rh)(d,x1,xA,yy,"C1" if high else "R1")
    (ch if high else rh)(d,xA,xB,yy,"C2" if high else "R2")
    p,o=follower(d,700,yy+28.5);wire(d,(xB,yy),p)
    node(d,xA,yy);node(d,xB,yy)
    # feedback from junction A to output, above.
    wire(d,(xA,yy),(xA,375));(rh if high else ch)(d,xA,885,375,"R2" if high else "C2")
    wire(d,(885,375),(885,o[1]),o);node(d,885,o[1]);wire(d,(885,o[1]),(956,o[1]));lab(d,970,o[1]-27,"Vₒ",28,FG)
    # shunt to ground away from negative feedback.
    (rv if high else cv)(d,xB,yy,yy+124,"R1" if high else "C1",side=-1);ground(d,xB,yy+124)
    text(d,(88,655),"La rama superior vuelve a la salida, no a tierra.",27,MUTED)
    box(d,(60,725,1020,963),"Función de transferencia",col)
    text(d,(84,797),"Con p = s/ωc:     "+("H = p²/(p² + aᵢp + bᵢ)" if high else "H = 1/(1 + aᵢp + bᵢp²)"),29,FG)
    text(d,(84,843),("aᵢ = (C1+C2)/(ωc R1 C1 C2);  bᵢ = 1/(ωc²R1R2C1C2)" if high else "aᵢ = ωc(R1+R2)C1;  bᵢ = ωc²R1R2C1C2"),26,col,True)
    fform="f₀ = 1/[2πC√(R1·R2)]     Q = ½√(R1/R2)" if high else "f₀ = 1/[2πR√(C1·C2)]     Q = ½√(C2/C1)"
    text(d,(84,891),("Si C1 = C2 = C:" if high else "Si R1 = R2 = R:"),23,MUTED)
    text(d,(84,923),fform,26,FG)
    box(d,(60,988,1020,1255),"Ejemplo Butterworth: 1 kHz",GOLD)
    body="C = 10 nF en serie (ambos).\nR1 = 22,508 kΩ; R2 = 11,254 kΩ." if high else "R = 15,915 kΩ (ambos).\nC1 = 7,071 nF; C2 = 14,142 nF."
    wrapped(d,(85,1057),body,910,30,FG,spacing=7)
    text(d,(85,1150),"Q ≈ 0,7071; a 1 kHz, −3,01 dB.",30,col,True)
    text(d,(85,1191),("Diseño: R1=2/(ωc·aᵢ·C); R2=aᵢ/(2ωc·bᵢ·C)" if high else "Diseño: C2 ≥ 4bᵢC1/aᵢ²; R1,R2 = (aᵢC2 ± √Δ)/(2ωcC1C2)"),24,MUTED)
    if not high:text(d,(85,1219),"Δ = (aᵢC2)² − 4bᵢC1C2",23,MUTED)
    save(im,i)
# 7 cascade LP HP unity gain Butterworth
def qs_butter(n):return sorted(1/(2*np.sin((2*k+1)*np.pi/(2*n))) for k in range(n//2))
im,d=pg(5,"Del orden 2 al 4 y al 8","Butterworth pasa bajos / pasa altos, f₀ = 1 kHz")
box(d,(60,264,1020,520),"Cascada: 4° = 2° + 2°; 8° = 4 × 2°",TEAL)
def chain(d,y,n,qs):
    x0=125; bw=153;gap=35
    lab(d,87,y,"Vᵢ",23,FG)
    for j,q in enumerate(qs):
        x=x0+j*(bw+gap)
        arrow(d,(x-26,y),(x,y),TEAL,3,9)
        d.rounded_rectangle((x,y-36,x+bw,y+36),radius=10,outline=TEAL,width=3)
        lab(d,x+bw/2,y-14,f"H{j+1} (2°)",23,FG)
        lab(d,x+bw/2,y+16,f"Q={q:.3f}".replace(".",","),22,TEAL)
    arrow(d,(x+bw,y),(x+bw+42,y),TEAL,3,9);lab(d,x+bw+54,y,"Vₒ",22,FG,"lm")
chain(d,365,4,qs_butter(4));chain(d,462,8,qs_butter(8))

box(d,(60,545,1020,929),"Ejemplo de componentes: pasa bajos (lámina 03)",GOLD)
text(d,(86,610),"R = 15,915 kΩ (ambos); C = 10 nF de referencia.",26,FG)
text(d,(86,650),"C1 = C / (2Q)     C2 = 2QC",32,GOLD,True)
rows=[(4,q) for q in qs_butter(4)]+[(8,q) for q in qs_butter(8)]
for j,(n,q) in enumerate(rows):
    yy=723+j*29
    for x,t in zip([98,285,509,762],[str(n),f"{q:.4f}",f"{10/(2*q):.3f}",f"{20*q:.3f}"]):text(d,(x,yy),t.replace(".",","),25,FG)
for x,t in zip([98,285,509,762],["Orden","Q","C1 (nF)","C2 (nF)"]):text(d,(x,686),t,25,TEAL,True)
box(d,(60,952,1020,1244),"Para pasa altos (lámina 04)",BLUE)
text(d,(85,1018),"C = 10 nF (ambos); R = 15,915 kΩ de referencia.",26,FG)
text(d,(85,1062),"R1 = 2QR     R2 = R / (2Q)",32,BLUE,True)
wrapped(d,(85,1110),"Usá los mismos Q de la tabla. Htotal = H₁·H₂·…; orden 4: 80 dB/década; orden 8: 160 dB/década en la zona de atenuación asintótica.",908,27,FG,spacing=6)
save(im,5)
# 8 bandpass via course cascade
im,d=pg(6,"Pasa banda: PB y PA en cascada","Dos filtros de bandas superpuestas; su orden total se suma")
box(d,(60,264,1020,695),"Arquitectura paso a paso",TEAL)
def bpchain(y,labels):
    n=len(labels);bw=155;gap=40;start=130
    lab(d,87,y,"Vᵢ",23,FG)
    for j,(label,col) in enumerate(labels):
        x=start+j*(bw+gap);arrow(d,(x-30,y),(x,y),col,4,11)
        d.rounded_rectangle((x,y-42,x+bw,y+42),radius=10,outline=col,width=3)
        lab(d,x+bw/2,y,label,28,col)
    arrow(d,(x+bw,y),(x+bw+42,y),TEAL,4,11);lab(d,x+bw+52,y,"Vₒ",22,FG,"lm")
for y,label,parts in [(394,"Orden 2",[("PB 1°",TEAL),("PA 1°",BLUE)]),(512,"Orden 4",[("PB 2°",TEAL),("PA 2°",BLUE)]),(630,"Orden 8",[("PB 2°",TEAL),("PB 2°",TEAL),("PA 2°",BLUE),("PA 2°",BLUE)])]:
    lab(d,90,y-56,label,23,GOLD,"lm");bpchain(y,parts)
box(d,(60,720,1020,1015),"Función de transferencia total",GOLD)
text(d,(85,789),"H(s) = H_PB(s) · H_PA(s)",36,GOLD,True)
wrapped(d,(85,845),"PA atenúa frecuencias por debajo de fL. PB atenúa las de arriba de fH. Para una banda útil, fL < fH.",910,29,FG)
text(d,(85,956),"4 + 4 = 8 polos en total (sin cancelaciones).",29,TEAL,True)
gbox(d,(60,1040,1020,1245),"Importante","PB y PA se diseñan por separado. Las frecuencias nominales de cada filtro no garantizan los bordes −3 dB del conjunto.",BLUE)
save(im,6)
# 7: two filters in parallel; sum their buffered outputs (never short outputs).
im,d=pg(7,"Rechaza banda: PB y PA en paralelo","Dos ramas de filtrado y una etapa sumadora")
box(d,(60,264,1020,733),"Esquema funcional",RED)
lab(d,100,498,"Vᵢ",26,FG);wire(d,(125,498),(220,498));node(d,220,498)
for y,col,txt,edge in [(387,TEAL,"PB","fL"),(609,BLUE,"PA","fH")]:
    wire(d,(220,498),(220,y));arrow(d,(220,y),(330,y),col,4,11)
    d.rounded_rectangle((330,y-62,565,y+62),radius=12,outline=col,width=4)
    lab(d,447,y-16,txt,38,col);lab(d,447,y+25,edge,27,FG)
    wire(d,(565,y),(670,y),(670,471 if y<498 else 525))
    arrow(d,(670,471 if y<498 else 525),(746,471 if y<498 else 525),col,4,11)
d.ellipse((746,448,846,548),outline=GOLD,width=4)
lab(d,796,498,"+",49,GOLD);arrow(d,(846,498),(950,498),GOLD,4,11);lab(d,968,498,"Vₒ",25,FG,"lm")
text(d,(85,686),"PB corta arriba de fL; PA corta debajo de fH. fL < fH.",26,MUTED)
box(d,(60,760,1020,1020),"Función de transferencia total",GOLD)
text(d,(85,835),"H(s) = H_PB(s) + H_PA(s)",36,GOLD,True)
wrapped(d,(85,902),"Sumar las señales mediante un sumador activo de ganancia unitaria por rama; no unir directamente salidas de A.O.",910,29,FG)
gbox(d,(60,1045,1020,1245),"Magnitud y fase","La suma es compleja: |H_PB + H_PA|. No se suman magnitudes ni dB. La profundidad del rechazo depende de ambas ramas.",BLUE)
save(im,7)
# Chebyshev unity asymptote, 3 dB ripple across each fourth-order branch.
def corte_factor(n,r):
    return np.cosh(np.arccosh(np.sqrt((2*10**(r/10)-1)/(10**(r/10)-1)))/n)
def cheby_unity(n,fc,bt,r=3):
    x=corte_factor(n,r)
    z,p,k=signal.cheby1(n,r,fc*x if bt=="highpass" else fc/x,bt,analog=True,output="zpk")
    k*=10**(r/20) if n%2==0 else 1
    return lambda s:k*np.prod(s[:,None]-z,axis=1)/np.prod(s[:,None]-p,axis=1)
def butter(n,fc,bt):
    z,p,k=signal.butter(n,fc,bt,analog=True,output="zpk")
    return lambda s:k*np.prod(s[:,None]-z,axis=1)/np.prod(s[:,None]-p,axis=1)
# 8 numerical course-style design, independent values
im,d=pg(8,"Ejemplo: pasa banda Chebyshev","Octavo orden; cuatro células Sallen–Key unitarias")
box(d,(60,264,1020,545),"1. Diseñar ambas ramas",TEAL)
text(d,(85,333),"PB 4°: f_c = 4 kHz     PA 4°: f_c = 1 kHz",31,FG,True)
text(d,(85,382),"Rizado de cada rama: 3 dB; f_c a −3,01 dB.",29,GOLD)
wrapped(d,(85,430),"Con p = s/ωc en cada rama. El PB usa polinomios 1 + aᵢp + bᵢp²; el PA, p² + aᵢp + bᵢ.",910,29,FG)
box(d,(60,565,1020,958),"2. Coeficientes y componentes",GOLD)
z,poles,k=signal.cheby1(4,3,1,analog=True,output="zpk")
sections=[]
for q in sorted((p for p in poles if p.imag>0),key=abs):
    a=-2*q.real/abs(q)**2;b=1/abs(q)**2
    x=corte_factor(4,3)
    sections.append((a*x,b*x*x))
for x,t in zip([85,225,410,610,805],["Etapa","aᵢ","bᵢ","PB C2 (nF)","PA R1 (kΩ)"]):
    text(d,(x,630),t,24,TEAL,True)
# use PB C1=1nF and C2 twice threshold so both R roots real
# HP C1=C2=10nF.
for n,(a,b) in enumerate(sections,1):
    C1=1e-9;C2=2*4*b*C1/a**2
    delta=(a*C2)**2-4*b*C1*C2
    rplus=(a*C2+np.sqrt(delta))/(2*(2*np.pi*4000)*C1*C2)
    rminus=(a*C2-np.sqrt(delta))/(2*(2*np.pi*4000)*C1*C2)
    r1=2/(2*np.pi*1000*a*10e-9)
    r2=a/(2*(2*np.pi*1000)*b*10e-9)
    yy=677+(n-1)*95
    for x,t in zip([85,225,410,610,805],[str(n),f"{a:.4f}",f"{b:.4f}",f"{C2*1e9:.3f}",f"{r1/1000:.3f}"]):
        text(d,(x,yy),t.replace(".",","),24,FG)
    text(d,(85,yy+34),f"PB R1/R2: {rplus/1e3:.3f}/{rminus/1e3:.3f} kΩ; PA R2: {r2/1e3:.3f} kΩ".replace(".",","),24,MUTED)
text(d,(85,894),"PB C1 = 1 nF; PA C1 = C2 = 10 nF.",25,FG)
text(d,(85,925),"Fórmulas de diseño: láminas 03 y 04.",24,MUTED)
gbox(d,(60,979,1020,1245),"3. Conectar las cuatro etapas","PB de cuarto orden: dos células de segundo. PA de cuarto orden: dos células de segundo. Resultado: 4 + 4 = 8. Los valores son teóricos e ilustrativos.",BLUE)
save(im,8)
# 9 actual response of requested architectures
im,d=pg(9,"Respuesta de ambas arquitecturas","Ejemplos de cálculo, no mediciones")
box(d,(60,264,1020,718),"Cascada Chebyshev: PA 1 kHz + PB 4 kHz",TEAL)
l=cheby_unity(4,4,"lowpass");h=cheby_unity(4,1,"highpass")
plot(d,(145,389,980,602),[(l,TEAL,"PB"),(h,BLUE,"PA"),(lambda s:l(s)*h(s),GOLD,"Cascada")],xlim=(-1,2),ylim=(-80,10),ticks=(-1,0,1,2),xlabel="f / 1 kHz")
text(d,(85,686),"Ganancias unitarias asintóticas: pueden aparecer picos.",24,MUTED)
box(d,(60,744,1020,1245),"Paralelo: PB 1 kHz + PA 4 kHz",RED)
l=butter(4,1,"lowpass");h=butter(4,4,"highpass")
plot(d,(145,869,980,1080),[(l,TEAL,"PB"),(h,BLUE,"PA"),(lambda s:l(s)+h(s),GOLD,"Suma")],xlim=(-1,2),ylim=(-80,5),ticks=(-1,0,1,2),xlabel="f / 1 kHz")
wrapped(d,(85,1173),"Cada rama Butterworth es de cuarto orden. La suma tiene hasta ocho polos; la fase determina el rechazo.",910,25,FG,spacing=5)
save(im,9)
# 10 comparison Butterworth / Chebyshev normalized passband edge, same n4 and n8
im,d=pg(10,"Butterworth vs. Chebyshev I","Pasa bajos: mismo orden y corte nominal (1 kHz)")
box(d,(60,262,1020,725),"Comparación de magnitud: orden 4, rizado = 1 dB",TEAL)
cur=[]
for kind,col,label in [("but",BLUE,"Butterworth"),("ch",GOLD,"Chebyshev I")]:
    z,p,k=(signal.butter(4,1,analog=True,output="zpk") if kind=="but" else signal.cheby1(4,1,1/corte_factor(4,1),analog=True,output="zpk"))
    if kind=="ch":k*=10**(1/20)
    def f(s,z=z,p=p,k=k):return k*np.prod(s[:,None]-z,axis=1)/np.prod(s[:,None]-p,axis=1)
    cur.append((f,col,label))
plot(d,(140,388,615,625),cur,xlim=(-1,1),ylim=(-80,2),ticks=(-1,0,1))
plot(d,(720,388,978,625),cur,xlim=(-1,0),ylim=(-4,1.3),ticks=(-1,0),leg=False)
lab(d,850,358,"Zoom de banda",22,MUTED)
text(d,(85,694),"Ambos a −3,01 dB en f_c; Chebyshev: pico de +1 dB.",23,MUTED)
box(d,(60,747,1020,1009),"Paso a paso: Chebyshev I (1 dB), LP",GOLD)
for x,t in zip([90,245,470,705],["Orden","fᵢ/f₀ (arriba), Qᵢ (abajo)","",""]): 
    if t:text(d,(x,809),t,22,GOLD,True)
# compact stages inline as paired columns
for n,y in [(4,847),(8,912)]:
    z,p,k=signal.cheby1(n,1,1/corte_factor(n,1),analog=True,output="zpk")
    poles=sorted([x for x in p if x.imag>0],key=abs)
    ratios=" / ".join(f"{abs(x):.3f}".replace(".",",") for x in poles)
    qtxt=" / ".join(f"{abs(x)/(-2*x.real):.3f}".replace(".",",") for x in poles)
    text(d,(90,y),str(n),25,FG,True)
    text(d,(245,y),ratios,25,FG)
    text(d,(245,y+29),"Q: "+qtxt,24,TEAL)
text(d,(85,977),"Rᵢ = 1/(2πfᵢC), C1/C2 según pág. 03; A(0) = 1.",23,MUTED)
box(d,(60,1031,1020,1244),"Elegí según el requisito real",BLUE)
wrapped(d,(85,1097),"Butterworth: banda plana. Chebyshev I: rizado y transición más rápida. Circuitos ideales: verificá ancho de banda del A.O., amplitud, estabilidad, alimentación y tolerancias.",910,28,FG,spacing=6)
save(im,10)
