"""EP037 deterministic original frames, 1080×1920 vertical."""
from pathlib import Path
import os,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
from io import BytesIO
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
from model import LABELS,growth,binary
W,H=1080,1920
BG='#071c29'; PANEL='#0b2b3c'; GRID='#214656'; WHITE='#f5f2e9'; MUTED='#b5c7d0'; CYAN='#0ed6c2'; AMBER='#ffc66a'; PINK='#ff829b'; LILAC='#c29aff'; GREEN='#85de91'; BLUE='#72bbff'; ORANGE='#ff9f6e'
HERE=Path(__file__).resolve().parent;ASSETS=next((p/'assets' for p in (HERE,*HERE.parents) if (p/'assets'/'identidad'/'Intellecta_Imagen_Perfil.png').exists()),HERE/'assets')
@lru_cache(None)
def font(n,b=False,mono=False):
 if mono:
  return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',n)
 root=Path(os.environ.get('INTELLECTA_FONT_DIR',str(ASSETS/'fonts')))
 files=('Inter-Bold.ttf','Inter_700Bold.ttf','Inter-Bold.otf') if b else ('Inter-Regular.ttf','Inter_400Regular.ttf','Inter-Regular.otf')
 p=next((r/f for r in (root,Path('/usr/share/fonts/truetype/artifacts/inter')) for f in files if (r/f).is_file()),None)
 if p is None:raise FileNotFoundError('Inter')
 return ImageFont.truetype(str(p),n)
def tx(d,xy,s,n=38,c=WHITE,b=False,anchor=None,mono=False):
 d.text(xy,str(s),font=font(n,b,mono),fill=c,anchor=anchor)
def center(d,y,s,n=42,c=WHITE,b=False):tx(d,(510,y),s,n,c,b,'mt')
def lines(d,y,ls,n=38,c=WHITE,b=False,gap=10):
 for s in ls:center(d,y,s,n,c,b);y+=n+gap
def panel(d,box,outline=GRID):d.rounded_rectangle(box,30,fill=PANEL,outline=outline,width=3)
def eq(im,y,s,maxw=810,n=29,dpi=190):
 buf=BytesIO();math_to_image(s,buf,dpi=dpi,format='png',color='black',prop=FontProperties(size=n))
 a=np.asarray(Image.open(buf).convert('RGB'));rgba=np.zeros((*a.shape[:2],4),np.uint8);rgba[:,:,:3]=(245,242,233);rgba[:,:,3]=255-a[:,:,0]
 b=Image.fromarray(rgba,'RGBA')
 if b.width>maxw:b=b.resize((maxw,round(b.height*maxw/b.width)),Image.Resampling.LANCZOS)
 im.paste(b,(510-b.width//2,y),b)
def arrow(d,a,b,c=CYAN,w=5):
 d.line((a,b),fill=c,width=w);th=math.atan2(b[1]-a[1],b[0]-a[0]);s=18
 d.polygon([b,(b[0]-s*math.cos(th-.45),b[1]-s*math.sin(th-.45)),(b[0]-s*math.cos(th+.45),b[1]-s*math.sin(th+.45))],fill=c)
SCENES=[
 ('01 / COMPLEJIDAD COMPUTACIONAL',['Mismo problema,','distinto costo'],['¿Por qué tanta diferencia','en comparaciones?']),
 ('02 / MODELO DE COSTO',['¿Qué medimos?'],['Costo temporal y espacial','según el tamaño n.']),
 ('03 / COTAS ASINTÓTICAS',['Big O, Ω y Θ'],['Superior, inferior y ajustada:','no son casos de ejecución.']),
 ('04 / CASOS DE ENTRADA',['Mejor, promedio','y peor caso'],['El promedio requiere definir','una distribución de entradas.']),
 ('05 / TRES CRECIMIENTOS',['Constante, logarítmico','y lineal'],['La búsqueda binaria requiere','un arreglo ordenado.']),
 ('06 / DIVIDIR Y COMBINAR',['Orden n log n'],['Merge sort: dividir, ordenar','y combinar.']),
 ('07 / BUCLES ENCADENADOS',['Cuadrático','y cúbico'],['Duplicar n: cuatro u ocho','veces más operaciones.']),
 ('08 / ENUMERACIÓN',['Exponencial','y factorial'],['Contamos alternativas, no','todo el costo de procesarlas.']),
 ('09 / ESCALA DE CRECIMIENTO',['Ocho familias','de crecimiento'],['Funciones representativas,','no segundos de ejecución.']),
 ('10 / MEMORIA AUXILIAR',['También importa','la memoria'],['Elegí el algoritmo según','el problema y los recursos.'])]
@lru_cache(None)
def base_cached(i):
 kick,title,sub=SCENES[i-1];im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
 logo=Image.open(ASSETS/'identidad'/'Intellecta_Imagen_Perfil.png').convert('RGB');im.paste(logo.resize((100,100)),(58,100))
 tx(d,(170,121),'INTELLECTA',31,WHITE,True);tx(d,(170,165),'INFORMÁTICA / ALGORITMOS',23,MUTED)
 tx(d,(956,147),f'{i:02}/10',28,CYAN,True,'rm');d.line((70,230,960,230),fill=GRID,width=3);tx(d,(72,270),kick,30,CYAN,True)
 lines(d,335,title,67,WHITE,True,2)
 d.rounded_rectangle((70,1508,950,1705),27,fill='#061623',outline=GRID,width=2);lines(d,1545,sub,44,WHITE,False,11);center(d,1760,'CONOCIMIENTO EN MOVIMIENTO',24,MUTED,True)
 return im
def bar(d,x,y,w,h,frac,c):
 d.rounded_rectangle((x,y,x+w,y+h),10,fill='#143947')
 d.rounded_rectangle((x,y,x+max(3,int(w*frac)),y+h),10,fill=c)
def array(d,x,y,values,active=None,cell=48,gap=3):
 for j,v in enumerate(values):
  xx=x+j*(cell+gap);ok=active is not None and j in active
  d.rounded_rectangle((xx,y,xx+cell,y+cell),8,fill='#11494f' if ok else BG,outline=CYAN if ok else GRID,width=2)
  tx(d,(xx+cell/2,y+cell/2),v,24,CYAN if ok else MUTED,ok,'mm')
def plot(d,box,series,yscale='linear',u=1):
 panel(d,box);a,b,c,e=box;left=a+92;right=c-42;top=b+52;bottom=e-72
 def X(n):return left+(right-left)*(n-2)/14
 def Y(y):
  if yscale=='log':return bottom-(bottom-top)*math.log10(max(y,1))/14
  return bottom-(bottom-top)*y/1600
 for n in (2,4,8,12,16):
  xx=X(n);d.line((xx,top,xx,bottom),fill=GRID,width=2);tx(d,(xx,bottom+17),n,25,MUTED,False,'mt')
 for k in (0,3,6,9,12,14):
  yy=bottom-(bottom-top)*k/14;d.line((left,yy,right,yy),fill=GRID,width=2);tx(d,(left-9,yy),f'10^{k}',23,MUTED,False,'rm')
 end=max(3,int(2+14*u))
 for vals,col in series:
  points=[(X(n),Y(vals[n-2])) for n in range(2,end+1)]
  if len(points)>1:d.line(points,fill=col,width=5,joint='curve')
 return X,Y
def frame(i,u=1.):
 u=max(0,min(1,u));im=base_cached(i).copy();d=ImageDraw.Draw(im)
 if i==1:
  center(d,554,'Entrada idéntica: 1.024 números',35,CYAN,True)
  array(d,114,620,[9,8,7,6,5,4,3,2,1],set(range(max(1,int(9*u)))),76,12)
  center(d,710,'Orden descendente → mismo resultado',31,MUTED)
  for y,name,val,c in [(820,'Inserción',523776,AMBER),(1070,'Merge sort',5120,CYAN)]:
   panel(d,(85,y,935,y+206));tx(d,(118,y+25),name,38,WHITE,True);tx(d,(890,y+27),f'{val:,}'.replace(',','.'),52,c,True,'rt')
   tx(d,(118,y+90),'comparaciones de claves',28,MUTED);bar(d,118,y+145,750,32,min(1,val/523776*u),c)
  center(d,1320,'102,3 veces las comparaciones',43,WHITE,True);center(d,1390,'No equivale a 102,3 veces el tiempo.',30,MUTED)
 elif i==2:
  panel(d,(85,455,935,710));center(d,486,'TAMAÑO DE ENTRADA',33,CYAN,True)
  eq(im,550,r'$n=\mathrm{cantidad\ de\ elementos}$',dpi=150)
  center(d,657,'Ejemplo: arreglo de n números',31,MUTED)
  for y,title,sub,c in [(765,'TIEMPO T(n)','Número de operaciones',CYAN),(1065,'ESPACIO S(n)','Memoria utilizada',AMBER)]:
   panel(d,(85,y,935,y+250),c if u<.95 and ((y==765 and u<.5) or (y==1065 and u>=.5)) else GRID);center(d,y+35,title,42,c,True);center(d,y+116,sub,34,WHITE);center(d,y+174,'Bajo un modelo de costo explícito',28,MUTED)
  center(d,1390,'No es un cronómetro.',36,WHITE,True)
 elif i==3:
  for y,label,meaning,formula,color in [(470,'O(g(n))','Cota superior',r'$0\leq f(n)\leq c\,g(n)$',CYAN),(685,'Ω(g(n))','Cota inferior',r'$0\leq c\,g(n)\leq f(n)$',AMBER),(900,'Θ(g(n))','Cota ajustada',r'$0\leq c_1g(n)\leq f(n)\leq c_2g(n)$',GREEN)]:
   panel(d,(85,y,935,y+197),color if u<.95 and int(u*3)==(y-470)//215 else GRID)
   tx(d,(118,y+20),label,39,color,True);tx(d,(890,y+28),meaning,32,MUTED,False,'rt')
   eq(im,y+89,formula,maxw=740,dpi=125)
  center(d,1135,'Para n ≥ n₀; constantes positivas fijas.',30,MUTED)
  panel(d,(85,1200,935,1450));eq(im,1220,r'$T(n)=3n^2+2n+1$',dpi=140);eq(im,1310,r'$3n^2\leq T(n)\leq6n^2\quad(n\geq1)$',dpi=125)
  center(d,1403,'T(n) es Θ(n²)',32,AMBER,True)
 elif i==4:
  center(d,546,'Búsqueda lineal, n = 8',36,CYAN,True)
  rows=[(640,'MEJOR','x = 1',1,CYAN),(875,'PROMEDIO','posición uniforme',4.5,AMBER),(1110,'PEOR','x = 8 o ausente',8,PINK)]
  for j,(y,name,v,count,c) in enumerate(rows):
   panel(d,(85,y,935,y+210));tx(d,(118,y+20),name,34,c,True);tx(d,(900,y+23),v,29,MUTED,False,'rt')
   arr=[1,2,3,4,5,6,7,8];array(d,126,y+74,arr,set(range(min(8,max(1,int(count*u))))) if j!=1 else None,70,25)
   tx(d,(118,y+165),('1 comparación' if j==0 else '(n+1)/2 = 4,5' if j==1 else 'n = 8 comparaciones'),32,WHITE,True)
  center(d,1392,'Promedio: suponemos objetivo presente.',29,MUTED)
 elif i==5:
  blocks=[(552,'Θ(1): Índice directo',['x = A[3]'],'Una lectura; índice válido.',CYAN),(817,'Θ(log₂ n): Búsqueda binaria',['m = (lo + hi) // 2','Descartar mitad no candidata'],'Peor caso, arreglo ordenado.',AMBER),(1138,'Θ(n): Recorrido',['for x in A:','  procesar(x)'],'Una visita por elemento.',GREEN)]
  for y,title,code,desc,c in blocks:
   h=230 if y!=817 else 290;panel(d,(85,y,935,y+h));tx(d,(118,y+24),title,32,c,True)
   for j,l in enumerate(code):tx(d,(126,y+85+j*47),l,31,WHITE,False,None,True)
   center(d,y+h-50,desc,28,MUTED)
   if y==817:
    k=min(2,int(u*3));trail=[range(16),range(8,16),range(12,16)]
    array(d,119,y+189,list(range(1,17)),set(trail[k]),45,4)
  center(d,1415,'log₂ n: el intervalo se reduce a la mitad.',28,MUTED)
 elif i==6:
  center(d,465,'Dividir en mitades y combinar',36,CYAN,True)
  box=(85,555,935,1080);panel(d,box)
  levels=[[8],[4,4],[2,2,2,2],[1]*8]
  for k,L in enumerate(levels):
   y=610+k*110;dx=730/len(L)
   if k>0:
    for j in range(len(L)):arrow(d,(145+(j//2+.5)*(730/len(levels[k-1])),y-58),(145+(j+.5)*dx,y-9),GRID,3)
   for j,n in enumerate(L):
    xx=145+(j+.5)*dx;w=min(130,dx-12);col=CYAN if k<=int(u*4) else GRID
    d.rounded_rectangle((xx-w/2,y,xx+w/2,y+58),10,fill=BG,outline=col,width=3);tx(d,(xx,y+29),n,34,col,True,'mm')
  center(d,1110,'Trabajo total por nivel: Θ(n)',36,AMBER,True)
  eq(im,1190,r'$T(n)=2T(n/2)+\Theta(n)$',dpi=150)
  eq(im,1310,r'$T(n)=\Theta(n\log n)$',dpi=170)
  center(d,1435,'Para n potencia de 2 en el árbol ilustrado.',28,MUTED)
 elif i==7:
  for y,k,c,code in [(560,2,CYAN,['for i in range(n):','  for j in range(n):','    operación()']),(980,3,AMBER,['for i in range(n):','  for j in range(n):','    for k in range(n):','      operación()'])]:
   panel(d,(85,y,935,y+380));tx(d,(118,y+23),f'Θ(n{ "²" if k==2 else "³"})',48,c,True);tx(d,(900,y+37),f'n = 8 → {8**k}',38,WHITE,True,'rt')
   for j,l in enumerate(code):tx(d,(126,y+100+j*48),l,31,WHITE,False,None,True)
   bar(d,126,y+315,720,25,(1 if k==3 else .125)*u,c)
  center(d,1380,'2n: ×4 en n²; ×8 en n³',39,WHITE,True);center(d,1435,'Operación interna de costo constante.',28,MUTED)
 elif i==8:
  panel(d,(85,558,935,955));center(d,584,'2ⁿ: Decisiones binarias',43,CYAN,True)
  for k,n in enumerate([1,2,4,8]):
   y=670+k*75;dx=700/n
   if k>0:
    for j in range(n):d.line((160+(j//2+.5)*700/(n//2),y-53,160+(j+.5)*dx,y-9),fill=GRID,width=3)
   for j in range(n):
    x=160+(j+.5)*dx;d.ellipse((x-13,y-13,x+13,y+13),fill=CYAN if k<=int(u*4) else GRID)
  center(d,920,'n = 3 → 8 hojas',28,MUTED)
  panel(d,(85,1000,935,1390));center(d,1027,'n!: Permutaciones',43,AMBER,True)
  for j,s in enumerate(['ABC   ACB','BAC   BCA','CAB   CBA']):center(d,1110+j*65,s,42,WHITE,True)
  center(d,1325,'n = 3 → 6 órdenes distintos',32,MUTED)
  center(d,1420,'Mostrar o evaluar cada opción puede costar más.',27,MUTED)
 elif i==9:
  colors=[MUTED,BLUE,CYAN,GREEN,AMBER,ORANGE,PINK,LILAC]
  series=[([growth(n)[k] for n in range(2,17)],c) for k,c in enumerate(colors)]
  center(d,558,'Eje Y logarítmico: unidades relativas',32,MUTED)
  plot(d,(85,620,935,1160),series,'log',u)
  for k,(lab,c) in enumerate(zip(LABELS,colors)):
   x=120+(k%4)*205;y=1200+(k//4)*70;d.line((x,y+15,x+38,y+15),fill=c,width=6);tx(d,(x+48,y),lab,29,c,True)
  center(d,1375,'A n grande importa la tasa de crecimiento.',32,WHITE,True)
 elif i==10:
  for y,t,c,code,mem in [(550,'SUMAR',CYAN,['s = 0','for x in A:','  s += x'],'Θ(1) auxiliar'),(960,'COPIAR',AMBER,['B = []','for x in A:','  B.append(x)'],'Θ(n) salida')]:
   panel(d,(85,y,935,y+360));tx(d,(118,y+20),t,36,c,True);tx(d,(900,y+26),mem,32,c,True,'rt')
   for j,l in enumerate(code):tx(d,(126,y+95+j*45),l,32,WHITE,False,None,True)
   array(d,125,y+265,[1,2,3,4,5,6,7,8],{min(7,int(u*8))} if y==550 else set(range(max(1,int(u*8)))),70,24)
  center(d,1360,'Ambos recorren n elementos.',37,WHITE,True);center(d,1420,'Tiempo, memoria y entrada: ¿qué importa más?',29,CYAN,True)
 return im
if __name__=='__main__':
 import sys
 path=Path(sys.argv[1]) if len(sys.argv)>1 else HERE/'frames';path.mkdir(exist_ok=True,parents=True)
 for i in range(1,11):frame(i,1).save(path/f'EP037_{i:02}.png')
