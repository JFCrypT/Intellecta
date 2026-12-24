"""Deterministic previews and animation frames; only brand image reused."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np, math, os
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

import textwrap
EPID='EP045'
CATEGORY='CONTROL DIGITAL'
SCENES=[{'kick': '01 / CONTROL DISCRETO', 'title': 'Una señal, dos representaciones', 'sub': ['La Z transforma secuencias muestreadas.', 'z es una variable compleja.'], 'cards': None, 'plot': {'x': [0, 1, 2, 3, 4, 5, 6, 7, 8], 'y': [0.0, 0.5, 0.75, 0.875, 0.9375, 0.96875, 0.984375, 0.9921875, 0.99609375], 'exact': None, 'mode': None, 'lab': 'y[k]', 'name': 'k'}, 'formula': 'y[k] = 1 − (0,5)ᵏ', 'note': 'Muestras de respuesta al escalón'}, {'kick': '02 / PLANTA DIGITAL', 'title': 'De la EDO a una recurrencia', 'sub': ['Entrada constante entre muestras (ZOH).', 'Ts = τ ln 2 en el ejemplo.'], 'cards': [('τ dy/dt + y = u', 'Planta unitaria de primer orden.'), ('a = exp(−Ts/τ) = 0,5', 'Discretización exacta con retención.'), ('y[k] = 0,5 y[k−1] + 0,5 u[k−1]', 'Salida actual depende del pasado.')], 'plot': None, 'formula': '', 'note': ''}, {'kick': '03 / TRANSFORMADA', 'title': 'Cambiar de dominio', 'sub': ['Para secuencias y reposo inicial.', 'Un retardo equivale a z⁻¹.'], 'cards': [('X(z) = Σ x[k] z⁻ᵏ', 'Suma bilateral donde converge.'), ('Z{x[k−1]} = z⁻¹ X(z)', 'Propiedad de desplazamiento.'), ('Y = 0,5 z⁻¹ Y + 0,5 z⁻¹ U', 'Agrupamos y despejamos Y/U.')], 'plot': None, 'formula': '', 'note': ''}, {'kick': '04 / TRANSFERENCIA', 'title': 'El polo aparece en z', 'sub': ['H(z) describe el sistema discreto.', 'Estabilidad causal si |polo| < 1.'], 'cards': [('H(z) = 0,5 z⁻¹ / (1−0,5 z⁻¹)', 'Misma planta para las muestras.'), ('H(z) = 0,5/(z−0,5)', 'Polo z=0,5; ROC causal |z|>0,5.'), ('|0,5| < 1', 'La respuesta natural se extingue.')], 'plot': None, 'formula': '', 'note': ''}, {'kick': '05 / RESPUESTA', 'title': 'Actualizar muestra a muestra', 'sub': ['El filtro conserva el estado anterior.', 'La salida converge al valor unitario.'], 'cards': None, 'plot': {'x': [0, 1, 2, 3, 4, 5, 6, 7, 8], 'y': [0.0, 0.5, 0.75, 0.875, 0.9375, 0.96875, 0.984375, 0.9921875, 0.99609375], 'exact': None, 'mode': None, 'lab': 'y[k]', 'name': 'k'}, 'formula': 'y[1]=0,5  ·  y[2]=0,75', 'note': 'y[3]=0,875 · y[0]=0'}, {'kick': '06 / IMPLEMENTACIÓN', 'title': 'La ecuación se convierte en código', 'sub': ['Modelo discreto, una actualización por tick.', 'Diseñar controlador en el dominio z.'], 'cards': [('uPrev', 'Última entrada retenida.'), ('y = 0.5*y + 0.5*uPrev;', 'Actualización a cada Ts.'), ('uPrev = u;', 'Las condiciones iniciales importan.')], 'plot': None, 'formula': '', 'note': ''}]

from model import *
def txt(d,y,s,size=40,c=WHITE,b=True):
    while d.textlength(s,font=f(size,b))>860 and size>24: size-=1
    center(d,y,s,size,c,b)
def lines(d,y,s,size=34,c=WHITE):
    for l in textwrap.wrap(s, width=43):
        txt(d,y,l,size,c,False);y+=size+9
    return y
def cards(d,rows,y=520):
    for i,(a,b) in enumerate(rows):
        panel(d,(80,y,940,y+215),CYAN if i==0 else GRID)
        txt(d,y+25,a,46,CYAN if i==0 else AMBER)
        lines(d,y+100,b,34);y+=240
def plot(d,rect,x,y,exact=None,u=1,mode=None,lab='f(x)',name='x', other=None):
    x0,y0,x1,y1=rect; maxx=max(x); minx=min(x); ymin=min(0,min(y),min(exact[1]) if exact else 0,min(other[1]) if other else 0); ymax=max(y+([max(exact[1])] if exact else [])+([max(other[1])] if other else []))*1.12
    if ymax==ymin:ymax+=1
    xy=lambda a,b:(x0+(a-minx)/(maxx-minx)*(x1-x0),y1-(b-ymin)/(ymax-ymin)*(y1-y0))
    panel(d,(x0-30,y0-65,x1+35,y1+90))
    for k in range(5):
        yy=y0+(y1-y0)*k/4
        d.line((x0,yy,x1,yy),fill=GRID,width=2);tx(d,(x0-14,yy),f"{ymax-(ymax-ymin)*k/4:.2g}",22,MUTED,False,"rm")
    d.line((x0,y0,x0,y1),fill=MUTED,width=3);d.line((x0,xy(0,0)[1],x1,xy(0,0)[1]),fill=MUTED,width=3)
    tx(d,(x0-10,y0-45),lab,28,WHITE,True);tx(d,(x1,y1+65),name,28,WHITE,True,'ra')
    if mode:
        for j in range(len(x)-1):
            if j>int(u*(len(x)-1)): break
            a,b=x[j:j+2];p,q=y[j:j+2]
            if mode=='rect':poly=[xy(a,0),xy(a,p),xy(b,p),xy(b,0)]
            else:poly=[xy(a,0),xy(a,p),xy(b,q),xy(b,0)]
            d.polygon(poly,fill='#20606a' if j%2==0 else '#174b58',outline=CYAN,width=3)
    if exact:
        d.line([xy(a,b) for a,b in zip(*exact)],fill=AMBER,width=5)
    if other:
        d.line([xy(a,b) for a,b in zip(*other)],fill=GREEN,width=5)
    for j,(a,b) in enumerate(zip(x,y)):
        xx,yy=xy(a,b);d.line((xx,xy(a,0)[1],xx,yy),fill=CYAN,width=4); d.ellipse((xx-8,yy-8,xx+8,yy+8),fill=CYAN)
        if len(x)<=9 or j in (0,len(x)//2,len(x)-1):tx(d,(xx,y1+25),f'{a:g}',23,MUTED,False,'mt')
    a=min(maxx,minx+(maxx-minx)*u); d.line([xy(a,ymin),xy(a,ymax)],fill=WHITE,width=2)
def frame(i,u=1):
    u=float(np.clip(u,0,1));s=SCENES[i-1]
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    im.paste(Image.open(ASSETS/'identidad/Intellecta_Imagen_Perfil.png').convert('RGB').resize((100,100)),(58,100))
    tx(d,(170,120),'INTELLECTA',31,WHITE,True);tx(d,(170,165),CATEGORY,23,MUTED)
    tx(d,(955,147),f'{i:02}/{len(SCENES):02}',28,CYAN,True,'rm');d.line((70,230,960,230),fill=GRID,width=3)
    tx(d,(72,270),s['kick'],30,CYAN,True);txt(d,335,s['title'],54)
    if i==4:
        panel(d,(80,465,940,1390))
        cx,cy,rr=510,855,270
        d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),outline=MUTED,width=5)
        d.line((cx-rr-50,cy,cx+rr+50,cy),fill=GRID,width=3)
        d.line((cx,cy-rr-50,cx,cy+rr+50),fill=GRID,width=3)
        tx(d,(cx+rr+10,cy-42),'Re',27,WHITE,True);tx(d,(cx+15,cy-rr-55),'Im',27,WHITE,True)
        tx(d,(cx+rr,cy+18),'1',25,MUTED,False,'mt');tx(d,(cx-rr,cy+18),'−1',25,MUTED,False,'mt')
        d.line((cx+rr*.5-16,cy-16,cx+rr*.5+16,cy+16),fill=AMBER,width=7)
        d.line((cx+rr*.5-16,cy+16,cx+rr*.5+16,cy-16),fill=AMBER,width=7)
        tx(d,(cx+rr*.5,cy+53),'0,5',30,AMBER,True,'mt')
        txt(d,500,'H(z) = 0,5/(z−0,5)',42,CYAN)
        txt(d,1210,'× Polo dentro del círculo unitario',35,AMBER)
        txt(d,1290,'ROC causal |z| > 0,5',33,WHITE)
    elif s.get('diagram'):
        panel(d,(80,460,940,1320))
        typ=s['diagram']
        def wire(a,b,col=WHITE):d.line((a,b),fill=col,width=5)
        def ground(x,y):
            wire((x,y),(x,y+30))
            for i,w in enumerate([90,60,30]):wire((x-w//2,y+30+i*13),(x+w//2,y+30+i*13))
        def resistor(x,y0,y1):
            pts=[(x,y0)]+[(x+(20 if j%2==0 else -20),y0+25+j*(y1-y0-50)/7) for j in range(8)]+[(x,y1)]
            d.line(pts,fill=WHITE,width=5)
        x=610; txt(d,490,'VCC = 10 V' if typ=='bjt' else 'VDD = 12 V',40,AMBER)
        wire((x,565),(x,605));resistor(x,605,785);wire((x,785),(x,865))
        tx(d,(660,660),'RC = 5 kΩ' if typ=='bjt' else 'Carga 6 Ω',31,WHITE,True)
        d.ellipse((x-10,820,x+10,840),fill=CYAN);wire((x,830),(865,830),CYAN);tx(d,(875,830),'vC' if typ=='bjt' else 'vDS',32,CYAN,True,'lm')
        if typ=='bjt':
            d.ellipse((405,865,665,1125),outline=GRID,width=4)
            wire((470,910),(470,1080));wire((470,952),(x,865));arrow(d,(470,1038),(x,1125),WHITE,6)
            wire((x,1125),(x,1160));ground(x,1160)
            wire((205,995),(470,995),CYAN)
            tx(d,(206,928),'VB + vbe(t)',31,CYAN,True);tx(d,(400,975),'B',27,WHITE,True);tx(d,(675,880),'C',27,WHITE,True);tx(d,(675,1120),'E',27,WHITE,True)
            arrow(d,(710,700),(710,805),AMBER,5);tx(d,(742,740),'iC',30,AMBER,True)
        else:
            wire((x,865),(x,915));wire((x-55,915),(x-55,1070));wire((x-125,928),(x-125,1055),CYAN)
            wire((205,990),(x-125,990),CYAN);tx(d,(205,925),'Driver',31,CYAN,True)
            wire((x-55,1070),(x,1100));wire((x,1100),(x,1160));ground(x,1160)
            tx(d,(745,950),'NMOS',31,WHITE,True);tx(d,(674,885),'D',29,WHITE,True);tx(d,(670,1090),'S',29,WHITE,True)
        txt(d,1370,s['formula'],39,CYAN);txt(d,1430,s['note'],27,MUTED)
    elif s.get('dual'):
        for j,p in enumerate(s['dual']):
            plot(d,(145,505+495*j,870,850+495*j),p['x'],p['y'],None,u,None,p['lab'],p['name'])
        txt(d,1450,s['formula'],33,CYAN)
    elif s.get('plot'):
        p=s['plot'];plot(d,(145,585,870,1115),p['x'],p['y'],p.get('exact'),u,p.get('mode'),p.get('lab','f(x)'),p.get('name','x'),p.get('other'))
        txt(d,1255,s['formula'],42,CYAN);txt(d,1360,s['note'],33,AMBER)
    else:cards(d,s['cards'],520)
    d.rounded_rectangle((70,1508,950,1705),27,fill='#061623',outline=GRID,width=2)
    for j,l in enumerate(s['sub']):txt(d,1545+j*53,l,35,WHITE,False)
    center(d,1760,'CONOCIMIENTO EN MOVIMIENTO',24,MUTED,True)
    d.rounded_rectangle((90,1810,930,1820),5,fill=GRID);d.rounded_rectangle((90,1810,90+840*((i-1+u)/len(SCENES)),1820),5,fill=CYAN)
    return im
if __name__=='__main__':
    import sys
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    for i in range(1,len(SCENES)+1):frame(i,1).save(out/f'{EPID}_{i:02}.png')
