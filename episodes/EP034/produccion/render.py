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
    if info[0]=='plot':
        _,ser,xlab,ylab,extra,lg=info
        panel(d,(75,470,955,1350),GRID);plot(d,ser,(183,580,890,1010),u,xlab,ylab,lg)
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
    if i in (1,2,3,4,6):
        d.rectangle((65,465,963,1480),fill=BG)
        panel(d,(75,470,955,1350),GRID)
        def blk(x,y,w,h,label,sub=''):
            panel(d,(x,y,x+w,y+h),CYAN)
            fit(d,x+w//2,y+20,label,w-20,34)
            if sub:fit(d,x+w//2,y+68,sub,w-20,26,MUTED)
        def summ(x,y,sign):
            d.ellipse((x-42,y-42,x+42,y+42),fill=PANEL,outline=AMBER,width=4)
            tx(d,(x,y),'Σ',37,WHITE,True,'mm')
            tx(d,(x-51,y-32),'+',24,AMBER,True)
            tx(d,(x+12,y+50),sign,28,AMBER,True)
        y=730
        if i==1:
            tx(d,(100,y-55),'R',38,CYAN,True);arrow(d,(110,y),(343,y));blk(345,y-70,330,140,'M(s)','Sistema');arrow(d,(675,y),(900,y));tx(d,(880,y-55),'C',38,GREEN,True)
            fit(d,510,1050,'R(s) → M(s) → C(s)',830,39,WHITE)
            fit(d,510,1125,'Objetivo: C(s)/R(s)',830,38,AMBER)
        elif i==2:
            tx(d,(105,y-50),'R',35,CYAN,True);arrow(d,(110,y),(210,y));blk(215,y-70,245,140,'G₁','2/(s+1)');arrow(d,(460,y),(550,y));blk(555,y-70,235,140,'G₂','3');arrow(d,(790,y),(895,y));tx(d,(870,y-58),'C',35,GREEN,True)
            arrow(d,(510,835),(510,930),AMBER);blk(290,945,440,150,'G₁G₂','6/(s+1)')
            fit(d,510,1160,'Se conserva C(s)/R(s)',830,35,AMBER)
        else:
            sign='+' if i==6 else '−'
            tx(d,(100,y-52),'R',34,CYAN,True);arrow(d,(110,y),(205,y));summ(250,y,sign);arrow(d,(292,y),(424,y));tx(d,(340,y-45),'E',30,MUTED,True)
            blk(430,y-68,300,136,'G(s)','6/(s+1)');arrow(d,(730,y),(905,y));tx(d,(870,y-55),'C',34,GREEN,True)
            d.ellipse((795,y-7,809,y+7),fill=GREEN)
            d.line((802,y,802,1060,642,1060),fill=AMBER,width=5)
            arrow(d,(802,1060),(642,1060),AMBER)
            blk(414,1000,225,120,'H(s)','1')
            d.line((414,1060,250,1060,250,y+42),fill=AMBER,width=5);arrow(d,(250,1060),(250,y+45),AMBER)
            if i==3:
                fit(d,510,1190,'E = R − C · C = GE',830,37,AMBER)
            elif i==4:
                fit(d,510,1180,'M = NG·DH/(DG·DH + NG·NH)',840,31,AMBER)
                fit(d,510,1242,'M = 6/(s+7)',840,43,GREEN)
            else:
                fit(d,510,1180,'M = NG·DH/(DG·DH − NG·NH)',840,31,AMBER)
                fit(d,510,1242,'M = 6/(s−5) → inestable',840,36,PINK)
        # An animated marker traces the forward path.
        xx=115+77*u;d.ellipse((xx-8,730-8,xx+8,730+8),fill=AMBER)
    d.rounded_rectangle((70,1508,950,1705),27,fill='#061623',outline=GRID,width=2)
    for j,l in enumerate(subtitle):fit(d,510,1545+j*53,l,840,35,WHITE,False)
    center(d,1760,'CONOCIMIENTO EN MOVIMIENTO',24,MUTED,True)
    return im
if __name__=='__main__':
    import sys
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    for i in range(1,len(SCENES)+1):frame(i,1).save(out/f'{TITLE.split()[0]}_{i:02}.png')
