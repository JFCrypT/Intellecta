"""CS005: modelos canónicos de primer y segundo orden; curvas numéricas propias."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from style import *
from control_style import *
import numpy as np
from scipy.signal import TransferFunction, step
CS="CS005";TOTAL=5
def graph(d, rect, xlim, ylim, xticks, yticks, xlabel, ylabel):
 x0,y0,x1,y1=rect
 def xy(x,y):return x0+(x-xlim[0])/(xlim[1]-xlim[0])*(x1-x0),y1-(y-ylim[0])/(ylim[1]-ylim[0])*(y1-y0)
 for x,l in xticks:
  u,v=xy(x,ylim[0]);line(d,(u,y0),(u,y1),BORDER,1)
  text(d,(u,y1+14),l,23,MUTED,False,"mt")
 for y,l in yticks:
  u,v=xy(xlim[0],y);line(d,(x0,v),(x1,v),BORDER,1)
  text(d,(x0-12,v),l,23,MUTED,False,"rm")
 line(d,(x0,y1),(x1,y1),MUTED,3);line(d,(x0,y0),(x0,y1),MUTED,3)
 text(d,(x1,y1+53),xlabel,25,MUTED,False,"rt");text(d,(x0,y0-12),ylabel,25,MUTED,False,"lb")
 return xy
def plot(d,xy,t,y,col,w=5):
 pts=[xy(float(x),float(z)) for x,z in zip(t,y)]
 d.line(pts,fill=col,width=w,joint="curve")
# 1
im,d=page(CS,"Sistema de primer orden","Modelo estándar sin ceros • K ≠ 0, T > 0",1,TOTAL,"CONTROL")
box(d,(60,260,1020,462),"Función de transferencia y polo")
eq(im,(540,349),r"G(s)=\frac{C(s)}{R(s)}=\frac{K}{T s+1}",37,FG,"mm")
eq(im,(540,422),r"T s+1=0\quad\Rightarrow\quad p=-1/T",31,TEAL,"mm")
box(d,(60,478,1020,646),"Parámetros")
text(d,(87,546),"K: ganancia estática (salida / entrada)",29,FG)
text(d,(87,594),"T: constante de tiempo [s]",29,FG)
box(d,(60,662,1020,1129),"Escalón unitario • condiciones iniciales nulas")
xy=graph(d,(150,766,953,1032),(0,5),(0,1.1),[(i,str(i)) for i in range(6)],[(0,"0"),(.632,"0,632"),(1,"1")],"t/T","c/K")
tt=np.linspace(0,5,251); yy=1-np.exp(-tt); plot(d,xy,tt,yy,TEAL,6)
p=xy(1,1-np.exp(-1));d.ellipse((p[0]-7,p[1]-7,p[0]+7,p[1]+7),fill=GOLD)
line(d,xy(1,0),xy(1,1-np.exp(-1)),GOLD,2)
text(d,(p[0]+26,p[1]+18),"63,2 %",27,GOLD,True)
eq(im,(540,1169),r"c(t)=K(1-e^{-t/T}),\qquad t\geq 0",32,TEAL,"mm")
note(d,1204,"A T se alcanza el 63,2 % del valor final; cerca de 4T, el 98,2 %. Normalizado por K.",MUTED,24)
export(im,CS,1)
# 2
im,d=page(CS,"Sistema de segundo orden","Modelo estándar para K = 1; generalizado con K",2,TOTAL,"CONTROL")
box(d,(60,260,1020,470),"Función de transferencia")
eq(im,(540,371),r"M(s)=\frac{K\omega_n^2}{s^2+2\xi\omega_ns+\omega_n^2}",38,TEAL,"mm")
box(d,(60,486,1020,694),"Ecuación característica")
eq(im,(540,595),r"s^2+2\xi\omega_ns+\omega_n^2=0",39,FG,"mm")
text(d,(106,654),"s²: cuadrático",24,MUTED);text(d,(410,654),"2ξωn s: lineal",24,GOLD);text(d,(710,654),"ωn²: constante",24,BLUE)
box(d,(60,711,1020,1030),"¿Qué significa cada parámetro?")
for y,l,desc,col in [(790,"K","Ganancia estática (salida / entrada)",FG),(863,"ωn","Frecuencia natural no amortiguada [rad/s]",BLUE),(937,"ξ","Coeficiente de amortiguamiento [sin unidad]",GOLD)]:
 text(d,(86,y),l,34,col,True);text(d,(192,y+4),desc,27,FG)
box(d,(60,1047,1020,1238),"Polos")
eq(im,(540,1151),r"p_{1,2}=-\xi\omega_n\pm\omega_n\sqrt{\xi^2-1}",33,TEAL,"mm")
text(d,(85,1200),"Frecuencia natural en Hz: fn = ωn/(2π).",24,MUTED)
export(im,CS,2)
# 3 poles: small mini diagrams normalized omega_n=1.
im,d=page(CS,"Polos y amortiguamiento","Plano s normalizado: coordenadas p/ωn",3,TOTAL,"CONTROL")
def pole_panel(rect,title,desc,zeta,color):
 x0,y0,x1,y1=rect;box(d,rect,title,color)
 l,b,r,t=x0+60,y0+100,x1-32,y0+301
 # axes x from -4.25 to +.5; y -1.4..1.4
 def pos(re,im):return l+(re+4.25)/4.75*(r-l),b+(1.4-im)/2.8*(t-b)
 arrow(d,(l,pos(0,0)[1]),(r,pos(0,0)[1]),MUTED,2,10)
 arrow(d,(pos(0,0)[0],t),(pos(0,0)[0],b),MUTED,2,10)
 text(d,(r-6,pos(0,0)[1]+10),"Re",20,MUTED,False,"rt");text(d,(pos(0,0)[0]-7,b-6),"Im",20,MUTED,False,"rb")
 poles=np.roots([1,2*zeta,1])
 for p in poles:
  x,y=pos(p.real,p.imag);line(d,(x-8,y-8),(x+8,y+8),color,4);line(d,(x-8,y+8),(x+8,y-8),color,4)
 if zeta==1:
  x,y=pos(-1,0);text(d,(x-15,y-18),"×2",22,color,True,"rb")
 for v in (-1,1):
  x,y=pos(0,v);line(d,(x-5,y),(x+5,y),MUTED,1);text(d,(x+10,y),str(v),17,MUTED,False,"lm")
 for v in (-4,-2,0):
  x,y=pos(v,0)
  text(d,(x,y+14),str(v),19,MUTED,False,"mt")
 y=wrapped(d,(x0+26,y0+319),desc,x1-x0-52,25,FG,spacing=5)
 assert y<=y1-8
pole_panel((60,260,529,711),"ξ = 0: sin amortiguar","Polos ±jωn. Oscilación sostenida; no estabilidad asintótica.",0,GOLD)
pole_panel((551,260,1020,711),"0 < ξ < 1: subamort.","Ej. ξ = 0,25: polos complejos conjugados; oscilación decreciente.",.25,BLUE)
pole_panel((60,728,529,1179),"ξ = 1: crítico","Polo real doble −ωn. Respuesta sin sobreimpulso.",1,TEAL)
pole_panel((551,728,1020,1179),"ξ > 1: sobreamort.","Ej. ξ = 2: dos polos reales negativos y distintos.",2,RED)
note(d,1200,"Estabilidad asintótica de este modelo: ξ > 0. ξ < 0: polos en semiplano derecho.",MUTED,25)
export(im,CS,3)
# 4
im,d=page(CS,"Respuesta al escalón","K = 1, ωn = 1 rad/s • cuatro amortiguamientos",4,TOTAL,"CONTROL")
box(d,(60,260,1020,877),"Comparación normalizada • condiciones iniciales nulas")
xy=graph(d,(154,366,949,745),(0,12),(0,2.1),[(i,str(i)) for i in range(0,13,2)],[(i,str(i).replace(".",",")) for i in [0,.5,1,1.5,2]],"ωn t","c/K")
t=np.linspace(0,12,601)
for z,color in [(0,GOLD),(.25,BLUE),(1,TEAL),(2,RED)]:
 _,y=step(TransferFunction([1],[1,2*z,1]),T=t)
 plot(d,xy,t,y,color,4)
line(d,xy(0,1),xy(12,1),MUTED,2)
for x,z,c in [(143,"ξ = 0",GOLD),(350,"ξ = 0,25",BLUE),(600,"ξ = 1",TEAL),(810,"ξ = 2",RED)]:
 line(d,(x,839),(x+32,839),c,5);text(d,(x+43,839),z,22,FG,False,"lm")
box(d,(60,893,1020,1236),"Subamortiguado: 0 < ξ < 1")
eq(im,(540,974),r"\omega_d=\omega_n\sqrt{1-\xi^2}",32,BLUE,"mm")
eq(im,(294,1063),r"t_p=\frac{\pi}{\omega_d}",28,FG,"mm")
eq(im,(750,1063),r"MO\%=100e^{-\pi\xi/\sqrt{1-\xi^2}}\%",28,FG,"mm")
text(d,(294,1111),"Tiempo al primer máximo",23,MUTED,False,"mt");text(d,(750,1111),"Sobreelongación (% del valor final)",22,MUTED,False,"mt")
text(d,(85,1176),"Si 0 < ξ < 1, mayor ξ implica menor sobreimpulso.",26,TEAL,True)
export(im,CS,4)

# 5: parámetros temporales de la guía de ejercicios
im,d=page(CS,"Parámetros de diseño","Segundo orden subamortiguado • 0 < ξ < 1",5,TOTAL,"CONTROL")
box(d,(60,260,1020,704),"Sobreelongación y tiempo de establecimiento")
eq(im,(540,365),r"MO=e^{-\pi\xi/\sqrt{1-\xi^2}}",35,TEAL,"mm")
eq(im,(540,437),r"\xi=\frac{1}{\sqrt{1+(\pi/\ln MO)^2}}",34,FG,"mm")
eq(im,(540,541),r"t_s\approx\frac{4}{\xi\omega_n}\quad\mathrm{o}\quad\frac{4,6}{\xi\omega_n}",33,GOLD,"mm")
note(d,595,"Aproximaciones de estudio: 4 (teoría, banda ±2 %) y 4,6 (formulario). Comprobar la banda real; no son igualdades exactas.",MUTED,25)
box(d,(60,724,1020,963),"Número de oscilaciones completas")
eq(im,(540,826),r"n=\lfloor\frac{\omega_d t_s}{2\pi}\rfloor",38,TEAL,"mm")
note(d,904,"Redondear hacia abajo. El período es 2π/ωd.",MUTED,25)
box(d,(60,986,1020,1237),"Ejemplo • ξ = 0,5; ωn = 4 rad/s")
eq(im,(540,1090),r"\omega_d=3,464;\quad t_p=0,907\;s",32,FG,"mm")
eq(im,(540,1160),r"MO=0,163;\quad t_s\approx2,0\;s\;\mathrm{o}\;2,3\;s",30,TEAL,"mm")
export(im,CS,5)
