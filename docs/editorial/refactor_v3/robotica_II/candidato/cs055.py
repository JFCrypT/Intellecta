from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
D=Path("cs055");D.mkdir(exist_ok=True)
bg='#071A28'; wh='#F5F8FA'; cy='#35E4DE'; am='#FFC66D'; mt='#A7BEC9'
font='/usr/share/fonts/truetype/artifacts/inter/Inter_400Regular.ttf'
bold='/usr/share/fonts/truetype/artifacts/inter/Inter_700Bold.ttf'
slides=[
("Dos giros. ¿Qué cambia?", "Rotación espacial · ejes fijos", [
("Punto de partida", "Eje local y alineado con +Y global."),
("Secuencia A", "Z +90°, luego X +90° → −X"),
("Secuencia B", "X +90°, luego Z +90° → +Z"),
("Con vectores columna", "A = Rx Rz     B = Rz Rx"),
("Conclusión", "El orden importa: A ≠ B.")]),
("Matriz de orientación","Las columnas son los ejes locales",[
("Rz(90°)","[ 0  −1   0 ]\n[ 1    0   0 ]\n[ 0    0   1 ]"),
("Condiciones SO(3)","R transpuesta · R = I\ndet(R) = +1"),
("Vector local → global","v_global = R v_local"),
("Orientación ≠ posición","Una matriz R sola no indica dónde está el centro.")]),
("Tres ángulos, una ambigüedad","Euler intrínseco ZYX",[
("Composición", "R = Rz(ψ) Ry(θ) Rx(φ)"),
("Pitch θ = 90°","(ψ, θ, φ) = (0°, 90°, 0°)\n(ψ, θ, φ) = (60°, 90°, 60°)"),
("Misma matriz R","Sólo importa ψ − φ en esa inclinación."),
("Gimbal lock","Pérdida de independencia de las coordenadas.\nNo implica un robot físicamente inmóvil.")]),
("Cuatro números para girar", "Cuaterniones unitarios · orden escalar primero",[
("Eje n unitario, ángulo α", "q = (cos(α/2), n sen(α/2))"),
("Acción sobre vector", "v' = parte vectorial de q(0,v)q*"),
("Mismo ejemplo, dos productos","qxqz = (0,5; 0,5; −0,5; 0,5)\nqzqx = (0,5; 0,5; 0,5; 0,5)"),
("Doble cobertura", "q y −q representan la misma rotación."),
("Aplicación", "Componer orientaciones sin singularidad Euler.")])]
import textwrap
for i,(title,sub,blocks) in enumerate(slides,1):
 im=Image.new('RGB',(1080,1350),bg);d=ImageDraw.Draw(im)
 def fit(txt,size,face,maxw=940):
  f=ImageFont.truetype(face,size)
  while d.textlength(txt,font=f)>maxw and size>26:
   size-=1;f=ImageFont.truetype(face,size)
  return f
 def tx(txt,x,y,size,col=wh,b=False):d.text((x,y),txt,font=fit(txt,size,bold if b else font),fill=col)
 tx('INTELLECTA  /  ROBÓTICA MATEMÁTICA II',60,36,30,cy,True);tx(title,60,100,62,wh,True);tx(sub,60,185,35,mt)
 y=260
 h=940//len(blocks)
 for label,body in blocks:
  d.rounded_rectangle((49,y,1031,y+h-12),radius=22,fill='#102B3A',outline='#25424F',width=2)
  tx(label,72,y+14,34,cy,True)
  lines=body.split('\n')
  for j,t in enumerate(lines): tx(t,72,y+57+43*j,39,wh)
  y+=h
 tx(f'CS055   •   {i}/4      Guardá para resolver ejercicios.',60,1243,33,am,True)
 im.save(D/f'CS055_CANDIDATO_{i:02}.png')
# Draw the actual orientation axes, not arbitrary decorative rotation icons.
import numpy as np
def proj(v):
 x,y,z=v
 return np.array([.86*x-.60*y,.38*x+.38*y-z])
def triad(draw,origin,R,scale=95):
 o=np.array(origin)
 for v,c,label in zip(R.T,[cy,am,'#F398D7'],['x','y','z']):
  q=o+scale*proj(v)
  draw.line([tuple(o),tuple(q)],fill=c,width=5)
  u=q-o;u=u/np.linalg.norm(u);p=np.array([-u[1],u[0]])
  draw.polygon([tuple(q),tuple(q-u*16+p*7),tuple(q-u*16-p*7)],fill=c)
  draw.text(tuple(q+u*12),label,font=ImageFont.truetype(bold,25),fill=c)
 draw.ellipse((o[0]-4,o[1]-4,o[0]+4,o[1]+4),fill=wh)
A=np.array([[0,-1,0],[0,0,-1],[1,0,0]])
B=np.array([[0,0,1],[1,0,0],[0,1,0]])
I=np.eye(3); lock=np.array([[0,0,1],[0,1,0],[-1,0,0]])
for i in [1,3,4]:
 f=D/f'CS055_CANDIDATO_{i:02}.png'
 im=Image.open(f);d=ImageDraw.Draw(im)
 if i==1:
  # Panels 1..3: a small view of the local axes, same world projection.
  for j,R in enumerate([I,A,B]):
   triad(d,(905,260+j*188+105),R,43)
 elif i==3:
  triad(d,(902,260+235+105),lock,48)
 elif i==4:
  # Independent directions under the two products.
  for x,R in [(840,A),(940,B)]:triad(d,(x,260+2*188+110),R,35)
 im.save(f)
