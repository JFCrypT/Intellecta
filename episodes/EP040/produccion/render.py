"""Deterministic previews and animation frames; only brand image reused."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np, math, os, sys
from functools import lru_cache
W,H=1080,1920
BG='#071c29'; PANEL='#0b2b3c'; GRID='#285264'; WHITE='#f5f2e9'; MUTED='#b5c7d0'; CYAN='#0ed6c2'; AMBER='#ffc66a'; PINK='#ff829b'; GREEN='#85de91'; BLUE='#72bbff'
HERE=Path(__file__).resolve().parent
ASSETS=next(p/'assets' for p in (HERE,*HERE.parents) if (p/'assets/identidad/Intellecta_Imagen_Perfil.png').exists())
FONT=Path(os.environ.get('INTELLECTA_FONT_DIR','/usr/share/fonts/truetype/artifacts/inter'))
@lru_cache(None)
def f(n,b=False,mono=False):
    if mono: p=os.environ.get('INTELLECTA_MONO_FONT','/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf')
    else:
        names=('Inter_700Bold.ttf','Inter-Bold.ttf','Inter-Bold.otf') if b else ('Inter_400Regular.ttf','Inter-Regular.ttf','Inter-Regular.otf')
        p=next((str(FONT/n) for n in names if (FONT/n).is_file()),None)
        if p is None: raise FileNotFoundError('Inter Regular/Bold: configurar INTELLECTA_FONT_DIR')
    return ImageFont.truetype(p,n)
def tx(d,xy,s,n=36,c=WHITE,b=False,anchor=None,mono=False):
    d.text(xy,str(s),font=f(n,b,mono),fill=c,anchor=anchor)
def center(d,y,s,n=36,c=WHITE,b=False):tx(d,(510,y),s,n,c,b,'mt')
def panel(d,box,c=GRID):d.rounded_rectangle(box,26,fill=PANEL,outline=c,width=3)
def arrow(d,a,b,c=CYAN,w=7):
    d.line([a,b],fill=c,width=w);th=math.atan2(b[1]-a[1],b[0]-a[0]);s=20
    d.polygon([b,(b[0]-s*math.cos(th-.55),b[1]-s*math.sin(th-.55)),(b[0]-s*math.cos(th+.55),b[1]-s*math.sin(th+.55))],fill=c)
def mat(d,xy,A,cell=86,col=CYAN,active=None):
    x,y=xy; A=np.asarray(A); r,c=A.shape
    for i in range(r):
        for j in range(c):
            b=(x+j*cell,y+i*cell,x+(j+1)*cell-4,y+(i+1)*cell-4)
            d.rounded_rectangle(b,8,fill=col if active==(i,j) else '#123d50',outline=col,width=2)
            ntx= d.text
            tx(d,(x+(j+.5)*cell-2,y+(i+.5)*cell-2),format(A[i,j],'.5g'),int(cell*.48),BG if active==(i,j) else WHITE,True,'mm')
def code(d,y,ls):
    panel(d,(84,y,936,y+65+64*len(ls)),GRID)
    for j,s in enumerate(ls):
        tx(d,(110,y+23+j*64),s,32,WHITE,False,mono=True)
def boxtext(d,y,head,sub,col=CYAN):
    panel(d,(85,y,935,y+172),col);tx(d,(114,y+25),head,43,col,True);tx(d,(114,y+93),sub,33,WHITE)
from model import t,yE,yR,errorE,errorR,steps,errors
SCENES=[
('01 / EDO NUMÉRICA','Simular sin solución cerrada',['Euler y Runge–Kutta aproximan','la evolución de un estado.']),
('02 / EL MISMO PROBLEMA','Un estado que decae',['dy/dt = −y; y(0) = 1.','Solución exacta: y(t) = exp(−t).']),
('03 / EULER','Seguir una pendiente',['Una evaluación por paso.','El error se acumula al avanzar.']),
('04 / RUNGE–KUTTA 4','Combinar cuatro pendientes',['Cuatro evaluaciones de f por paso.','Promedio ponderado 1, 2, 2, 1.']),
('05 / COMPARACIÓN','Mismo paso, distinta precisión',['h = 0,5 s para ambos.','Comparamos contra y exacta.']),
('06 / CONVERGENCIA','Reducir el paso',['Error global típico: Euler O(h).','RK4 O(h⁴), si f es suficientemente suave.']),
('07 / CRITERIO','Precisión versus costo',['RK4 cuesta más por paso.','Elegir según error, estabilidad y CPU.']),
]
def box(d,x,y,w,h,s,c=CYAN,n=36):
 panel(d,(x,y,x+w,y+h),c);tx(d,(x+w//2,y+h//2),s,n,c,True,'mm')
def graph(d,y,curves,u=1,h=580,xmax=2):
 panel(d,(85,y,935,y+h));l,r=150,890;top,bot=y+45,y+h-65
 for j in range(5):
  yy=bot-j*(bot-top)/4;d.line((l,yy,r,yy),fill=GRID,width=2);tx(d,(135,yy),str(j/4),24,MUTED,anchor='rm')
 for j in range(5):
  xx=l+j*(r-l)/4;d.line((xx,top,xx,bot),fill=GRID,width=1);tx(d,(xx,bot+20),str(round(j*xmax/4,2)),23,MUTED,anchor='mt')
 for xs,ys,c,dots in curves:
  pts=[(l+a/xmax*(r-l),bot-b*(bot-top)) for a,b in zip(xs,ys)]
  pts=pts[:max(2,int(len(pts)*u))]
  d.line(pts,fill=c,width=5)
  if dots:
   for x0,y0 in pts:d.ellipse((x0-7,y0-7,x0+7,y0+7),fill=c)
 tx(d,(r,bot+42),'t (s)',25,MUTED,anchor='rt')
def frame(i,u=1):
 u=float(np.clip(u,0,1));im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im);a,b,subs=SCENES[i-1]
 im.paste(Image.open(ASSETS/'identidad/Intellecta_Imagen_Perfil.png').convert('RGB').resize((100,100)),(58,100));tx(d,(175,120),'INTELLECTA',31,WHITE,True);tx(d,(175,165),'MATEMÁTICAS / CÁLCULO NUMÉRICO',23,MUTED)
 tx(d,(955,147),f'{i:02}/07',28,CYAN,True,'rm');d.line((70,230,960,230),fill=GRID,width=3);tx(d,(72,270),a,29,CYAN,True);center(d,335,b,51,WHITE,True);panel(d,(70,1508,950,1705))
 for j,l in enumerate(subs):center(d,1545+j*53,l,34,WHITE)
 center(d,1760,'CONOCIMIENTO EN MOVIMIENTO',24,MUTED,True)
 tt=np.linspace(0,2,200);base=[(tt,np.exp(-tt),WHITE,False)];curves=[(t,yE,AMBER,True),(t,yR,GREEN,True)]
 if i in (1,5):
  graph(d,530,base+curves,u=max(.05,u))
  center(d,1150,'Exacta (blanco) · Euler (ámbar)',33,WHITE,True);center(d,1205,'RK4 (verde)',35,GREEN,True)
  box(d,85,1295,410,125,f'Error: {errorE:.5f}',AMBER,34);box(d,525,1295,410,125,f'Error: {errorR:.5f}',GREEN,34)
 elif i==2:
  box(d,85,500,850,135,'dy/dt = −y',CYAN,52);graph(d,700,base,u=max(.05,u));center(d,1370,'y exacta = e⁻ᵗ',43,WHITE,True)
 elif i==3:
  box(d,85,500,850,135,'yₙ₊₁ = yₙ + h·f(tₙ,yₙ)',AMBER,40)
  graph(d,685,base+curves[:1],u=max(.05,u));center(d,1320,'Primer paso: 1 + 0,5·(−1) = 0,5',38,AMBER,True)
 elif i==4:
  for j,(s,c) in enumerate([('k₁ = f(t,y)',CYAN),('k₂ = f(t+h/2,y+hk₁/2)',AMBER),('k₃ = f(t+h/2,y+hk₂/2)',AMBER),('k₄ = f(t+h,y+hk₃)',GREEN)]):
   box(d,85,500+j*155,850,125,s,c,37)
  box(d,85,1170,850,155,'yₙ₊₁ = yₙ + h(k₁+2k₂+2k₃+k₄)/6',GREEN,34);center(d,1390,'Primer paso ≈ 0,60677',39,GREEN,True)
 elif i==6:
  for j,h in enumerate(steps):
   y=520+205*j;center(d,y,f'h = {h:g}',36,WHITE,True)
   box(d,85,y+50,410,115,f'{errors[0,j]:.3e}',AMBER,34);box(d,525,y+50,410,115,f'{errors[1,j]:.3e}',GREEN,34)
  center(d,1370,'Euler (ámbar) · RK4 (verde)',34,WHITE,True)
 else:
  box(d,85,530,850,160,'Euler: 1 evaluación/paso',AMBER,42);box(d,85,735,850,160,'RK4: 4 evaluaciones/paso',GREEN,42)
  box(d,85,995,850,200,'En sistemas rígidos,\nla estabilidad puede limitar h',BLUE,36)
  center(d,1360,'No hay método universal.',36,MUTED,True)
 d.ellipse((86+int(822*u),1460,102+int(822*u),1476),fill=CYAN);return im
if __name__=='__main__':
 out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
 for i in range(1,len(SCENES)+1):frame(i,1).save(out/f'EP040_v1.0_{i:02}.png')
