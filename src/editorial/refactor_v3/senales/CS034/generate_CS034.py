"""CS034 v3 · 4 láminas estáticas 1080x1350. Fórmulas, gráficos y ejemplos del original."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import numpy as np,math,json
ROOT=Path(__file__).resolve().parent
W,H=1080,1350
BG="#071A28"; DARK="#0C2635"; CYAN="#35E4DE"; AMBER="#FFC66D"; WHITE="#F5F8FA"; MUTED="#98B4C4"; GRID="#25424F"; PINK="#F398D7"
S="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf";B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(s,b=False):return ImageFont.truetype(B if b else S,s)
def line(d,s,x,y,size=36,c=WHITE,b=False,width=960,anchor=None):
    f=font(size,b)
    while d.textlength(s,font=f)>width and size>16:
        size-=1;f=font(size,b)
    d.text((x,y),s,fill=c,font=f,anchor=anchor)
    return size
def center(d,s,y,size=36,c=WHITE,b=False,width=960,x=540):return line(d,s,x,y,size,c,b,width,"mt")
def rect(d,bbox,c=DARK,stroke=GRID,r=25,w=2):d.rounded_rectangle(bbox,radius=r,fill=c,outline=stroke,width=w)
def arrow(d,p,q,c,width=7):
    d.line((p,q),fill=c,width=width)
    u=np.array(q,dtype=float)-p;u/=np.linalg.norm(u);v=np.array([-u[1],u[0]]);q=np.array(q)
    d.polygon([tuple(q),tuple(q-u*19+v*10),tuple(q-u*19-v*10)],fill=c)
def chart(d,box,xr,yr,*,xt=None,yt=None,labels=("", "")):
    x0,y0,x1,y1=box;xa,xb=xr;ya,yb=yr
    def p(x,y):return (x0+(x-xa)/(xb-xa)*(x1-x0),y1-(y-ya)/(yb-ya)*(y1-y0))
    xx=np.linspace(xa,xb,5) if xt is None else [v[0] for v in xt]
    yy=np.linspace(ya,yb,5) if yt is None else [v[0] for v in yt]
    for x in xx:d.line((p(x,ya),p(x,yb)),fill=GRID,width=2)
    for y in yy:d.line((p(xa,y),p(xb,y)),fill=GRID,width=2)
    xaxis=0 if ya<=0<=yb else ya;yaxis=0 if xa<=0<=xb else xa
    d.line((p(xa,xaxis),p(xb,xaxis)),fill=MUTED,width=3);d.line((p(yaxis,ya),p(yaxis,yb)),fill=MUTED,width=3)
    if xt:
        for x,s in xt:line(d,s,*p(x,ya),20,MUTED,width=110,anchor="mt")
    if yt:
        for y,s in yt:
            px,py=p(xa,y);line(d,s,px-10,py,20,MUTED,width=90,anchor="rm")
    if labels[0]:line(d,labels[0],x1,y1+30,20,MUTED,width=130,anchor="ra")
    if labels[1]:line(d,labels[1],x0+4,y0-25,20,MUTED,width=180)
    return p
def plot(d,p,x,y,c=CYAN,width=4):
    d.line([p(float(a),float(b)) for a,b in zip(x,y)],fill=c,width=width,joint="curve")
def header(title,sub,index):
    im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
    line(d,"INTELLECTA",55,42,31,CYAN,True);line(d,"CS034 / SEÑALES",1020,48,25,MUTED,True,350,"ra")
    d.line((55,105,1025,105),fill=GRID,width=2)
    line(d,title,55,133,55,WHITE,True);line(d,sub,55,207,31,CYAN)
    d.line((55,1267,1025,1267),fill=GRID,width=2);line(d,"CONOCIMIENTO EN MOVIMIENTO",55,1292,24,MUTED,True)
    line(d,f"{index:02}/04",1025,1290,28,CYAN,True,150,"ra")
    return im,d
def card(im,n):
    p=ROOT/f"CS034_v3_{n:02}.png";im.save(p);return p
# Card 1 · complex numbers, Euler and phasors
im,d=header("Complejos y fasores","01 / De componentes a sinusoide",1)
rect(d,(55,267,1025,725))
line(d,"RECTANGULAR Y POLAR",83,288,29,CYAN,True)
line(d,"z = a + jb;  j² = −1",85,354,38,WHITE,True,490)
line(d,"r = √(a² + b²)",85,426,36,WHITE,False,490)
line(d,"z = r exp(jφ)",85,487,36,WHITE,False,490)
line(d,"φ = atan2(b,a) si z ≠ 0",85,550,29,MUTED,False,490)
line(d,"3+j4 → 5∠53,13°",85,620,34,AMBER,True,490)
p=chart(d,(620,345,948,673),(-.8,4.8),(-.8,4.8),labels=("Re","Im"))
o,a,b=p(0,0),p(3,0),p(3,4)
arrow(d,o,a,AMBER);arrow(d,a,b,PINK);arrow(d,o,b,CYAN)
line(d,"3",a[0]-9,a[1]+18,25,AMBER,True);line(d,"4",b[0]+12,(a[1]+b[1])/2,25,PINK,True)
line(d,"5", (o[0]+b[0])/2-21,(o[1]+b[1])/2-40,28,CYAN,True)
rect(d,(55,748,1025,924));line(d,"EULER",83,768,29,CYAN,True)
center(d,"exp(jθ) = cos θ + j sen θ",827,43,WHITE,True)
center(d,"Real: cos θ. Imaginaria: sen θ.  θ = 90° → j.",887,25,MUTED)
rect(d,(55,948,1025,1229));line(d,"FASOR PICO",83,969,29,CYAN,True)
center(d,"X̃ = A exp(jφ)",1023,43,WHITE,True)
center(d,"x(t) = Re{X̃ exp(jωt)}",1085,42,WHITE,True)
center(d,"Sumar fasores solo con frecuencia común (no RMS).",1153,29,AMBER,True)
center(d,"Ej.: 3∠0° + 4∠90° = 5∠53,13°.",1197,28,MUTED)
paths=[card(im,1)]
# Card 2 · phase and rational periods
im,d=header("Modo XY y Lissajous","02 / Dos tensiones, una figura",2)
rect(d,(55,267,1025,413));line(d,"MODELO",82,282,27,CYAN,True)
center(d,"x=A cos(2π fₓ t)    y=B cos(2π fᵧ t+φ)",333,35,WHITE,True)
center(d,"X e Y con escala declarada; t parametriza, no es eje.",382,23,MUTED)
rect(d,(55,435,1025,736));line(d,"MISMA FRECUENCIA, AMPLITUD Y ESCALA",82,453,28,CYAN,True)
t=np.linspace(0,2*np.pi,500)
for i,phi in enumerate((0,np.pi/2,np.pi)):
    x0=110+i*310
    # Square voltage scale: inner square 155×155, not rectangle.
    pp=chart(d,(x0+35,510,x0+190,665),(-1.2,1.2),(-1.2,1.2))
    plot(d,pp,np.cos(t),np.cos(t+phi),CYAN,4)
    center(d,["0° recta","±90° círculo","180° recta inversa"][i],690,22,AMBER,True,260,x0+112)
rect(d,(55,756,1025,1032));line(d,"MEDIR LA FASE · TRAZA CENTRADA, fₓ=fᵧ",82,775,28,CYAN,True,675)
line(d,"|sen φ| = |y₀|/B",83,825,44,WHITE,True,540)
line(d,"B = 2 V, |y₀| = 1 V",83,890,34,AMBER,True,540)
line(d,"Fase principal: 30°",83,940,32,WHITE,True,540)
line(d,"Signo/cuadrante ambiguos por el cociente.",83,988,23,MUTED,False,600)
p=chart(d,(745,800,945,1000),(-2.3,2.3),(-2.3,2.3))
plot(d,p,2*np.cos(t),2*np.cos(t+np.pi/6),CYAN,4)
for y in (-1,1):
    px,py=p(0,y);d.ellipse((px-7,py-7,px+7,py+7),fill=AMBER)
rect(d,(55,1052,1025,1237));line(d,"PERÍODO COMÚN",82,1069,27,CYAN,True)
center(d,"fₓ/fᵧ = p/q  ·  T₀ = p/fₓ = q/fᵧ",1121,38,WHITE,True)
center(d,"p y q enteros coprimos; si 100/150 = 2/3,",1171,28,MUTED)
center(d,"T₀ = 20 ms.",1202,29,AMBER,True)
paths.append(card(im,2))
# Card 3 · beats with exact dense carrier samples
im,d=header("Pulsaciones","03 / Dos frecuencias casi iguales",3)
rect(d,(55,267,1025,702));line(d,"440 Hz + 444 Hz",83,286,38,CYAN,True)
p=chart(d,(132,367,980,627),(0,1),(-2.15,2.15),xt=[(x,f"{x:g}") for x in (0,.25,.5,.75,1)],yt=[(-2,"−2"),(0,"0"),(2,"2")],labels=("t(s)","Amplitud"))
tt=np.linspace(0,1,4801);s=np.cos(2*np.pi*440*tt)+np.cos(2*np.pi*444*tt)
plot(d,p,tt,s,CYAN,1);env=2*np.abs(np.cos(4*np.pi*tt));plot(d,p,tt[::8],env[::8],AMBER,4);plot(d,p,tt[::8],-env[::8],AMBER,4)
rect(d,(55,725,1025,932));line(d,"SUMA DE ONDAS (FASES INICIALES CERO)",83,744,26,CYAN,True)
center(d,"x(t)=cos(2π f₁t)+cos(2π f₂t)",798,39,WHITE,True)
center(d,"x(t)=2cos(π Δft)cos(2π f̄t)",850,41,WHITE,True)
center(d,"Δf = |f₂−f₁|  ·  f̄ = (f₁+f₂)/2",900,27,MUTED)
rect(d,(55,952,1025,1225));line(d,"PULSACIÓN Y ENVOLVENTE",83,973,28,CYAN,True)
center(d,"fₚᵤₗₛₒ = |444−440| = 4 Hz",1036,38,AMBER,True)
center(d,"Frecuencia media = 442 Hz.",1098,35,WHITE,True)
center(d,"Envolvente en módulo = 2|cos(π Δft)|",1148,35,WHITE,True)
center(d,"4 pulsaciones por segundo; amplitudes iguales.",1190,26,MUTED)
paths.append(card(im,3))
# Card 4 · sensor mapping
im,d=header("Sonificación de sensores","04 / Mapeo reproducible",4)
rect(d,(55,267,1025,670));line(d,"MAPEO ELEGIDO",84,286,29,CYAN,True)
line(d,"f(T)=400+20(T−20)",84,355,39,WHITE,True,570)
line(d,"T en °C, f en Hz.",84,420,32,MUTED,False,530)
line(d,"20 °C → 400 Hz",84,494,36,AMBER,True,500)
line(d,"30 °C → 600 Hz",84,550,36,AMBER,True,500)
line(d,"Datos simulados.",84,610,27,MUTED,False,500)
p=chart(d,(630,365,967,620),(20,30),(380,620),xt=[(20,"20"),(25,"25"),(30,"30")],yt=[(400,"400"),(500,"500"),(600,"600")],labels=("T (°C)","f (Hz)"))
plot(d,p,[20,30],[400,600],CYAN,6)
for x,y in ((20,400),(30,600)):
    px,py=p(x,y);d.ellipse((px-8,py-8,px+8,py+8),fill=AMBER)
rect(d,(55,691,1025,932));line(d,"FASE ACUMULADA",83,710,29,CYAN,True)
center(d,"θ[n] = θ[n−1] + 2π f[n]/fₛ",770,43,WHITE,True)
center(d,"fₛ=8000 Hz; θ[−1]=0. No usar 2π f(t)t.",835,28,MUTED)
center(d,"8000 muestras; f final = 599,975 Hz.",892,30,AMBER,True)
rect(d,(55,953,1025,1225));line(d,"SEÑAL NUMÉRICA",83,971,29,CYAN,True)
center(d,"y[n] = 0,2 sen θ[n]",1027,47,WHITE,True)
center(d,"Amplitud normalizada. La relación es elegida.",1098,28,MUTED)
center(d,"Declarar rango, unidades y ley de mapeo.",1154,31,AMBER,True)
center(d,"No confundir con medición acústica real.",1188,29,WHITE,True)
paths.append(card(im,4))
print("\n".join(str(p) for p in paths))
