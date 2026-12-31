from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np,io
import matplotlib
matplotlib.use('Agg')
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
OUT=Path(__file__).resolve().parent
BG='#071A28';PANEL='#102B3D';LINE='#234455';CY='#35E4DE';AM='#FFC66D';WH='#F5FAFF';MUT='#A8BCCB';RED='#FB8794'
fonts='/usr/share/fonts/truetype/dejavu/'
def f(n,b=False):return ImageFont.truetype(fonts+('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'),n)
def txt(x,y,t,n=29,c=WH,b=False,anch=None):D.text((x,y),t,font=f(n,b),fill=c,anchor=anch)
def matxt(x,y,s,sz=30,c=WH,maxwidth=940):
 q=io.BytesIO();math_to_image('$'+s+'$',q,prop=FontProperties(size=sz),dpi=120,format='png',color=c);q.seek(0);p=Image.open(q).convert('RGBA')
 a=np.array(p);rgb=np.array(tuple(bytes.fromhex(c[1:])));j=int(np.argmin(rgb));alpha=np.clip((255-a[:,:,j].astype(float))/(255-rgb[j]),0,1);a[:,:,:3]=rgb;a[:,:,3]=(255*alpha).astype('uint8');p=Image.fromarray(a)
 if p.width>maxwidth:p=p.resize((maxwidth,int(p.height*maxwidth/p.width)),Image.Resampling.LANCZOS)
 IM.alpha_composite(p,(x,y))
def rect(box,fill=PANEL,outline=LINE,r=24):D.rounded_rectangle(box,r,fill=fill,outline=outline,width=2)
def line(a,b,c=LINE,w=3):D.line((a,b),fill=c,width=w)
def arrow(a,b,c=CY,w=5,head=16):
 a=np.array(a);b=np.array(b);v=b-a;n=np.linalg.norm(v);u=v/n;per=np.array([-u[1],u[0]]);line(tuple(a),tuple(b),c,w);D.polygon([tuple(b),tuple(b-u*head+per*head*.42),tuple(b-u*head-per*head*.42)],fill=c)
def header(n,t,sub):
 global IM,D
 IM=Image.new('RGBA',(1080,1350),BG);D=ImageDraw.Draw(IM)
 logo=Image.open(OUT.parent/'source/output/MD08/frames/CS044_01.png').convert('RGBA').crop((55,69,107,127));a=np.array(logo);bg=a[0,0,:3];diff=np.max(np.abs(a[:,:,:3].astype(int)-bg),axis=2);a[:,:,3]=np.where(diff>24,255,0).astype('uint8');logo=Image.fromarray(a).resize((36,40),Image.Resampling.LANCZOS);IM.alpha_composite(logo,(55,36))
 txt(104,42,'INTELLECTA  /  MATEMÁTICA DISCRETA',24,CY,True);txt(1025,42,f'CS044  •  {n}/4',24,MUT,False,'ra');txt(55,100,t,44,WH,True);txt(55,169,sub,27,MUT);line((55,220),(1025,220),LINE,2)
def footer(t):line((55,1286),(1025,1286),LINE,2);txt(55,1300,t,21,MUT)
def save(n):IM.convert('RGB').save(OUT/f'CS044_v3.0_{n:02}.png')
def rows(lines,x,y,n=26,c=WH,step=43):
 for i,t in enumerate(lines):txt(x,y+i*step,t,n,c)
def plot(box,a,b,c,xrng,yrng,xt=1,yt=1,mask=False):
 x0,y0,x1,y1=box;lo,hi=xrng;bot,top=yrng
 def P(x,y):return(x0+(x-lo)*(x1-x0)/(hi-lo),y1-(y-bot)*(y1-y0)/(top-bot))
 if mask:
  p=P(max(0,lo),max(0,bot));q=P(hi,top);D.rectangle((p[0],q[1],q[0],p[1]),fill='#14383E',outline=CY,width=1)
 for x in range(lo,hi+1):
  for y in range(bot,top+1):
   px,py=P(x,y);D.ellipse((px-2,py-2,px+2,py+2),fill=LINE)
 if lo<=0<=hi:line(P(0,bot),P(0,top),MUT,2)
 if bot<=0<=top:line(P(lo,0),P(hi,0),MUT,2)
 for x in range(lo,hi+1,xt):txt(P(x,bot)[0],y1+13,str(x).replace('-','−'),20,MUT,False,'ma')
 for y in range(bot,top+1,yt):txt(x0-10,P(lo,y)[1],str(y).replace('-','−'),20,MUT,False,'rm')
 txt(x1+8,y1+37,'x',21,MUT);txt(x0-7,y0-26,'y',21,MUT)
 pts=[(x,(c-a*x)/b)for x in(lo,hi)]+[((c-b*y)/a,y)for y in(bot,top)];pts=[p for p in pts if lo-1e-8<=p[0]<=hi+1e-8 and bot-1e-8<=p[1]<=top+1e-8];u,v=max(((u,v)for u in pts for v in pts),key=lambda uv:np.linalg.norm(np.array(uv[0])-uv[1]));line(P(*u),P(*v),CY,4)
 res=[(x,y)for x in range(lo,hi+1)for y in range(bot,top+1)if a*x+b*y==c]
 for x,y in res:
  p=P(x,y);color=RED if mask and (x<0 or y<0) else AM;D.ellipse((p[0]-8,p[1]-8,p[0]+8,p[1]+8),fill=color)
  txt(p[0]+8 if x<hi-1 else p[0]-8,p[1]-13,f'({x},{y})'.replace('-','−'),19,color,True,'ls' if x<hi-1 else 'rs')
 return P,res
def table(rows,x,y,w,h,labels=['i','r','x','y','q']):
 nr=len(rows);nc=len(labels);dx=w/nc;dy=h/(nr+1)
 for i in range(nr+1):
  for j in range(nc):
   px=x+(j+.5)*dx;py=y+(i+.5)*dy
   if i==0:txt(px,py,labels[j],23,MUT,True,'mm')
   else:
    c=AM if i==nr-1 else WH;rect((px-dx/2+3,py-dy/2+3,px+dx/2-3,py+dy/2-3),BG,c if i==nr-1 else LINE,r=7);txt(px,py,str(rows[i-1][j]).replace('-','−'),23,c,False,'mm')
header(1,'Existencia de soluciones','Una recta real no siempre contiene puntos enteros')
rect((55,247,1025,646));txt(90,269,'2x+3y=6',29,CY,True);txt(566,269,'4x+6y=5',29,RED,True)
plot((113,347,495,535),2,3,6,(-4,5),(-2,5),2,2);plot((590,347,971,535),4,6,5,(-4,5),(-2,5),2,2)
txt(306,607,'d=1; sí divide a 6',25,CY,True,'mm');txt(784,607,'d=2; no divide a 5',25,RED,True,'mm')
txt(65,676,'PROBLEMA Y TEOREMA',24,CY,True);matxt(65,715,r'ax+by=c,\quad a,b,c,x,y\in\mathbb{Z},\quad (a,b)\ne(0,0)',24);matxt(65,799,r'd=\mathrm{MCD}(a,b)>0,\quad \exists(x,y)\Longleftrightarrow d\mid c',26,CY)
txt(65,883,'Si d divide a c, Bézout permite construir una solución.',26,WH);txt(65,931,'OTROS EJEMPLOS',24,AM,True)
rows(['2x−5y=1: (3,1), (−2,−1), (13,5).','6x−9y=8: 3 ∤ 8; no hay solución entera.','6x−9y=−30: equivalente a 2x−3y=−10.','(10,10), (40,30), (−20,−10) son soluciones.','45x+75y=90: d=15; sí. 42x+105y=30: d=21; no.'],65,972,25,step=44)
footer('Solo se buscan coordenadas enteras; la existencia real no alcanza.');save(1)
header(2,'Bézout y Euclides extendido','Encontrar una solución sin ensayo y error')
rect((55,247,1025,696));txt(78,267,'84x+60y=12',27,CY,True);txt(580,267,'1820x+231y=7',27,CY,True)
table([(0,84,1,0,'—'),(1,60,0,1,'—'),(2,24,1,-1,1),(3,12,-2,3,2),(4,0,5,-7,2)],75,313,465,309);table([(0,1820,1,0,'—'),(1,231,0,1,'—'),(2,203,1,-7,7),(3,28,-1,8,1),(4,7,8,-63,7),(5,0,-33,260,4)],555,313,455,309)
txt(80,640,'MCD=12 · (−2,3)',24,AM,True);txt(565,640,'MCD=7 · (8,−63)',24,AM,True)
txt(65,725,'IDENTIDAD E INVARIANTE',24,CY,True);matxt(65,761,r'r_i=ax_i+by_i,\quad ax_0+by_0=d',28);txt(65,839,'Cada fila nueva = anterior − q · última; q = div entero.',26,WH)
txt(65,890,'RETROSUSTITUCIÓN',24,AM,True);matxt(65,928,r'12=60-2\cdot24=60-2(84-60)=-2\cdot84+3\cdot60',24)
txt(65,1001,'Para c=36, escalar por c/d=3: (x₀,y₀)=(−6,9).',26,WH)
txt(65,1047,'OTROS CASOS',23,AM,True);rows(['5400·3+97·(−167)=1; para c=2 → (6,−334).','(−3402)(−6)+114·(−179)=6.','3402·30+114·(−895)=30.'],65,1084,25,step=43)
txt(65,1230,'SageMath: d, x, y = xgcd(a,b)',24,MUT,True);footer('Último resto no nulo = MCD. La fila r=0 cierra el algoritmo.');save(2)
header(3,'Solución general','El vector entero mínimo conserva la ecuación')
rect((55,247,1025,681));txt(80,267,'84x+60y=12',26,CY,True);P,sol=plot((123,335,638,595),84,60,12,(-8,5),(-5,11),2,2)
a=P(-2,3);b=P(3,3);c=P(3,-4);arrow(a,b,AM,4,13);arrow(b,c,AM,4,13);txt((a[0]+b[0])/2,a[1]-24,'+5',22,AM,True,'mm');txt(b[0]+20,(b[1]+c[1])/2,'−7',22,AM,True)
for yy,k,p in [(300,'−1','(−7,10)'),(395,'0','(−2,3)'),(490,'1','(3,−4)')]:txt(690,yy,'k = '+k,24,MUT,True);txt(690,yy+35,p,30,AM,True)
txt(65,712,'FAMILIA COMPLETA · k ENTERO',24,CY,True);matxt(65,747,r'x=x_0+\frac{b}{d}k,\qquad y=y_0-\frac{a}{d}k',29)
txt(65,852,'d=MCD(a,b)>0, d|c; (x₀,y₀) es una solución.',26,WH);matxt(65,895,r'84x+60y=12\ :\quad x=-2+5k,\quad y=3-7k',25,CY);matxt(65,972,r'\frac{ab}{d}k-\frac{ba}{d}k=0\quad(84\cdot5-60\cdot7=0)',24)
txt(65,1042,'OTROS EJEMPLOS',24,AM,True);rows(['−2x+5y=11:   x=22+5k, y=11+2k.','4x+10y=36:   x=−36+5k, y=18−2k.','La forma paramétrica cubre todas las soluciones.'],65,1081,26,step=43)
footer('Dividir los coeficientes por d evita saltarse soluciones intermedias.');save(3)
header(4,'Aplicación con restricciones','El presupuesto fija la recta; el dominio filtra')
rect((55,247,1025,696));P,sol=plot((125,330,640,611),3,2,13,(-2,6),(-3,9),1,2,mask=True)
txt(690,290,'15x + 10y = 65',25,CY,True);txt(690,337,'Simplificar por 5:',22,MUT);txt(690,371,'3x + 2y = 13',26,WH,True);txt(690,439,'Zona válida:',22,MUT);txt(690,473,'x≥0, y≥0',28,CY,True);txt(690,536,'(1,5) y (3,2)',28,AM,True)
txt(65,724,'FAMILIA Y RESTRICCIÓN',24,CY,True);matxt(65,760,r'x=1+2k,\quad y=5-3k,\quad k\in\mathbb{Z}',28);matxt(65,847,r'k\geq-\frac{1}{2},\qquad k\leq\frac{5}{3}\quad\Rightarrow\quad k\in\{0,1\}',26,CY)
txt(65,947,'DOS COMPRAS EXACTAS',24,AM,True)
def packs(y,x,yy,t):
 for k in range(x+yy):
  c=CY if k<x else AM;rect((80+k*60,y,129+k*60,y+48),c,c,r=7)
 txt(520,y+10,t,27,WH,True)
packs(990,1,5,'1×15 + 5×10 = 65');packs(1055,3,2,'3×15 + 2×10 = 65')
txt(65,1144,'Cantidades negativas no sirven en una compra.',27,WH);txt(65,1194,'Los otros puntos enteros de la recta quedan fuera del dominio.',25,MUT)
footer('Solución matemática + restricciones físicas = respuesta válida.');save(4)
contact=Image.new('RGB',(1080,1350),BG)
for i in range(4):contact.paste(Image.open(OUT/f'CS044_v3.0_{i+1:02}.png').resize((540,675),Image.Resampling.LANCZOS),((i%2)*540,(i//2)*675))
contact.save(OUT/'CS044_contact.jpg',quality=95)
