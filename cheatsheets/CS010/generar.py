from pathlib import Path
import sys, math
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from style import *

def dash(d,p,q,color=MUTED,width=2,on=10,off=8):
    length=math.hypot(q[0]-p[0],q[1]-p[1])
    if not length:return
    for a in range(0,int(length),on+off):
        b=min(a+on,length)
        line(d,(p[0]+(q[0]-p[0])*a/length,p[1]+(q[1]-p[1])*a/length),(p[0]+(q[0]-p[0])*b/length,p[1]+(q[1]-p[1])*b/length),color,width)
def wave(d,x0,y0,w,h,duty,periods=2,color=TEAL):
    dx=w/periods
    for n in range(periods):
        a=x0+n*dx;b=a+duty*dx;c=a+dx
        d.line([(a,y0+h),(a,y0),(b,y0),(b,y0+h),(c,y0+h)],fill=color,width=5,joint='curve')
    return dx
def dim(d,x1,x2,y,label,color=FG):
    arrow(d,(x2,y),(x1,y),color,2,9);arrow(d,(x1,y),(x2,y),color,2,9)
    text(d,((x1+x2)/2,y+8),label,24,color,True,"ma")
# 01
im,d=page("CS010","PWM: ancho de pulso","PWM / PDM: modulación por duración del pulso",1,2,"ELECTRÓNICA")
box(d,(60,256,1020,637),"Tren de pulsos: ejemplo digital")
x=177;y=390;ww=750;hh=115;period=wave(d,x,y,ww,hh,.4)
text(d,(151,y),"V_H",23,MUTED,False,"rm");text(d,(151,y+hh),"V_L",23,MUTED,False,"rm")
dash(d,(x,y-9),(x,y+hh+100),MUTED);dash(d,(x+period,y-9),(x+period,y+hh+100),MUTED)
dim(d,x,x+period*.4,y-31,"",TEAL);text(d,(x+period*.2,y-65),"t_ON",24,TEAL,True,"ma")
dim(d,x,x+period,y+hh+53,"T = t_ON + t_OFF")
text(d,(931,y+hh+16),"t",24,MUTED)
box(d,(60,659,1020,1013),"Tres magnitudes")
for k,(a,b) in enumerate([("T = t_ON + t_OFF","Período [s]"),("f = 1/T","Frecuencia [Hz]"),("D = t_ON/T","Ciclo de trabajo [0 a 1]")]):
    yy=725+90*k
    text(d,(90,yy),a,38,FG,True)
    text(d,(685,yy+8),b,27,MUTED)
box(d,(60,1032,1020,1245),"Qué se modula")
wrapped(d,(85,1092),"Modulación analógica por pulsos: la información varía su duración (PWM/PDM), no su amplitud (PAM) ni su posición (PPM). En control digital, con T fijo se ajusta D.",900,28,FG,spacing=7)
export(im,"CS010",1,folder=sys.argv[1] if len(sys.argv)>1 else None)
# 02
im,d=page("CS010","PWM: valor medio","Ejemplo: señal ideal de 0 a 5 V, a 1 kHz",2,2,"ELECTRÓNICA")
box(d,(60,255,1020,780),"Mismo período; cambia el duty")
for k,du in enumerate([.25,.5,.75]):
    yy=337+k*122
    text(d,(85,yy+17),f"{int(du*100)} %",29,FG,True)
    wave(d,235,yy,435,67,du,2)
    text(d,(720,yy+12),f"{5*du:.2f}".replace(".",",")+" V",32,TEAL,True)
    text(d,(720,yy+50),"valor medio",22,MUTED)
text(d,(235,713),"T = 1 ms;    V_H = 5 V;    V_L = 0 V",25,MUTED)
box(d,(60,799,1020,1009),"Cálculo ideal de la media")
text(d,(85,859),"V_med = D·V_H + (1 – D)·V_L",38,TEAL,True)
text(d,(85,923),"Si V_L = 0:   V_med = D·V_H",34,FG)
box(d,(60,1027,1020,1244),"¿Es una tensión analógica?")
wrapped(d,(85,1085),"La salida sigue siendo pulsante. Un filtro pasa bajos puede aproximar la media si f_PWM es mucho mayor que f_c; hay rizado y retardo. En motores y LEDs la respuesta real depende del circuito.",900,27,FG,spacing=7)
export(im,"CS010",2,folder=sys.argv[1] if len(sys.argv)>1 else None)
for du in [.25,.5,.75]:
    assert math.isclose(5*du, du*5 +(1-du)*0)
assert 1/1000==.001
