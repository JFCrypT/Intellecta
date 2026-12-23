"""Original Intellecta CS009: circuitos serie y respuestas calculadas.
Run with Python, Pillow, NumPy and shared style.py.
"""
from pathlib import Path
import sys, math
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from style import *
OUT=Path(__file__).resolve().parent; CS="CS009"
def wire(d,*pts,color=MUTED,w=4):d.line(pts,fill=color,width=w)
def gnd(d,x,y):
    wire(d,(x,y),(x,y+11));wire(d,(x-16,y+11),(x+16,y+11));wire(d,(x-10,y+18),(x+10,y+18));wire(d,(x-5,y+25),(x+5,y+25))
def resistor(d,x1,x2,y,name="R"):
    cx=(x1+x2)/2; hw=min(46,(x2-x1)*.30)
    wire(d,(x1,y),(cx-hw,y));wire(d,(cx+hw,y),(x2,y))
    d.rectangle((cx-hw,y-12,cx+hw,y+12),fill=PANEL,outline=FG,width=3)
    text(d,(cx,y-37),name,27,FG,True,"mm")
def coil_h(d,x1,x2,y,name="L"):
    span=(x2-x1)*.76;cx=(x1+x2)/2;start=cx-span/2;end=cx+span/2
    wire(d,(x1,y),(start,y));wire(d,(end,y),(x2,y))
    n=4;w=span/n
    for j in range(n):
        x=start+j*w
        d.arc((x,y-w/2,x+w,y+w/2),180,360,fill=FG,width=4)
    text(d,(cx,y-39),name,27,FG,True,"mm")
def coil_v(d,x,y1,y2,name="L"):
    cy=(y1+y2)/2;span=min((y2-y1)*.70,100);start=cy-span/2;end=cy+span/2
    wire(d,(x,y1),(x,start));wire(d,(x,end),(x,y2))
    n=4;w=span/n
    for j in range(n):
        y=start+j*w
        d.arc((x-w/2,y,x+w/2,y+w),270,90,fill=FG,width=4)
    text(d,(x+35,cy),name,27,FG,True,"lm")
def cap_v(d,x,y1,y2,name="C"):
    cy=(y1+y2)/2
    wire(d,(x,y1),(x,cy-12));wire(d,(x,cy+12),(x,y2))
    wire(d,(x-27,cy-12),(x+27,cy-12),color=FG,w=5);wire(d,(x-27,cy+12),(x+27,cy+12),color=FG,w=5)
    text(d,(x-43,cy),name,27,FG,True,"rm")
def source(d,x,y1,y2):
    cy=(y1+y2)/2;r=31
    wire(d,(x,y1),(x,cy-r));wire(d,(x,cy+r),(x,y2))
    d.ellipse((x-r,cy-r,x+r,cy+r),outline=FG,fill=PANEL,width=4)
    text(d,(x,cy-14),"+",23,FG,True,"mm");text(d,(x,cy+12),"−",23,FG,True,"mm")
    text(d,(x-44,cy),"Vi(t)",26,TEAL,True,"rm")
def circuit(d,kind,top,center=False):
    """Closed series loop, output voltage across C in RC/RLC, current in RL."""
    x1=190;x2=635 if center else 467;y1=top;y2=top+158
    source(d,x1,y1,y2);wire(d,(x1,y2),(x2,y2))
    if kind=="RLC":
      resistor(d,x1,x1+202,y1);coil_h(d,x1+202,x2,y1);cap_v(d,x2,y1,y2)
    else:
      resistor(d,x1,x2,y1); 
      if kind=="RC":cap_v(d,x2,y1,y2)
      else:coil_v(d,x2,y1,y2)
    gnd(d,x1,y2)
    arrow(d,(x1+8,y1-30),(x1+70,y1-30),TEAL,3,12)
    text(d,(x1+39,y1-52),"i(t)",23,TEAL,True,"mm")
    if kind in ("RC","RLC"):
      text(d,(x2+36,y1+41),"+",26,TEAL,True,"mm");text(d,(x2+46,y1+79),"vC",26,TEAL,True,"lm");text(d,(x2+36,y2-32),"−",26,TEAL,True,"mm")
    else:
      text(d,(x2-37,y1+29),"+",26,TEAL,True,"mm");text(d,(x2-40,y1+78),"vL",26,TEAL,True,"rm");text(d,(x2-37,y2-29),"−",26,TEAL,True,"mm")
def plot(d,rect,xmax,ymax,curves,xticks,yticks,xlab,ylab,mark_tau=False):
    l,t,r,b=rect
    mx=lambda x:l+x/xmax*(r-l);my=lambda y:b-y/ymax*(b-t)
    for x,lab in xticks:
      xx=mx(x);wire(d,(xx,t),(xx,b),color=BORDER,w=2);text(d,(xx,b+12),lab,21,MUTED,False,"ma")
    for y,lab in yticks:
      yy=my(y);wire(d,(l,yy),(r,yy),color=BORDER,w=2);text(d,(l-15,yy),lab,21,MUTED,False,"rm")
    wire(d,(l,t),(l,b),(r,b),color=MUTED,w=3);arrow(d,(r-8,b),(r+9,b),MUTED,3,10)
    text(d,(l,t-34),ylab,23,MUTED,True)
    text(d,(r+9,b+47),xlab,23,MUTED,True,"ra")
    for xs,ys,c,dash in curves:
        points=[(mx(float(x)),my(float(np.clip(y,0,ymax)))) for x,y in zip(xs,ys)]
        if dash:
            for j in range(0,len(points)-5,10):d.line(points[j:j+6],fill=c,width=4)
        else:d.line(points,fill=c,width=5,joint="curve")
    if mark_tau:
      xx=mx(1);yy=my(1-math.exp(-1))
      wire(d,(xx,yy),(xx,b),color=GOLD,w=3);wire(d,(l,yy),(xx,yy),color=GOLD,w=3)
      d.ellipse((xx-6,yy-6,xx+6,yy+6),fill=GOLD)
      text(d,(xx+20,yy-57),"63,2 %",23,GOLD,True)
def legend(d,x,y,items,size=24):
    for label,color in items:
      wire(d,(x,y+13),(x+42,y+13),color=color,w=5);text(d,(x+54,y),label,size,FG);y+=size+15
def info(d,rect,title,formula,body):
    box(d,rect,title)
    x=rect[0]+25;y=rect[1]+66
    for a in formula:
      text(d,(x,y),a,30,TEAL,True);y+=42
    return wrapped(d,(x,y+4),body,rect[2]-x-25,26,FG)
# RC
im,d=page(CS,"Circuito RC serie","01: primer orden, salida en el capacitor",1,6,"CIRCUITOS")
box(d,(60,258,1020,592),"Ley de tensiones de Kirchhoff")
circuit(d,"RC",379)
text(d,(560,331),"Vi = R·i + vC",31,TEAL,True)
text(d,(560,375),"i = C·dvC/dt",31,TEAL,True)
text(d,(560,430),"RC·dvC/dt + vC = Vi",29,FG,True)
text(d,(560,490),"τ = R·C  [s]",34,GOLD,True)
text(d,(560,528),"H(s) = vC(s)/Vi(s) (CI = 0)",25,FG);text(d,(560,558),"= 1/(RC·s + 1)",25,FG)
box(d,(60,610,1020,1019),"Respuesta al escalón y descarga")
x=np.linspace(0,5,320)
plot(d,(158,754,978,920),5,1.1,[(x,1-np.exp(-x),TEAL,False),(x,np.exp(-x),BLUE,False)],[(i,str(i)) for i in range(6)],[(0,"0"),(.5,"0,5"),(1,"1")],"t/τ","vC/V",True)
legend(d,180,682,[("Carga: 0 → V",TEAL)],24);legend(d,570,682,[("Descarga: V → 0",BLUE)],24)
box(d,(60,1036,1020,1252),"Para un escalón constante Vi = V (t ≥ 0)")
text(d,(85,1103),"vC(t) = V + [vC(0) − V]·exp(−t/τ)",33,TEAL,True)
wrapped(d,(85,1152),"Ejemplo: R = 10 kΩ; C = 100 µF → τ = 1 s. vC(0−) = vC(0+); en τ se alcanza el 63,2 %; a 5τ, ≈ 99,3 %.",900,26,FG)
export(im,CS,1,OUT)
# RL
im,d=page(CS,"Circuito RL serie","02: primer orden, salida en la corriente",2,6,"CIRCUITOS")
box(d,(60,258,1020,592),"Ley de tensiones de Kirchhoff")
circuit(d,"RL",379)
text(d,(560,331),"Vi = R·i + vL",31,TEAL,True)
text(d,(560,375),"vL = L·di/dt",31,TEAL,True)
text(d,(560,430),"L·di/dt + R·i = Vi",29,FG,True)
text(d,(560,490),"τ = L/R  [s]",34,GOLD,True)
text(d,(560,528),"H(s) = I(s)/Vi(s) (CI = 0)",25,FG);text(d,(560,558),"= 1/(L·s + R)",25,FG)
box(d,(60,610,1020,1019),"Ante un escalón V, desde i(0) = 0")
plot(d,(158,754,978,920),5,1.1,[(x,1-np.exp(-x),TEAL,False),(x,np.exp(-x),BLUE,False)],[(i,str(i)) for i in range(6)],[(0,"0"),(.5,"0,5"),(1,"1")],"t/τ","Normalizado",True)
legend(d,180,682,[("i/(V/R)",TEAL)],24);legend(d,425,682,[("vL/V",BLUE)],24)
box(d,(60,1036,1020,1252),"Para un escalón constante Vi = V (t ≥ 0)")
text(d,(85,1103),"i(t) = V/R + [i(0) − V/R]·exp(−t/τ)",33,TEAL,True)
wrapped(d,(85,1152),"Ejemplo: L = 100 mH; R = 10 Ω → τ = 10 ms. iL(0−) = iL(0+); en τ se alcanza el 63,2 %; a 5τ, ≈ 99,3 %.",900,26,FG)
export(im,CS,2,OUT)
# RLC model
im,d=page(CS,"Circuito RLC serie","03: segundo orden, salida en el capacitor",3,6,"CIRCUITOS")
box(d,(60,258,1020,579),"Ley de tensiones y variables de estado")
circuit(d,"RLC",384,True)
text(d,(730,349),"Vi = R·i + vL + vC",25,TEAL,True)
text(d,(730,394),"vL = L·di/dt",28,FG,True)
text(d,(730,438),"i = C·dvC/dt",28,FG,True)
text(d,(730,483),"Estados: i, vC",25,GOLD,True)
text(d,(730,522),"EL = Li²/2",22,MUTED)
text(d,(730,546),"EC = CvC²/2",22,MUTED)
box(d,(60,597,1020,876),"Ecuación diferencial y función de transferencia")
text(d,(85,668),"LC·d²vC/dt² + RC·dvC/dt + vC = Vi",35,TEAL,True)
text(d,(85,727),"H(s) = vC(s)/Vi(s) = 1/(LC·s² + RC·s + 1)",31,FG,True)
wrapped(d,(85,791),"La función de transferencia supone condiciones iniciales nulas. Dos elementos independientes almacenan energía: L y C.",902,26,FG)
box(d,(60,893,1020,1252),"Forma estándar")
text(d,(85,958),"Ecuación característica normalizada:",26,MUTED)
text(d,(85,1000),"s² + 2αs + ω₀² = 0",37,TEAL,True)
text(d,(85,1061),"ω₀ = 1/√(LC)  [rad/s]",31,FG,True)
text(d,(585,1061),"ξ = (R/2)√(C/L)",31,FG,True)
text(d,(85,1115),"α = R/(2L); ξ = α/ω₀",29,BLUE,True)
wrapped(d,(85,1173),"ω₀ (= ωn): frecuencia natural; ξ: coeficiente de amortiguamiento adimensional. Para R, L y C positivos, los polos son estables.",900,26,FG)
export(im,CS,3,OUT)
# RLC damping
im,d=page(CS,"Amortiguamiento del RLC","04: del régimen oscilatorio al sobreamortiguado",4,6,"CIRCUITOS")
box(d,(60,258,1020,665),"Escalón unitario: misma L y C, distinta R")
theta=np.linspace(0,40,1000)
def step(z,t):
    if z==0:return 1-np.cos(t)
    if z==1:return 1-(1+t)*np.exp(-t)
    if z<1:
        w=math.sqrt(1-z*z);return 1-np.exp(-z*t)*(np.cos(w*t)+z/w*np.sin(w*t))
    r=np.sqrt(z*z-1);a=-z+r;b=-z-r
    return 1+(b*np.exp(a*t)-a*np.exp(b*t))/(a-b)
plot(d,(152,405,972,574),40,2.1,[(theta,step(.25,theta),TEAL,False),(theta,step(1,theta),GOLD,False),(theta,step(4,theta),BLUE,False),(theta,step(0,theta),MUTED,True)],[(i,str(i)) for i in (0,10,20,30,40)],[(0,"0"),(1,"1"),(2,"2")],"ω₀·t","vC/V")
legend(d,150,329,[("ξ = 0 (ideal)",MUTED)],23);legend(d,390,329,[("0,25",TEAL)],23);legend(d,565,329,[("1",GOLD)],23);legend(d,720,329,[("4",BLUE)],23)
box(d,(60,681,1020,1031),"Polos y resistencia crítica")
text(d,(85,745),"Rcrit = 2√(L/C)",36,TEAL,True)
rules=[("R = 0","Sin amortiguamiento; oscilación persistente",MUTED),("0 < R < Rcrit","Subamortiguado; ωd = √(ω₀² − α²)",TEAL),("R = Rcrit","Críticamente amortiguado; polo doble",GOLD),("R > Rcrit","Sobreamortiguado; dos polos reales",BLUE)]
y=807
for k,body,c in rules:
    text(d,(85,y),k,25,c,True);text(d,(380,y),body,25,FG);y+=50
box(d,(60,1048,1020,1252),"Ejemplo: L = 100 mH; C = 100 µF")
text(d,(85,1113),"ω₀ ≈ 316,23 rad/s     Rcrit ≈ 63,25 Ω",31,TEAL,True)
wrapped(d,(85,1166),"R ≈ 15,81 Ω → ξ = 0,25; R ≈ 63,25 Ω → ξ = 1; R ≈ 252,98 Ω → ξ = 4. Las curvas fueron calculadas para este modelo.",902,26,FG)
export(im,CS,4,OUT)

# Parallel equivalent course distinguishes series versus parallel damping.
im,d=page(CS,"RLC paralelo","05: ecuación natural y respuesta total",5,6,"CIRCUITOS")
box(d,(60,258,1020,690),"RLC paralelo ideal: sin excitación externa")
yt=400;yb=575
wire(d,(170,yt),(510,yt));wire(d,(170,yb),(510,yb))
# Vertical resistor as rectangle with leads
wire(d,(170,yt),(170,460));d.rectangle((158,460,182,514),outline=FG,fill=PANEL,width=3);wire(d,(170,514),(170,yb))
text(d,(136,486),"R",27,FG,True,"rm")
coil_v(d,340,yt,yb);cap_v(d,510,yt,yb)
for x in (170,340,510):
 for yy in (yt,yb):d.ellipse((x-5,yy-5,x+5,yy+5),fill=TEAL)
gnd(d,340,yb);text(d,(545,425),"+",25,TEAL,True);text(d,(545,477),"v(t)",25,TEAL,True);text(d,(545,537),"−",25,TEAL,True)
text(d,(650,365),"KCL:",30,TEAL,True)
text(d,(650,418),"v/R + iL + C dv/dt = 0",25,FG,True)
text(d,(650,479),"α = 1/(2RC)",34,TEAL,True)
text(d,(650,535),"ω₀ = 1/√(LC)",30,FG,True)
text(d,(85,628),"d²v/dt² + 2α·dv/dt + ω₀²·v = 0",30,TEAL,True)
box(d,(60,710,1020,1000),"Polos: serie y paralelo")
text(d,(85,780),"s = −α ± √(α² − ω₀²)",37,TEAL,True)
wrapped(d,(85,836),"α² > ω₀²: sobreamortiguado. α² = ω₀²: crítico. α² < ω₀²: subamortiguado (si α > 0). La resistencia crítica depende de la conexión.",905,27)
text(d,(85,945),"Serie: Rcrit = 2√(L/C)     Paralelo: Rcrit = ½√(L/C)",29,GOLD,True)
box(d,(60,1017,1020,1252),"Respuesta total = natural + forzada")
wrapped(d,(85,1082),"Natural: solución homogénea. Forzada: una solución particular. Las constantes de la solución total se fijan con vC(0+) e iL(0+), iguales a sus valores en 0− si no hay impulsos ideales.",900,27)
export(im,CS,5,OUT)

# Procedimiento de reducción y condiciones iniciales: equivalentes vistos desde el elemento.
im,d=page(CS,"Transitorio de primer orden","06: Reducir la red y plantear condiciones",6,6,"CIRCUITOS")
box(d,(60,260,1020,642),"RC: equivalente de Thévenin")
text(d,(85,335),"VTh",28,TEAL,True)
# Source and resistor series, capacitor output
wire(d,(210,380),(390,380));resistor(d,390,610,380,"RTh");wire(d,(610,380),(770,380))
wire(d,(770,380),(770,420));cap_v(d,770,420,535);wire(d,(770,535),(770,570),(210,570))
d.ellipse((175,440,245,510),outline=FG,width=3);wire(d,(210,380),(210,440));wire(d,(210,510),(210,570));text(d,(210,451),"+",25,FG,True,"mm");text(d,(210,493),"−",25,FG,True,"mm")
text(d,(85,592),"τ = RTh·C;  vC(∞) = VTh",31,TEAL,True)
box(d,(60,660,1020,1017),"RL: equivalente de Norton")
wire(d,(180,765),(780,765));wire(d,(180,932),(780,932));wire(d,(180,765),(180,815));wire(d,(180,885),(180,932))
d.ellipse((145,815,215,885),outline=FG,width=3);arrow(d,(180,867),(180,833),TEAL,3);text(d,(130,850),"IN",26,TEAL,True,"rm")
wire(d,(480,765),(480,790));d.rectangle((468,790,492,907),outline=FG,width=3);wire(d,(480,907),(480,932));text(d,(510,850),"RN",26,FG,True)
coil_v(d,780,765,932);text(d,(85,965),"τ = L/RN;  iL(∞) = IN",31,TEAL,True)
box(d,(60,1034,1020,1252),"Tres instantes clave")
wrapped(d,(85,1108),"0−: antes de conmutar. 0+: vC e iL son continuos sin impulsos. Con R eq. positiva finita y excitación constante: x(∞) es el régimen final. A 5τ ≈ 99,3 % del cambio. x(t) = x(∞) + [x(0+) − x(∞)]·e^(−t/τ).",905,28,FG,False,6)
export(im,CS,6,OUT)
