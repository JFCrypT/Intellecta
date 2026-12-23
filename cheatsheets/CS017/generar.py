from pathlib import Path
import os,sys, math, hashlib,json
from PIL import ImageFont
import numpy as np
from scipy.signal import TransferFunction, step

HERE=Path(__file__).resolve().parent
PARENT=HERE.parent
FALLBACK=HERE.parents[1]/'last-final'/'cheatsheets'
sys.path.insert(0,str(PARENT if (PARENT/'style.py').exists() else FALLBACK))
import style
from style import *

assets=Path(os.getenv('INTELLECTA_ASSETS_DIR',str(HERE.parents[1]/'assets')))
if (assets/'identidad'/'Intellecta_Imagen_Perfil.png').exists():
 style.LOGO=assets/'identidad'/'Intellecta_Imagen_Perfil.png'
 style.FONT_DIR=assets/'fonts'
CS='CS017'; N=8
MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'

def page1(title,sub,i):
 return page(CS,title,sub,i,N,'SOFTWARE')
def code(d,rect,lines,title="GNU Octave",size=29):
 box(d,rect,title,GOLD)
 f=ImageFont.truetype(MONO,size)
 x0,y0,x1,y1=rect
 y=y0+73
 for ln in lines:
  assert d.textlength(ln,font=f)<=x1-x0-52,(ln,d.textlength(ln,font=f),rect)
  d.text((x0+26,y),ln,font=f,fill=MUTED if ln.lstrip().startswith('%') else FG)
  y+=size+10
 assert y<=y1-10,(title,y,rect)
def ptext(d,xy,content,w=908,size=26,color=FG):
 y=wrapped(d,xy,content,w,size,color,spacing=5);return y
def graph(d,rect,xlim,ylim,xt,yt,xlab,ylab):
 x0,y0,x1,y1=rect
 def xy(x,y): return x0+(x-xlim[0])/(xlim[1]-xlim[0])*(x1-x0),y1-(y-ylim[0])/(ylim[1]-ylim[0])*(y1-y0)
 for x,l in xt:
  px,_=xy(x,0);line(d,(px,y0),(px,y1),BORDER,1);text(d,(px,y1+12),l,21,MUTED,False,'mt')
 for y,l in yt:
  _,py=xy(0,y);line(d,(x0,py),(x1,py),BORDER,1);text(d,(x0-13,py),l,21,MUTED,False,'rm')
 line(d,(x0,y0),(x0,y1),MUTED,2);line(d,(x0,y1),(x1,y1),MUTED,2)
 text(d,(x0,y0-16),ylab,23,MUTED,False,'lb');text(d,(x1,y1+48),xlab,23,MUTED,False,'rt')
 return xy
def curve(d,xy,x,y,col=TEAL):
 d.line([xy(float(a),float(b)) for a,b in zip(x,y)],fill=col,width=5,joint='curve')
def point(d,xy,x,y,col=GOLD):
 xx,yy=xy(x,y);d.ellipse((xx-7,yy-7,xx+7,yy+7),fill=col)
def save(im,i):export(im,CS,i,HERE)
def ground(d,x,y):
 line(d,(x,y),(x,y+10),MUTED,3)
 for k,w in enumerate([36,24,12]):
  line(d,(x-w/2,y+10+k*8),(x+w/2,y+10+k*8),MUTED,3)

# 1 — RC from topology
im,d=page1('GNU Octave','Circuitos y control • modelos, análisis y gráficos',1)
box(d,(60,262,1020,566),'Circuito RC pasa bajos')
# schematic horizontal R to output; C to ground
line(d,(164,380),(400,380),FG,4)
d.rectangle((400,355,572,405),outline=FG,width=4,fill=PANEL)
text(d,(486,338),'R = 1 kΩ',27,BLUE,True,'mb')
line(d,(572,380),(813,380),FG,4)
d.ellipse((806,373,820,387),fill=TEAL)
line(d,(813,380),(813,429),FG,4)
line(d,(780,429),(846,429),BLUE,5);line(d,(780,448),(846,448),BLUE,5)
line(d,(813,448),(813,477),FG,4);ground(d,813,477)
text(d,(172,368),'Vi',27,TEAL,True,'lb')
text(d,(840,367),'Vc',27,TEAL,True,'lb')
text(d,(765,453),'C = 100 µF',25,BLUE,False,'rt')
text(d,(88,519),'Entrada Vi; salida Vc. Componentes ideales.',25,MUTED)
box(d,(60,583,1020,786),'Transferencia de tensión')
text(d,(540,696),'H(s) = Vc(s)/Vi(s) = 1/(1 + RCs)',36,FG,True,'mm')
text(d,(540,751),'τ = RC = 0,1 s   •   polo: −10 s⁻¹',26,TEAL,True,'mm')
code(d,(60,804,1020,1110),['pkg load control;', "s = tf('s');", 'R = 1e3; C = 100e-6;', 'tau = R*C;', 'H = 1/(1 + tau*s);'],size=28)
ptext(d,(85,1132),'Requiere el paquete control instalado. C en faradios, R en ohmios y s como variable de Laplace.',888,26,MUTED)
ptext(d,(85,1208),'Si falta el paquete: pkg install -forge control',890,23,GOLD)
save(im,1)

# 2
im,d=page1('Respuesta al escalón','RC • excitación de 1 V y estado inicial nulo',2)
code(d,(60,262,1020,473),['t = 0:0.001:0.5;', 'figure; step(H,t); grid on;', 'pole(H), dcgain(H)'],title='Continuar con el RC de la lámina 1')
box(d,(60,490,1020,1040),'Salida en el capacitor')
xy=graph(d,(153,618,948,932),(0,.5),(0,1.1),[(x,f'{x:.1f}'.replace('.',',')) for x in np.arange(0,.51,.1)],[(x,l) for x,l in [(0,'0'),(.632,'0,632'),(1,'1')]],'t [s]','Vc [V]')
t=np.linspace(0,.5,501);curve(d,xy,t,1-np.exp(-t/.1))
line(d,xy(.1,0),xy(.1,1-np.exp(-1)),GOLD,2);point(d,xy,.1,1-np.exp(-1))
x,y=xy(.1,.632);text(d,(x+19,y+20),'63,2 %',25,GOLD,True)
box(d,(60,1057,1020,1242),'Interpretación')
text(d,(85,1120),'Polo −10 s⁻¹; ganancia estática igual a 1.',26,FG)
text(d,(85,1161),'A t = τ, Vc ≈ 0,632 V; a 5τ, ≈ 0,993 V.',26,TEAL,True)
save(im,2)

# 3
im,d=page1('Bode: respuesta en frecuencia','El mismo RC • frecuencia angular en rad/s',3)
code(d,(60,262,1020,471),['w = logspace(-1,3,400);','figure; bode(H,w); grid on;','fc = 1/(2*pi*tau)'],title='Magnitud, fase y corte')
box(d,(60,488,1020,1102),'Bode del pasa bajos')
xx=np.linspace(-1,3,401); ww=10**xx
xy=graph(d,(157,595,947,786),(-1,3),(-42,2),[(k,str(10**k) if k>=0 else '0,1') for k in range(-1,4)],[(0,'0'),(-20,'−20'),(-40,'−40')],'','|H| [dB]')
curve(d,xy,xx,-10*np.log10(1+(ww*.1)**2))
point(d,xy,1,-10*np.log10(2)); xp,yp=xy(1,-3.0103)
text(d,(xp+17,yp+14),'−3,01 dB',24,GOLD,True)
xy=graph(d,(157,883,947,1031),(-1,3),(-95,5),[(k,str(10**k) if k>=0 else '0,1') for k in range(-1,4)],[(0,'0'),(-45,'−45'),(-90,'−90')],'ω [rad/s]','Fase [°]')
curve(d,xy,xx,-np.degrees(np.arctan(ww*.1)));point(d,xy,1,-45)
text(d,(85,1133),'ωc = 1/τ = 10 rad/s   →   fc ≈ 1,59 Hz',27,TEAL,True)
ptext(d,(85,1180),'A ωc: magnitud −3,01 dB, fase −45°. No confundir Hz con rad/s.',900,25,MUTED)
save(im,3)

# 4
im,d=page1('RLC de segundo orden','RLC serie • salida en C, condiciones iniciales nulas',4)
box(d,(60,261,1020,422),'Función de transferencia')
text(d,(540,357),'H₂(s) = 1/(LCs² + RCs + 1)',38,FG,True,'mm')
code(d,(60,437,1020,715),['R = 20; L = 0.1; C = 100e-6;', 'H2 = 1/(L*C*s^2 + R*C*s + 1);','pole(H2)', 't = 0:0.0001:0.08;', 'figure; step(H2,t); grid on;'],size=26)
box(d,(60,731,1020,1107),'Escalón unitario • respuesta subamortiguada')
xy=graph(d,(152,827,948,1010),(0,80),(0,1.5),[(k,str(k)) for k in range(0,81,20)],[(0,'0'),(.5,'0,5'),(1,'1'),(1.5,'1,5')],'t [ms]','Vc [V]')
tt=np.linspace(0,.08,801);_,yy=step(TransferFunction([1],[.1*100e-6,20*100e-6,1]),T=tt);curve(d,xy,tt*1000,yy)
line(d,xy(0,1),xy(80,1),MUTED,1)
text(d,(85,1132),'Polos: −100 ± j300 s⁻¹  •  ωn ≈ 316 rad/s',26,TEAL,True)
ptext(d,(85,1180),'ξ = R/(2Lωn) ≈ 0,316. Los polos complejos con parte real negativa producen oscilación amortiguada.',900,25,MUTED)
save(im,4)

# 5
im,d=page1('Control: lazo cerrado','Realimentación unitaria negativa • ganancia K = 2',5)
box(d,(60,262,1020,498),'Diagrama de bloques')
def blk(x,y,w,label):
 d.rounded_rectangle((x-w/2,y-34,x+w/2,y+34),radius=8,fill='#194150',outline=BLUE,width=2)
 text(d,(x,y),label,29,FG,True,'mm')
# labels and feedback
arrow(d,(122,377),(240,377),TEAL,4);text(d,(130,354),'R(s)',24,FG,False,'lb')
d.ellipse((240,355,284,399),outline=TEAL,width=3,fill=PANEL);text(d,(262,376),'Σ',28,FG,True,'mm')
text(d,(233,352),'+',24,TEAL,True,'rb');text(d,(240,408),'−',24,GOLD,True,'rb')
arrow(d,(284,377),(365,377),TEAL,4);blk(427,377,124,'K')
arrow(d,(489,377),(579,377),TEAL,4);blk(675,377,192,'G(s)')
arrow(d,(771,377),(940,377),TEAL,4);text(d,(930,354),'C(s)',24,FG,False,'rb')
line(d,(860,377),(860,456),GOLD,3);line(d,(860,456),(262,456),GOLD,3);arrow(d,(262,456),(262,400),GOLD,3)
box(d,(60,514,1020,678),'Transferencia global')
text(d,(540,607),'G(s) = 1/[s(s + 2)]',30,FG,True,'mm')
text(d,(540,648),'T(s) = KG/(1 + KG) = 2/(s² + 2s + 2)',28,TEAL,True,'mm')
code(d,(60,694,1020,990),['G = 1/(s*(s+2));','K = 2;','T = feedback(K*G,1);','pole(T), dcgain(T)','figure; step(T,0:0.01:8); grid on;'],size=27)
box(d,(60,1006,1020,1240),'Resultados')
text(d,(85,1070),'Polos: −1 ± j   →   modelo estable.',28,TEAL,True)
text(d,(85,1116),'Ganancia estática: 1 (seguimiento del escalón).',26,FG)
ptext(d,(85,1160),'feedback(G,H) calcula el lazo negativo por defecto. Confirmá los polos del lazo cerrado, no solo los de G.',900,24,MUTED)
save(im,5)

# 6
im,d=page1('Compará ganancias','Misma planta • explorá el efecto antes de ajustar',6)
code(d,(60,262,1020,606),['t = 0:0.01:8;','figure; hold on;','for k = [0.5 2 8]','  [y,tt] = step(feedback(k*G,1),t);','  plot(tt,y);','end; grid on; hold off;','legend("K=0.5","K=2","K=8");'],size=27)
box(d,(60,622,1020,1066),'Respuesta al escalón en lazo cerrado')
xy=graph(d,(155,720,946,932),(0,8),(0,1.4),[(k,str(k)) for k in range(0,9,2)],[(0,'0'),(.5,'0,5'),(1,'1'),(1.4,'1,4')],'t [s]','c(t)')
t=np.linspace(0,8,801)
for k,col in [(.5,BLUE),(2,TEAL),(8,GOLD)]:
 _,y=step(TransferFunction([k],[1,2,k]),T=t);curve(d,xy,t,y,col)
for x,k,c in [(170,'K = 0,5',BLUE),(460,'K = 2',TEAL),(725,'K = 8',GOLD)]:
 line(d,(x,1030),(x+44,1030),c,5);text(d,(x+56,1030),k,23,FG,False,'lm')
ptext(d,(85,1092),'Más K puede acelerar el seguimiento, pero aquí aumenta el sobreimpulso. Para K > 0, los polos tienen parte real negativa.',900,26,FG)
text(d,(85,1180),'figure; rlocus(G); grid on;',30,GOLD,True)
text(d,(85,1220),'Visualiza cómo se desplazan los polos al variar K.',25,MUTED)
save(im,6)

# 7 — Lugar de raíces calculado con Octave (Control 4.1.1).
im,d=page1('Lugar de las raíces','Misma planta G(s) = 1/[s(s + 2)]; H(s) = 1',7)
box(d,(60,262,1020,427),'Condiciones de fase y de módulo (K > 0)')
text(d,(540,337),'arg[G(s)H(s)] = (2m + 1)·180°, m entero',28,FG,True,'mm')
text(d,(540,389),'|KG(s)H(s)| = 1  →  K = 1/|G(s)H(s)|',29,TEAL,True,'mm')
box(d,(60,444,1020,1074),'Plano s • polos del lazo cerrado')
# Native samples written by verificar_octave.m; compute markers independently.
raw=np.loadtxt(HERE/'rlocus_octave.tsv',delimiter='\t')
xs,ys=(-2.5,.6),(-3,3)
x0,y0,x1,y1=143,545,947,981
def loc(a,b):return x0+(a-xs[0])/(xs[1]-xs[0])*(x1-x0),y1-(b-ys[0])/(ys[1]-ys[0])*(y1-y0)
for a in [-2,-1,0]:
 x,y=loc(a,0);line(d,(x,y0),(x,y1),BORDER,1)
 text(d,(x,y1+10),str(a).replace('-','−'),21,MUTED,False,'mt')
for b in [-2,-1,0,1,2]:
 x,y=loc(0,b);line(d,(x0,y),(x1,y),BORDER,1)
 text(d,(x0-11,y),str(b).replace('-','−'),21,MUTED,False,'rm')
# imaginary axis and real axis
arrow(d,loc(0,-3),loc(0,3),MUTED,2,12)
arrow(d,loc(-2.5,0),loc(.6,0),MUTED,2,12)
text(d,(941,loc(0,0)[1]+12),'Re(s)',23,MUTED,False,'rt')
text(d,(loc(0,0)[0]-12,y0-17),'Im(s)',23,MUTED,False,'rb')
text(d,(161,y0-17),'σ, ω en s⁻¹',22,MUTED)
for i in [1,3]:
 curve(d,loc,raw[:,i],raw[:,i+1],TEAL)
# extend last tiny gap to exact K=8 marker, verified by closed-loop poles.
for z in np.roots([1,2,8]):
 idx=np.argmin(abs((raw[-1,[1,3]]+1j*raw[-1,[2,4]])-z))
 last=raw[-1,1+2*idx]+1j*raw[-1,2+2*idx]
 line(d,loc(last.real,last.imag),loc(z.real,z.imag),TEAL,5)
# Marks of the initial open-loop poles at K=0
for a in [-2,0]:
 x,y=loc(a,0)
 line(d,(x-10,y-10),(x+10,y+10),FG,4)
 line(d,(x-10,y+10),(x+10,y-10),FG,4)
# Direction of movement with increasing K, towards the break and away vertically
for v,w in [((-1.88,0),(-1.73,0)),((-.12,0),(-.27,0)),((-1,1.45),(-1,1.9)),((-1,-1.45),(-1,-1.9))]:
 arrow(d,loc(*v),loc(*w),TEAL,4,12)
# selected gains
for k,c in [(.5,BLUE),(1,RED),(2,TEAL),(8,GOLD)]:
 pp=np.roots([1,2,k])
 for z in pp:
  x,y=loc(z.real,z.imag)
  d.ellipse((x-9,y-9,x+9,y+9),fill=c,outline=BG,width=2)
# label without overlapping
x,y=loc(-1,0);text(d,(x,y+31),'K = 1',24,RED,True,'mt')
x,y=loc(-1,1);text(d,(x+20,y-2),'K = 2',24,TEAL,True,'lm')
x,y=loc(-1,-1);text(d,(x+20,y-2),'K = 2',24,TEAL,True,'lm')
for v in [-math.sqrt(7),math.sqrt(7)]:
 x,y=loc(-1,v);text(d,(x+20,y),'K = 8',23,GOLD,True,'lm')
for a in [-1-math.sqrt(.5),-1+math.sqrt(.5)]:
 x,y=loc(a,0);text(d,(x,y-19),'K=0,5',21,BLUE,True,'mb')
text(d,(177,1032),'×  polos abiertos (K = 0)',24,FG,True)
text(d,(590,1032),'→  K creciente',24,TEAL,True)
text(d,(85,1101),'La fase determina si el punto está en el lugar.',26,FG,True)
text(d,(85,1145),'El módulo determina K = |s(s + 2)|.',26,TEAL,True)
ptext(d,(85,1189),'K = 1: polo doble en −1. Para K > 1, par conjugado sobre Re(s) = −1. No hay ceros finitos.',900,25,MUTED)
save(im,7)

# 8 — interpretar el lugar de raíces
im,d=page1('Cómo leer rlocus','La posición de los polos anticipa la respuesta temporal',8)
code(d,(60,262,1020,491),['figure; rlocus(G,0.025,0,8); grid on;', 'for k = [0.5 1 2 8]', '  pole(feedback(k*G,1))','end'],title='Graficar y consultar polos a valores de K',size=26)
box(d,(60,507,1020,843),'Valores de K y polos calculados')
headers=['K','Polos [s⁻¹]','ξ','Régimen']
cols=[100,250,610,755]
for x,h in zip(cols,headers):text(d,(x,575),h,25,TEAL,True)
line(d,(85,613),(995,613),BORDER,2)
rows=[('0,5','−1,707; −0,293','1,414','Sobreamort.'),('1','−1 (doble)','1','Crítico'),('2','−1 ± j','0,707','Subamort.'),('8','−1 ± j2,646','0,354','Subamort.')]
for j,row in enumerate(rows):
 y=628+j*49
 if j%2:d.rounded_rectangle((81,y-4,998,y+39),radius=8,fill='#123542')
 for x,val in zip(cols,row):
  text(d,(x,y),val,25,FG,False)
box(d,(60,859,1020,1129),'Ejemplo: ¿s = −1 + j pertenece al lugar?')
text(d,(85,925),'Fase: arg(s) = 135°, arg(s + 2) = 45°',26,FG,False)
text(d,(85,969),'arg G(s) = −(135° + 45°) = −180°: sí.',26,TEAL,True)
text(d,(85,1013),'Módulo: K = |s(s + 2)| = √2 · √2 = 2.',26,GOLD,True)
text(d,(85,1057),'En s = −1: K = |(−1)(1)| = 1 (polo doble).',24,MUTED)
ptext(d,(85,1149),'En este ejemplo K > 0 da polos estables. Para K > 1, ξ = −Re(p)/|p| = 1/√K: al subir K disminuye ξ y aumenta el sobreimpulso.',900,25,MUTED)
save(im,8)

items=[]
for i in range(1,N+1):
 p=HERE/f'{CS}_{i:02}.png'
 with Image.open(p) as x: assert x.mode=='RGB' and x.size==(1080,1350)
 items.append({'nombre':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size})
manifest={'id':CS,'version':'v1.2','archivos':items}
(HERE/'MANIFEST_REVISION.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print('PASS',len(items),'valid PNGs')
