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
from model import pwm,rc_periodic,VIN,FSW,T,TAU
SCENES=[
('01 / PWM','Regular sin cambiar la amplitud',['El interruptor entrega pulsos.','La duración del nivel alto cambia.']),
('02 / PERÍODO Y DUTY','La fracción de encendido',['T = 1 ms; f = 1 kHz.','D = t_ON / T.']),
('03 / TRES CASOS','Mismo voltaje, distinta media',['5 V en alto, 0 V en bajo.','25 %, 50 % y 75 % de duty.']),
('04 / DIGITAL','El microcontrolador conmuta',['Ejemplo: un temporizador genera PWM.','No es una salida analógica continua.']),
('05 / FILTRO RC','Suavizar los pulsos',['Ejemplo RC: τ = 10 ms, T = 1 ms.','En régimen permanente queda ripple.']),
('06 / CARGA','Aplicación y límites',['La potencia depende de la carga.','Media ≠ RMS; proteger el hardware.']),
]
def box(d,x,y,w,h,s,c=CYAN,n=36):
 panel(d,(x,y,x+w,y+h),c);tx(d,(x+w//2,y+h//2),s,n,c,True,'mm')
def graph(d,y,h,duty,show_rc=False,u=1):
 panel(d,(85,y,935,y+h));l,r=150,890;top,bot=y+38,y+h-55;n=1201;t=np.linspace(0,3*T,n)
 def coords(s):return [(l+a/(3*T)*(r-l),bot-b/5*(bot-top)) for a,b in zip(t,s)]
 for j in (0,1,2,3):
  xp=l+j/3*(r-l);d.line((xp,top,xp,bot),fill=GRID,width=2);tx(d,(xp,bot+18),str(j),23,MUTED,anchor='mt')
 for j in (0,5):
  yy=bot-j/5*(bot-top);d.line((l,yy,r,yy),fill=GRID,width=2);tx(d,(137,yy),str(j),23,MUTED,anchor='rm')
 d.line(coords(pwm(t,duty))[:max(2,int(n*u))],fill=CYAN,width=5)
 yavg=bot-duty*(bot-top);d.line((l,yavg,r,yavg),fill=AMBER,width=4)
 if show_rc:d.line(coords(rc_periodic(t,duty))[:max(2,int(n*u))],fill=GREEN,width=6)
 tx(d,(r,bot+42),'t (ms)',24,MUTED,anchor='rt')
def frame(i,u=1):
 u=float(np.clip(u,0,1));im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im);a,b,subs=SCENES[i-1]
 im.paste(Image.open(ASSETS/'identidad/Intellecta_Imagen_Perfil.png').convert('RGB').resize((100,100)),(58,100));tx(d,(175,120),'INTELLECTA',31,WHITE,True);tx(d,(175,165),'ELECTRÓNICA / EMBEBIDOS',23,MUTED);tx(d,(955,147),f'{i:02}/06',28,CYAN,True,'rm');d.line((70,230,960,230),fill=GRID,width=3);tx(d,(72,270),a,29,CYAN,True);center(d,335,b,51,WHITE,True);panel(d,(70,1508,950,1705))
 for j,l in enumerate(subs):center(d,1545+j*53,l,34,WHITE)
 center(d,1760,'CONOCIMIENTO EN MOVIMIENTO',24,MUTED,True)
 if i==1:
  graph(d,535,590,.5,u=max(.05,u));box(d,85,1190,850,125,'D = t_ON / T = 0,5',AMBER,44);center(d,1380,'V̄ = 5 V · D = 2,5 V',41,GREEN,True)
 elif i==2:
  graph(d,570,555,.5,u=max(.05,u))
  d.line((150,530,273,530),fill=AMBER,width=4);d.line((150,519,150,541),fill=AMBER,width=4);d.line((273,519,273,541),fill=AMBER,width=4);tx(d,(212,491),'t_ON',31,AMBER,True,'mt')
  d.line((150,1150,397,1150),fill=GREEN,width=4);d.line((150,1140,150,1160),fill=GREEN,width=4);d.line((397,1140,397,1160),fill=GREEN,width=4);tx(d,(274,1168),'T = 1 ms',31,GREEN,True,'mt')
  box(d,85,1260,850,125,'D = 0,5 ms / 1 ms = 50 %',AMBER,40)
 elif i==3:
  for j,duty in enumerate((.25,.5,.75)):
   y=485+j*315;center(d,y,f'D = {duty*100:.0f}%    V media = {5*duty:g} V',36,AMBER,True);graph(d,y+55,250,duty,u=max(.05,u))
 elif i==4:
  box(d,85,530,850,135,'Microcontrolador · temporizador',CYAN,42);arrow(d,(510,670),(510,735),AMBER);box(d,85,745,850,135,'PWM 0 V / 5 V',AMBER,44);arrow(d,(510,885),(510,950),AMBER);box(d,85,960,850,140,'Etapa de potencia / carga',GREEN,42)
  center(d,1205,'Arduino: analogWrite(pin, valor)',34,WHITE,True);center(d,1280,'Resolución y frecuencia según placa.',30,MUTED)
 elif i==5:
  graph(d,535,675,.5,True,max(.05,u));center(d,1260,'Azul: pulsos · ámbar: media',35,WHITE,True);center(d,1320,'Verde: salida RC (ripple ≈ 0,125 Vpp)',34,GREEN,True)
 else:
  box(d,85,530,850,155,'V media = Vₕ · D',CYAN,50);box(d,85,750,850,155,'V RMS = Vₕ · √D',AMBER,48);box(d,85,970,850,155,'R ideal: P media = Vₕ² D / R',GREEN,38);center(d,1320,'Motor: requiere driver y modelo de carga.',34,MUTED,True)
 d.ellipse((86+int(822*u),1460,102+int(822*u),1476),fill=CYAN);return im
if __name__=='__main__':
 out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
 for i in range(1,len(SCENES)+1):frame(i,1).save(out/f'EP009_v1.0_{i:02}.png')
