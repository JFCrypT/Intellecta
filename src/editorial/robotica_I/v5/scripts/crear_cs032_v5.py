from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
P=Path(__file__).resolve().parent.parent
D=P/'cs_v5';D.mkdir(exist_ok=True)
B=(P/'base_v4'/'cs_v4') if (P/'base_v4'/'cs_v4').exists() else P.parent/'robotica_i_publicacion'/'cs_v4'
BG='#071A28';BOX='#102B3B';GRID='#294757';W='#F5F7FA';C='#35E4DE';A='#FFC66D';M='#A7BEC9'
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def write(d,s,x,y,maxw=970,c=W,sz=34,bold=False):
 f=ImageFont.truetype(BOLD if bold else FONT,sz)
 while d.textlength(s,font=f)>maxw and sz>18:
  sz-=1;f=ImageFont.truetype(BOLD if bold else FONT,sz)
 assert d.textlength(s,font=f)<=maxw
 d.text((x,y),s,font=f,fill=c,anchor='lt')
def number(im,n):
 d=ImageDraw.Draw(im);d.rectangle((835,30,1035,80),fill=BG);write(d,f'CS032  •  {n}/5',862,45,167,M,25)
 return d
def box(d,y0,y1):d.rounded_rectangle((55,y0,1025,y1),radius=24,fill=BOX,outline=GRID,width=2)
for n,old in ((1,1),(2,2),(4,3),(5,4)):
 im=Image.open(B/f'CS032_v4.0_{old:02}.png').convert('RGB');d=number(im,n)
 if n==2:
  d.rectangle((55,1225,1020,1268),fill=BG);write(d,'Siguiente: de la posición a las velocidades.',65,1233,950,C,27,True)
 im.save(D/f'CS032_v5.0_{n:02}.png')
im=Image.open(B/'CS032_v4.0_03.png').convert('RGB');d=number(im,3)
d.rectangle((40,91,1040,1280),fill=BG)
write(d,'De la posición a la velocidad',55,110,970,W,53,True)
write(d,'Derivación temporal · brazo plano 2R',55,178,970,M,32)
d.line((55,221,1025,221),fill=GRID,width=2)
box(d,247,465)
write(d,'1. VARIABLES Y UNIDADES',75,265,930,C,27,True)
write(d,'q₁(t), q₂(t): ángulos articulares [rad]',75,310,930,W,35)
write(d,'dq₁/dt, dq₂/dt: velocidades angulares [rad/s]',75,355,930,C,34)
write(d,'x(t), y(t): posición [m]   •   dx/dt, dy/dt: velocidad [m/s]',75,408,930,W,29)
box(d,482,715)
write(d,'2. CINEMÁTICA DIRECTA (L₁, L₂ constantes)',75,500,930,C,27,True)
write(d,'x = L₁ cos q₁ + L₂ cos(q₁ + q₂)',75,546,930,W,38)
write(d,'y = L₁ sin q₁ + L₂ sin(q₁ + q₂)',75,595,930,W,38)
write(d,'d cos(q₁(t))/dt = −sin(q₁(t)) · dq₁/dt',75,655,930,A,33)
box(d,732,1005)
write(d,'3. DERIVÁ Y AGRUPÁ',75,750,930,C,27,True)
write(d,'dx/dt = −L₁ sin q₁ · dq₁/dt',75,796,930,W,34)
write(d,'             − L₂ sin(q₁+q₂) · (dq₁/dt + dq₂/dt)',75,839,930,W,32)
write(d,'dy/dt = L₁ cos q₁ · dq₁/dt',75,892,930,W,34)
write(d,'             + L₂ cos(q₁+q₂) · (dq₁/dt + dq₂/dt)',75,935,930,W,32)
write(d,'4. MATRIZ JACOBIANA',75,1025,930,C,27,True)
# matrix explicit, with bracket and two color-coded columns
d.line((73,1074,73,1165),fill=W,width=3);d.line((73,1074,95,1074),fill=W,width=3);d.line((73,1165,95,1165),fill=W,width=3)
d.line((1005,1074,1005,1165),fill=W,width=3);d.line((983,1074,1005,1074),fill=W,width=3);d.line((983,1165,1005,1165),fill=W,width=3)
write(d,'−L₁ sin q₁ − L₂ sin(q₁+q₂)',104,1082,540,C,29)
write(d,'−L₂ sin(q₁+q₂)',660,1082,326,A,29)
write(d,' L₁ cos q₁ + L₂ cos(q₁+q₂)',104,1126,540,C,29)
write(d,' L₂ cos(q₁+q₂)',660,1126,326,A,29)
write(d,'J(q) · q̇ = ṗ   •   columnas: coeficientes de dq₁/dt y dq₂/dt',65,1192,954,W,31,True)
write(d,'Siguiente: ¿qué pasa cuando J pierde rango?',65,1240,950,C,26,True)
d.rectangle((40,1293,1035,1345),fill=BG);write(d,'Ángulos en radianes para derivar; dq/dt en rad/s.',55,1304,970,M,23)
im.save(D/'CS032_v5.0_03.png')
cap='''De los ángulos a la trayectoria de un brazo robótico: cinco láminas para resolver ejercicios.

1. Cinemática directa: calculá la posición de la punta.
2. Cinemática inversa: obtené las dos ramas.
3. Derivación temporal: de ángulos y sus velocidades al jacobiano.
4. Jacobiano: relacioná las velocidades y detectá singularidades.
5. Trayectoria: verificá el segmento y la continuidad de la rama.

Modelo planar ideal de dos articulaciones rotacionales. Guardá el carrusel para tener a mano fórmulas y ejemplos.

#Intellecta #Robotica #RoboticaMatematica #Cinematica #CinematicaDirecta #CinematicaInversa #Jacobiano #AlgebraLineal #Ingenieria #MatematicaAplicada
'''
(D/'CAPTION_CS032_V5.txt').write_text(cap)
