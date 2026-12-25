"""Deterministic original pedagogical diagrams; 1080×1920 safe area."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import os,math,json
from functools import lru_cache
W,H=1080,1920
BG='#071c29';PANEL='#0b2b3c';GRID='#285264';WHITE='#f5f2e9';MUTED='#b5c7d0';CYAN='#0ed6c2';AMBER='#ffc66a';PINK='#ff829b';GREEN='#85de91';BLUE='#72bbff'
HERE=Path(__file__).resolve().parent
ASSETS=next(p/'assets' for p in (HERE,*HERE.parents) if (p/'assets/identidad/Intellecta_Imagen_Perfil.png').exists())
FONT=Path(os.environ.get('INTELLECTA_FONT_DIR','/usr/share/fonts/truetype/artifacts/inter'))
DATA=json.loads((HERE/'storyboard.json').read_text());SCENES=DATA['scenes']
@lru_cache(None)
def f(n,b=False,mono=False):
 names=('Inter_700Bold.ttf','Inter-Bold.ttf','Inter-Bold.otf') if b else ('Inter_400Regular.ttf','Inter-Regular.ttf','Inter-Regular.otf')
 p=next((str(FONT/n) for n in names if (FONT/n).is_file()),None)
 if not p:raise FileNotFoundError('Configurar INTELLECTA_FONT_DIR')
 return ImageFont.truetype(p,n)
def tx(d,xy,s,n=36,c=WHITE,b=False,anchor=None,mono=False):d.text(xy,str(s),font=f(n,b),fill=c,anchor=anchor)
def center(d,y,s,n=36,c=WHITE,b=False):tx(d,(510,y),s,n,c,b,'mt')
def panel(d,box,c=GRID):d.rounded_rectangle(box,25,fill=PANEL,outline=c,width=3)
def fit(d,s,w,n,b=False):
 while f(n,b).getlength(s)>w:n-=1
 return n
def wrap(d,s,w,n,b=False):
 lines=[];curr=''
 for word in s.split():
  now=(curr+' '+word).strip()
  if f(n,b).getlength(now)>w and curr:lines.append(curr);curr=word
  else:curr=now
 if curr:lines.append(curr)
 return lines
def arrow(d,a,b,c=CYAN,w=7,u=.5):
 d.line([a,b],fill=c,width=w)
 th=math.atan2(b[1]-a[1],b[0]-a[0]);s=20
 d.polygon([b,(b[0]-s*math.cos(th-.55),b[1]-s*math.sin(th-.55)),(b[0]-s*math.cos(th+.55),b[1]-s*math.sin(th+.55))],fill=c)
 x=a[0]+(b[0]-a[0])*u;y=a[1]+(b[1]-a[1])*u
 d.ellipse((x-10,y-10,x+10,y+10),fill=WHITE)
def icon(d,x,y,key,col,sz=55):
 k=key.lower();a=sz
 def l(points):d.line([(x+a*i,y+a*j) for i,j in points],fill=col,width=5,joint='curve')
 def rect(i,j,k,m,fill=None):d.rounded_rectangle((x+a*i,y+a*j,x+a*k,y+a*m),5,outline=col,width=4,fill=fill)
 def ellipse(i,j,k,m):d.ellipse((x+a*i,y+a*j,x+a*k,y+a*m),outline=col,width=4)
 if any(z in k for z in ('tanque','agua','nivel','caudal','proceso')):
  rect(-.65,-.78,.65,.75);d.rectangle((x-a*.56,y-a*.06,x+a*.56,y+a*.64),fill=BLUE);l([(-.3,-.8),(-.3,-1),(.3,-1)]);l([(.65,.55),(.93,.55),(.93,.85)])
 elif any(z in k for z in ('planta','equipo','producción','operación','campo','válvula')):
  l([(-.9,.7),(-.9,-.45),(-.25,-.8),(-.25,-.2),(.35,-.6),(.35,-.2),(.9,-.2),(.9,.7),(-.9,.7)])
  for j in [-.55,-.1,.35]:rect(j,.15,j+.22,.5)
 elif any(z in k for z in ('plc','rtu','controlador','control','dcs','servidor','modbus')):
  rect(-.8,-.65,.8,.65)
  for j in range(4):
   rect(-.62+j*.31,-.42,-.46+j*.31,-.23,fill=col);rect(-.62+j*.31,.24,-.46+j*.31,.45)
  l([(-.58,0),(.58,0)])
 elif any(z in k for z in ('oficina','it','hmi','scada','gestión','aplicación','visualización','cliente','respuesta')):
  rect(-.85,-.65,.85,.45);l([(0,.45),(0,.76),(-.5,.76),(.5,.76)])
  l([(-.63,.05),(-.35,-.25),(-.02,-.08),(.3,-.42),(.57,-.2)])
 elif any(z in k for z in ('person','operador','salud','atención')):
  ellipse(-.33,-.7,.33,-.02);l([(-.75,.72),(-.6,.15),(0,-.02),(.6,.15),(.75,.72)])
 elif any(z in k for z in ('seguridad','safety','security','protección','permisos','acceso','riesgo','validación')):
  l([(-.7,-.55),(0,-.85),(.7,-.55),(.52,.3),(0,.85),(-.52,.3),(-.7,-.55)])
  l([(-.3,0),(-.05,.28),(.38,-.26)])
 elif any(z in k for z in ('energía','actuación')):
  l([(.25,-.9),(-.6,.12),(-.05,.12),(-.25,.9),(.6,-.15),(.05,-.15),(.25,-.9)])
 elif any(z in k for z in ('registro','datos','base','información')):
  rect(-.67,-.65,.67,.69);ellipse(-.67,-.82,.67,-.32);l([(-.55,.15),(.55,.15)])
 else:
  ellipse(-.65,-.65,.65,.65);l([(-.34,.08),(-.02,.4),(.39,-.38)])
def box(d,x,y,w,h,node,col,on=False):
 items=node.split('|');panel(d,(x,y,x+w,y+h),col if on else GRID)
 d.rounded_rectangle((x+14,y+16,x+24,y+h-16),5,fill=col)
 title=items[0]; wide=w>=650; cx=x+w/2+(58 if wide else 0)
 if wide:icon(d,x+100,y+h/2,title,col,49)
 tx(d,(cx,y+42),title,fit(d,title,w-(205 if wide else 55),42,True),col,True,'mt')
 for j,it in enumerate(items[1:]):
  for k,line in enumerate(wrap(d,it,w-(205 if wide else 65),29)):
   tx(d,(cx,y+112+45*j+32*k),line,29,WHITE,False,'mt')
 if h>=350:icon(d,x+w/2,y+h-100,title,col,65)
def frame(i,u=1):
 u=max(0,min(1,float(u))); title,desc,nodes,_,kind=SCENES[i-1];im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
 logo=Image.open(ASSETS/'identidad/Intellecta_Imagen_Perfil.png').convert('RGB').resize((100,100));im.paste(logo,(55,100))
 tx(d,(170,120),'INTELLECTA',31,WHITE,True);tx(d,(170,165),'AUTOMATIZACIÓN / SEGURIDAD INDUSTRIAL',21,MUTED)
 tx(d,(955,145),f'{i:02}/{len(SCENES):02}',28,CYAN,True,'rm');d.line((70,230,960,230),fill=GRID,width=3)
 tx(d,(72,270),DATA['episode']+' / '+DATA['label'],29,CYAN,True)
 for j,line in enumerate(wrap(d,title,880,54,True)):center(d,330+65*j,line,54,WHITE,True)
 for j,line in enumerate(wrap(d,desc,870,32)):center(d,470+42*j,line,32,MUTED)
 cols=[CYAN,AMBER,GREEN,BLUE]
 if kind=='purdue':
  rows=[('5','Empresa / red IT',BLUE),('4','Logística y planificación · ERP',BLUE),('3.5','DMZ industrial · frontera IT/OT',PINK),('3','Operaciones de planta · MES',AMBER),('2','Supervisión local · HMI / SCADA',CYAN),('1','Control local · PLC / RTU',CYAN),('0','Proceso físico · sensores / actuadores',GREEN)]
  for j,(level,desc,c) in enumerate(rows):
   y=515+j*123
   panel(d,(83,y,937,y+100),c if j==min(6,int(7*u)) else GRID)
   tx(d,(140,y+50),level,38,c,True,'mm')
   tx(d,(515,y+50),desc,fit(d,desc,690,37,True),WHITE,True,'mm')
  center(d,1400,'Nivel 5: extensión · 3.5: DMZ opcional',29,MUTED,True)
 elif kind=='loop':
  coords=[(80,670),(580,670),(580,1100),(80,1100)]
  for j,node in enumerate(nodes):box(d,*coords[j],365,205,node,cols[j],j==int(u*4)%4)
  arrow(d,(450,775),(570,775),CYAN,u=u);arrow(d,(765,885),(765,1090),AMBER,u=u)
  arrow(d,(570,1200),(450,1200),GREEN,u=u);arrow(d,(265,1090),(265,885),BLUE,u=u)
  center(d,1375,'REALIMENTACIÓN DE LA VARIABLE FÍSICA',28,GREEN,True)
 elif kind=='compare':
  for j,node in enumerate(nodes):box(d,85+j*455,760,405,370,node,cols[j],j==int(u*2)%2)
  center(d,1245,'DISTINTA FUNCIÓN · MISMO CONTEXTO DIGITAL',29,MUTED,True)
 elif kind=='dashboard':
  panel(d,(85,660,935,1320),CYAN)
  for j,node in enumerate(nodes):box(d,110+j*265,690,240,205,node,cols[j],True)
  x0,y0=145,1190
  vals=[.55,.58,.61,.57,.60,.63,.61,.64]
  d.line((x0,y0,890,y0),fill=GRID,width=3);d.line((x0,940,x0,y0),fill=GRID,width=3)
  coords=[(x0+j*103,y0-(v-.45)*850) for j,v in enumerate(vals)]
  d.line(coords[:max(2,int(u*7)+1)],fill=CYAN,width=7)
  tx(d,(150,1250),'Tendencia ilustrativa · sin escala temporal',28,MUTED)
 elif kind in ('budget','budget2'):
  for j,node in enumerate(nodes):box(d,85+j*290,690,265,240,node,cols[j],j==int(u*3)%3)
  if kind=='budget':
   total=35; x=100
   for j,v in enumerate([20,10,5]):
    end=x+int(800*v/total);d.rectangle((x,1070,end-5,1180),fill=cols[j]);tx(d,((x+end)/2,1125),str(v),36,BG,True,'mm');x=end
   center(d,1240,'20 + 10 + 5 = 35 ms',50,WHITE,True)
  else:
   center(d,1050,'640 × 0,1 % = 64 %',48,WHITE,True)
   d.rounded_rectangle((130,1195,890,1260),20,fill=GRID)
   d.rounded_rectangle((130,1195,130+int(760*.64*u),1260),20,fill=CYAN)
 elif kind=='compare3' and DATA['episode']=='EP022':
  box(d,80,680,375,205,nodes[0],CYAN,True)
  box(d,550,930,385,205,nodes[1],AMBER,True)
  box(d,80,1180,375,205,nodes[2],GREEN,True)
  arrow(d,(465,785),(540,975),CYAN,u=u)
  arrow(d,(465,1280),(540,1090),GREEN,u=1-u)
 else:
  # Vertical sequence stays readable; horizontal split for compare/three with no arrows.
  y=655
  for j,node in enumerate(nodes):
   box(d,155,y,710,190,node,cols[j],j==int(u*len(nodes))%len(nodes));y+=235
   if j<len(nodes)-1:
    if kind=='flow':arrow(d,(510,y-40),(510,y-5),cols[j],u=u)
    else:d.line((245,y-20,775,y-20),fill=GRID,width=2)
  if kind=='flow':center(d,1380,'FLUJO CONCEPTUAL · EJEMPLO DIDÁCTICO',26,MUTED,True)
 d.rounded_rectangle((70,1508,950,1705),27,fill='#061623',outline=GRID,width=2)
 center(d,1550,'DIAGRAMA CONCEPTUAL',30,MUTED,True);center(d,1610,'Narración y subtítulos pendientes',29,WHITE)
 center(d,1760,'CONOCIMIENTO EN MOVIMIENTO',24,MUTED,True)
 return im
if __name__=='__main__':
 import sys
 out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
 for i in range(1,len(SCENES)+1):frame(i,1).save(out/f"{DATA['episode']}_v1.0_{i:02}.png")
