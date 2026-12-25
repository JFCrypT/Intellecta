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
from model import *
SCENES=[
('01 / FOURIER','La frecuencia escondida',['Una señal compleja puede contener','varios componentes sinusoidales.']),
('02 / SUPERPOSICIÓN','Dos ondas, una señal',['Sumar ondas en tiempo.','Separar componentes en frecuencia.']),
('03 / MUESTREO','Medir a intervalos regulares',['256 muestras en una ventana de 1 s.','Resolución entre bins: 1 Hz.']),
('04 / DFT','Comparar con cada frecuencia',['La suma compleja mide coincidencia.','Módulo y fase describen el espectro.']),
('05 / FFT RADIX-2','Dividir y combinar',['DFT y FFT entregan lo mismo.','FFT reorganiza los cálculos.']),
('06 / COSTO','De cuadrático a casi lineal',['O(N²) frente a O(N log₂ N).','Los factores y el hardware importan.']),
('07 / RESULTADO','Recuperar la señal',['Pico de 8 Hz: amplitud 1.','Pico de 24 Hz: amplitud 0,5.']),
]
def graph(d,x,y,w,h,xx,ys,colors,lo=-1.6,hi=1.6,u=1,lab='t (s)'):
    panel(d,(x,y,x+w,y+h));l,r=x+70,x+w-28;top,bot=y+35,y+h-55
    for v in np.linspace(lo,hi,5):
        yy=bot-(v-lo)/(hi-lo)*(bot-top);d.line((l,yy,r,yy),fill=GRID,width=2)
    for val in np.linspace(xx.min(),xx.max(),5):
        xxp=l+(val-xx.min())/(xx.max()-xx.min())*(r-l);d.line((xxp,top,xxp,bot),fill=GRID,width=1);tx(d,(xxp,bot+16),f'{val:.2g}',21,MUTED,anchor='mt')
    for a,c in zip(ys,colors):
        coords=[(l+(z-xx.min())/(xx.max()-xx.min())*(r-l),bot-(q-lo)/(hi-lo)*(bot-top)) for z,q in zip(xx,a)]
        d.line(coords[:max(2,int(len(coords)*u))],fill=c,width=5)
    tx(d,(r,bot+40),lab,23,MUTED,anchor='rt')
def spectrum(d,y):
    panel(d,(85,y,935,y+380));l,r=150,880;top=y+50;bot=y+310
    for f0 in [0,8,16,24,32,40]:
        x0=l+f0/40*(r-l);d.line((x0,top,x0,bot),fill=GRID,width=2);tx(d,(x0,bot+25),str(f0),25,MUTED,anchor='mt')
    for f0 in [8,24]:
        xp=l+f0/40*(r-l);yp=bot-amplitude[f0]*235;d.line((xp,bot,xp,yp),fill=GREEN,width=12);tx(d,(xp,yp-20),str(round(amplitude[f0],2)),36,GREEN,True,'mb')
    tx(d,(r,y+355),'f (Hz)',24,MUTED,anchor='rt')
def box(d,x,y,w,h,s,c=CYAN,n=36):
 panel(d,(x,y,x+w,y+h),c);tx(d,(x+w//2,y+h//2),s,n,c,True,'mm')
def frame(i,u=1):
 u=float(np.clip(u,0,1));im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im);a,b,subs=SCENES[i-1]
 im.paste(Image.open(ASSETS/'identidad/Intellecta_Imagen_Perfil.png').convert('RGB').resize((100,100)),(58,100))
 tx(d,(175,120),'INTELLECTA',31,WHITE,True);tx(d,(175,165),'MATEMÁTICAS / SEÑALES',23,MUTED);tx(d,(955,147),f'{i:02}/07',28,CYAN,True,'rm');d.line((70,230,960,230),fill=GRID,width=3)
 tx(d,(72,270),a,30,CYAN,True);center(d,335,b,54,WHITE,True);panel(d,(70,1508,950,1705))
 for j,l in enumerate(subs):center(d,1545+j*53,l,34,WHITE)
 center(d,1760,'CONOCIMIENTO EN MOVIMIENTO',24,MUTED,True)
 if i==1:
  center(d,475,'DOMINIO TEMPORAL',32,CYAN,True);graph(d,85,540,850,370,t,[x],[CYAN],u=max(.05,u))
  arrow(d,(510,935),(510,1000),AMBER,6);center(d,1005,'ESPECTRO DE AMPLITUD',31,GREEN,True);spectrum(d,1060)
 elif i==7:
  center(d,475,'ESPECTRO DE AMPLITUD',31,GREEN,True);spectrum(d,530)
  arrow(d,(510,935),(510,1000),AMBER,6);center(d,1005,'IFFT (MAGNITUD + FASE)',31,CYAN,True)
  graph(d,85,1060,850,355,t,[np.fft.ifft(X).real],[CYAN],u=max(.05,u))
 elif i==2:
  for j,(sig,c,l) in enumerate([(np.sin(2*np.pi*8*t),CYAN,'sin(2π·8t)'),(.5*np.sin(2*np.pi*24*t),AMBER,'0,5 sin(2π·24t)'),(x,GREEN,'x(t) = suma')]):
   y=500+j*300;center(d,y,l,36,c,True);graph(d,85,y+50,850,240,t[:65],[sig[:65]],[c],u=max(.05,u))
 elif i==3:
  graph(d,85,535,850,400,t[:33],[x[:33]],[CYAN],u=max(.05,u))
  for j in range(min(32,int(32*u))+1):
   xp=155+j/32*752;yp=880-(x[j]+1.6)/3.2*310;d.ellipse((xp-6,yp-6,xp+6,yp+6),fill=AMBER)
  box(d,85,1000,850,140,'fₛ = 256 Hz · N = 256',AMBER,42);box(d,85,1170,850,140,'Δf = fₛ / N = 1 Hz',GREEN,43)
  center(d,1375,'Nyquist: 128 Hz',37,WHITE,True)
 elif i==4:
  box(d,85,500,850,140,'X[k] = Σ x[n] · exp(-j2πkn/N)',AMBER,34)
  cx,cy=510,880;r=180;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=GRID,width=4)
  th=-2*np.pi*u;arrow(d,(cx,cy),(cx+int(r*np.cos(th)),cy+int(r*np.sin(th))),CYAN,7)
  center(d,1100,'k: índice de frecuencia',36,CYAN,True);box(d,85,1190,850,160,'fₖ = k · fₛ/N',GREEN,42)
 elif i==5:
  box(d,280,500,460,100,'N = 8',CYAN);arrow(d,(510,600),(285,680),AMBER);arrow(d,(510,600),(735,680),AMBER)
  box(d,90,690,390,115,'Pares: 4',CYAN);box(d,535,690,390,115,'Impares: 4',CYAN)
  for j,xp in enumerate([285,735]):
   arrow(d,(xp,810),(xp-110,905),AMBER);arrow(d,(xp,810),(xp+110,905),AMBER)
   box(d,xp-190,910,160,100,'2',BLUE);box(d,xp+30,910,160,100,'2',BLUE)
  center(d,1090,'Recursión hasta N = 1',37,WHITE,True);box(d,85,1170,850,160,'X[k] = E[k] + exp(-j2πk/N)·O[k]',GREEN,32)
  center(d,1380,'Combinar mariposas y fases',31,MUTED)
 else:
  for j,(s,c,v) in enumerate([('DFT directa: N²',AMBER,65536),('FFT: N log₂N',GREEN,2048)]):
   yy=555+j*385;center(d,yy,s,43,c,True);center(d,yy+80,str(v),60,c,True)
   d.rounded_rectangle((85,yy+180,935,yy+250),14,fill=PANEL,outline=GRID);d.rounded_rectangle((85,yy+180,85+max(12,int(850*v/65536*u)),yy+250),14,fill=c)
  center(d,1365,'N = 256 · escala de crecimiento',32,MUTED,True)
 d.ellipse((86+int(822*u),1460,102+int(822*u),1476),fill=CYAN);return im
if __name__=='__main__':
 out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
 for i in range(1,len(SCENES)+1):frame(i,1).save(out/f'EP039_v1.0_{i:02}.png')
