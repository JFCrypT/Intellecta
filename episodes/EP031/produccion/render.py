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

from model import TITLE,SCENES,scene_data
def fit(d,x,y,s,maxw=880,n=48,c=WHITE,b=True):
    font=f(n,b)
    while d.textlength(s,font=font)>maxw:
        n-=1;font=f(n,b)
    tx(d,(x,y),s,n,c,b,'mt')
def plot(d,series,rect,u,xlabel,ylabel,log=False):
    import numpy as np
    x1,y1,x2,y2=rect
    xs=np.concatenate([np.asarray(v[1]) for v in series]);ys=np.concatenate([np.asarray(v[2]) for v in series])
    xmin,xmax=float(xs.min()),float(xs.max());ymin,ymax=float(ys.min()),float(ys.max())
    if ymin==ymax:ymin-=1;ymax+=1
    pad=(ymax-ymin)*.12;ymin-=pad;ymax+=pad
    def xy(x,y):return (x1+(x-xmin)/(xmax-xmin)*(x2-x1),y2-(y-ymin)/(ymax-ymin)*(y2-y1))
    for i in range(5):
        a=xmin+i*(xmax-xmin)/4;px=xy(a,ymin)[0]
        d.line((px,y1,px,y2),fill=GRID,width=2)
        lab=f'{10**a:.2g}' if log else f'{a:.2g}'
        tx(d,(px,y2+16),lab,25,MUTED,False,'mt')
    for i in range(5):
        a=ymin+i*(ymax-ymin)/4;py=xy(xmin,a)[1]
        d.line((x1,py,x2,py),fill=GRID,width=2);tx(d,(x1-10,py),f'{a:.2g}',22,MUTED,False,'rm')
    for j,(label,x,y,col,style) in enumerate(series):
        x=np.asarray(x);y=np.asarray(y);pts=[xy(a,b) for a,b in zip(x,y)]
        if style=='dots':
            for a,b in pts:d.ellipse((a-8,b-8,a+8,b+8),fill=col)
        else:
            d.line(pts,fill=col,width=5)
        k=min(len(x)-1,int(u*(len(x)-1)));a,b=pts[k]
        d.ellipse((a-10,b-10,a+10,b+10),fill=col,outline=WHITE,width=2)
    fit(d,(x1+x2)//2,y2+65,xlabel,760,28,MUTED,False)
    fit(d,(x1+x2)//2,y1-51,ylabel,760,30,WHITE,True)
    for j,(label,x,y,col,style) in enumerate(series):
        yy=y2+125+44*j;d.line((x1+20,yy+15,x1+65,yy+15),fill=col,width=6);tx(d,(x1+82,yy),label,29,WHITE)
def frame(i,u=1):
    u=float(np.clip(u,0,1));kick,title,subtitle,speech=SCENES[i-1]
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    im.paste(Image.open(ASSETS/'identidad/Intellecta_Imagen_Perfil.png').convert('RGB').resize((100,100)),(58,100))
    tx(d,(170,120),'INTELLECTA',31,WHITE,True);fit(d,430,165,TITLE,500,23,MUTED,False)
    tx(d,(955,147),f'{i:02}/{len(SCENES):02}',28,CYAN,True,'rm');d.line((70,230,960,230),fill=GRID,width=3)
    fit(d,510,270,kick,850,31,CYAN);fit(d,510,333,title,860,55)
    info=scene_data(i)
    if i == 7:
        panel(d,(75,480,955,1455),GRID)
        fit(d,510,510,'CHEBYSHEV · 3 dB · ORDEN 8',830,37,CYAN)
        for y,head,col in [(585,'PA · 3 kHz · orden 4',AMBER),(925,'PB · 10 kHz · orden 4',CYAN)]:
            fit(d,510,y,head,820,36,col)
            for j,(x,a,b) in enumerate([(110,'2,1853','5,5339'),(548,'0,1964','1,2009')]):
                panel(d,(x,y+58,x+345,y+226),col)
                fit(d,x+172,y+72,f'Célula {j+1} · orden 2',330,29,col)
                fit(d,x+172,y+122,f'aᵢ = {a}',330,29,WHITE)
                fit(d,x+172,y+164,f'bᵢ = {b}',330,29,WHITE)
            arrow(d,(455,y+142),(548,y+142),col,6)
        arrow(d,(890,811),(890,863),AMBER,5)
        d.line([(890,863),(110,863),(110,918)],fill=AMBER,width=5)
        arrow(d,(110,918),(110,970),AMBER,5)
        fit(d,510,1200,'Butterworth: banda máximamente plana',830,32,WHITE)
        fit(d,510,1260,'Chebyshev I: rizado y transición más rápida',830,30,WHITE)
        fit(d,510,1330,'Coeficientes y cortes nominales por rama',830,30,MUTED)
    elif i in (5,6):
        panel(d,(75,470,955,1450),GRID)
        if i == 5:
            for x,label in [(155,'PA · 50 Hz'),(565,'PB · 200 Hz')]:
                panel(d,(x,510,x+300,600),CYAN)
                fit(d,x+150,535,label,280,29,CYAN)
            arrow(d,(90,555),(155,555),WHITE,5);arrow(d,(455,555),(565,555),WHITE,5);arrow(d,(865,555),(935,555),WHITE,5)
        else:
            for y,label in [(490,'PB · 50 Hz'),(600,'PA · 200 Hz')]:
                panel(d,(290,y,650,y+85),CYAN);fit(d,470,y+24,label,350,29,CYAN)
            d.line([(100,587),(175,587),(175,532)],fill=WHITE,width=5);arrow(d,(175,532),(290,532),WHITE,5)
            arrow(d,(175,642),(290,642),WHITE,5);d.line([(175,587),(175,642)],fill=WHITE,width=5)
            d.line([(650,532),(780,532),(780,570)],fill=WHITE,width=5)
            d.line([(650,642),(780,642),(780,604)],fill=WHITE,width=5)
            d.ellipse((750,557,810,617),outline=AMBER,width=5);tx(d,(780,587),'Σ',30,AMBER,True,'mm')
            arrow(d,(810,587),(935,587),WHITE,5)
        _,ser,xlab,ylab,extra,lg=info
        plot(d,ser,(183,780,890,1060),u,xlab,ylab,lg)
        fit(d,510,1400,extra,840,31,AMBER)
    elif info[0]=='plot':
        _,ser,xlab,ylab,extra,lg=info
        panel(d,(75,470,955,1350),GRID);plot(d,ser,(183,580,890,1010),u,xlab,ylab,lg)
        if i == 3:
            fit(d,510,1240,'H(s) = 1/[1+(R₁+R₂)C₁s+R₁R₂C₁C₂s²]',830,31,CYAN)
            fit(d,510,1290,'A = 1 · Butterworth · corte 50 Hz',830,30,WHITE)
        elif i == 4:
            fit(d,510,1210,'H(s) = R₁R₂C₁C₂s² / D(s)',830,31,CYAN)
            fit(d,510,1265,'D(s) = 1+(C₁+C₂)R₂s+R₁R₂C₁C₂s²',830,29,CYAN)
            fit(d,510,1315,'A = 1 · Butterworth · corte 200 Hz',830,30,WHITE)
        fit(d,510,1390,extra,840,31,AMBER)
    else:
        _,boxes,extra=info
        n=len(boxes);height=min(155,(790-55*(n-1))//n);y=505
        for k,(head,body) in enumerate(boxes):
            panel(d,(85,y,935,y+height),CYAN if k==round(u*(n-1)) else GRID)
            fit(d,510,y+18,head,810,40,CYAN);fit(d,510,y+75,body,810,34,WHITE,False)
            if k<n-1:arrow(d,(510,y+height+4),(510,y+height+44),AMBER,5)
            y+=height+55
        fit(d,510,1395,extra,845,29,AMBER)
    d.rounded_rectangle((70,1508,950,1705),27,fill='#061623',outline=GRID,width=2)
    for j,l in enumerate(subtitle):fit(d,510,1545+j*53,l,840,35,WHITE,False)
    center(d,1760,'CONOCIMIENTO EN MOVIMIENTO',24,MUTED,True)
    return im
if __name__=='__main__':
    import sys
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    for i in range(1,len(SCENES)+1):frame(i,1).save(out/f'{TITLE.split()[0]}_{i:02}.png')
