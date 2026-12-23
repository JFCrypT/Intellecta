"""EP013 visual storyboard and deterministic 1080x1920 animation frames."""
from pathlib import Path
import os, math
os.environ.setdefault("MPLCONFIGDIR","/tmp/intellecta-mpl")
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
from io import BytesIO
W,H=1080,1920
BG='#071c29'; PANEL='#0b2b3c'; GRID='#214656'; WHITE='#f5f2e9'; MUTED='#b5c7d0'; CYAN='#0ed6c2'; AMBER='#ffc66a'; PINK='#ff829b'; COLORS=[CYAN,AMBER,PINK]
HERE=Path(__file__).resolve().parent
ASSETS=next((p/'assets' for p in HERE.parents if (p/'assets'/'identidad'/'Intellecta_Imagen_Perfil.png').is_file()),HERE/'assets')
def font(n,b=False):
    preferred=Path(os.getenv('INTELLECTA_FONT_DIR',str(ASSETS/'fonts')))
    names=('Inter-Bold.ttf','Inter_700Bold.ttf','Inter-Bold.otf') if b else ('Inter-Regular.ttf','Inter_400Regular.ttf','Inter-Regular.otf')
    roots=(preferred,Path('/usr/share/fonts/truetype/artifacts/inter'))
    p=next((r/name for r in roots for name in names if (r/name).is_file()),None)
    if p is None:raise FileNotFoundError('Inter Regular/Bold: configure INTELLECTA_FONT_DIR')
    return ImageFont.truetype(str(p),n)
def tx(d,xy,s,n=40,c=WHITE,b=False,anchor=None):d.text(xy,s,font=font(n,b),fill=c,anchor=anchor)
def center(d,y,s,n=45,c=WHITE,b=False):tx(d,(510,y),s,n,c,b,'mt')
def multiline(d,y,ls,n=44,c=WHITE,b=False,gap=12):
    for s in ls:center(d,y,s,n,c,b);y+=n+gap
def panel(d,box):d.rounded_rectangle(box,32,fill=PANEL,outline=GRID,width=3)
def base(i,title,kicker,subtitle):
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    logo=Image.open(ASSETS/'identidad'/'Intellecta_Imagen_Perfil.png').convert('RGB')
    im.paste(logo.resize((100,100)),(58,100))
    tx(d,(170,121),'INTELLECTA',31,WHITE,True);tx(d,(170,165),'MATEMÁTICAS  /  NÚMEROS',23,MUTED)
    tx(d,(956,147),f'{i:02}/09',28,CYAN,True,'rm')
    d.line((70,230,960,230),fill=GRID,width=3);tx(d,(72,270),kicker,30,CYAN,True)
    multiline(d,335,title,72,WHITE,True,2)
    d.rounded_rectangle((70,1508,950,1705),27,fill='#061623',outline=GRID,width=2)
    multiline(d,1545,subtitle,44,WHITE,False,11)
    tx(d,(510,1760),'CONOCIMIENTO EN MOVIMIENTO',24,MUTED,True,'mt')
    return im,d
def glob(x,y,box,lim):
    x0,y0,x1,y1=box;scale=min(x1-x0,y1-y0)/(2*lim)
    return ((x0+x1)/2+x*scale,(y0+y1)/2-y*scale)
def dot(d,p,c,r=17):
    x,y=p
    d.ellipse((x-r-7,y-r-7,x+r+7,y+r+7),outline=c,width=2)
    d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=WHITE,width=2)
def chart(d,box,lim,p,trail=None,triangle=False,labels=False,shared=False):
    panel(d,box);x0,y0,x1,y1=box
    for j in [-2,-1,0,1,2]:
        if abs(j)<lim:
            a=glob(j,-lim,box,lim);b=glob(j,lim,box,lim)
            d.line((*a,*b),fill=GRID,width=1)
            a=glob(-lim,j,box,lim);b=glob(lim,j,box,lim)
            d.line((*a,*b),fill=GRID,width=1)
    if trail is not None:
        for k,c in enumerate(COLORS):
            if shared: c='#8fa8b4'
            pts=[glob(*q,box,lim) for q in trail[:,k,:]]
            if len(pts)>1:d.line(pts,fill=c,width=3)
    pix=[glob(*q,box,lim) for q in p]
    if triangle:d.line(pix+[pix[0]],fill='#8fa8b4',width=3)
    for k,(point,c) in enumerate(zip(pix,COLORS)):
        dot(d,point,c,15 if x1-x0<500 else 20)
        if labels:tx(d,(point[0]+22,point[1]-30),f'm{k+1}',32,c,True)
def eq(im,y,formula,dpi=210):
    # mathtext default opaque white: use pixel luminance as alpha from a dark text render instead
    buf=BytesIO();math_to_image(formula,buf,dpi=dpi,format='png',color='black',prop=FontProperties(size=29))
    a=np.asarray(Image.open(buf).convert('RGB'));alpha=255-a[:,:,0]
    rgba=np.zeros((*alpha.shape,4),dtype=np.uint8);rgba[:,:,:3]=(245,242,233);rgba[:,:,3]=alpha
    b=Image.fromarray(rgba,'RGBA')
    maxw=810
    if b.width>maxw:b=b.resize((maxw,round(b.height*maxw/b.width)),Image.Resampling.LANCZOS)
    im.paste(b,(510-b.width//2,y),b)
def arrow(d,a,b,c,width=7):
    d.line((a,b),fill=c,width=width)
    angle=math.atan2(b[1]-a[1],b[0]-a[0]);s=22
    d.polygon([b,(b[0]-s*math.cos(angle-.42),b[1]-s*math.sin(angle-.42)),(b[0]-s*math.cos(angle+.42),b[1]-s*math.sin(angle+.42))],fill=c)

from model import PRIMES,COUNT,prime_count,li,zeros,zeta_line
SCENES=[
(['Los primos y','una recta'], '01  /  HIPÓTESIS DE RIEMANN',['¿Qué conecta los primos','con el plano complejo?']),
(['Contar primos'], '02  /  DISTRIBUCIÓN',['Una tendencia asintótica,','no una igualdad exacta.']),
(['La función zeta'], '03  /  IDENTIDAD DE EULER',['Los naturales y los primos','en una misma función.']),
(['Más allá de','la serie'], '04  /  CONTINUACIÓN',['Ceros triviales: enteros','negativos pares.']),
(['La recta crítica'], '05  /  ENUNCIADO',['Todos los ceros no triviales','tendrían parte real 1/2.']),
(['Tres ceros','calculados'], '06  /  EVIDENCIA NUMÉRICA',['Verificar ejemplos finitos','no prueba el caso general.']),
(['¿Por qué','importa la recta?'], '07  /  ERROR DE ESTIMACIÓN',['La ubicación de los ceros','controla el error en los primos.']),
(['Un anuncio','histórico'], '08  /  20 NOVIEMBRE 2026',['Alpöge y Claude: una prueba','formalizada en Lean.']),
(['¿Está resuelto?'], '09  /  ESTADO ACTUAL',['Verificación formal y','comprensión humana difieren.'])
]
def lines(d,y,ls,c=WHITE,n=37,b=False):multiline(d,y,ls,n,c,b,10)
def pill(d,y,s,c=CYAN):
    panel(d,(100,y,920,y+90));center(d,y+24,s,36,c,True)
def plot(d,box,xlim,ylim,xticks,yticks,series,xtitle=None):
    panel(d,box);a,b,c,e=box
    left,right,top,bottom=a+98,c-40,b+64,e-72
    def xy(x,y):return left+(right-left)*(x-xlim[0])/(xlim[1]-xlim[0]),bottom-(bottom-top)*(y-ylim[0])/(ylim[1]-ylim[0])
    for x,label in xticks:
        px=xy(x,ylim[0])[0];d.line((px,top,px,bottom),fill=GRID,width=2); tx(d,(px,bottom+13),str(label),24,MUTED,False,'mt')
    for y,label in yticks:
        py=xy(xlim[0],y)[1];d.line((left,py,right,py),fill=GRID,width=2);tx(d,(left-12,py),str(label),24,MUTED,False,'rm')
    for xx,yy,col,width in series:
        pts=[xy(float(x),float(y)) for x,y in zip(xx,yy) if xlim[0]<=x<=xlim[1]]
        if len(pts)>1:d.line(pts,fill=col,width=width,joint='curve')
    if xtitle:tx(d,(right,bottom+43),xtitle,23,MUTED,False,'rt')
    return xy
def primegrid(d,y,u):
    panel(d,(85,y,935,y+470))
    for k in range(1,51):
        x=111+((k-1)%10)*82;z=y+36+((k-1)//10)*79
        active=PRIMES[k] and k<=max(2,int(50*u))
        d.rounded_rectangle((x,z,x+67,z+63),12,fill=('#11494f' if active else BG),outline=(CYAN if active else GRID),width=2)
        tx(d,(x+33,z+32),str(k),32,CYAN if active else MUTED,active,'mm')
def strip(d,box,u,labels=True):
    panel(d,box);x0,y0,x1,y1=box; left=x0+90;right=x1-65;top=y0+80;bottom=y1-75
    def xy(sig,t):return left+(right-left)*(sig+.25)/1.5,bottom-(bottom-top)*(t+30)/60
    l=xy(0,0)[0];r=xy(1,0)[0];m=xy(.5,0)[0]; axis=xy(0,0)[1]
    d.rectangle((l,top,r,bottom),fill='#103b4b')
    for tt in (-30,-20,-10,0,10,20,30):
        py=xy(0,tt)[1];d.line((left,py,right,py),fill=GRID,width=2)
        tx(d,(left-10,py),str(tt),25,MUTED,False,'rm')
    arrow(d,(left,axis),(right+20,axis),MUTED,3)
    arrow(d,(l,bottom),(l,top-25),MUTED,3)
    for sig,lab in [(0,'0'),(.5,'1/2'),(1,'1')]:
        px=xy(sig,0)[0]
        d.line((px,top,px,bottom),fill=CYAN if sig==.5 else MUTED,width=6 if sig==.5 else 2)
        tx(d,(px,bottom+15),lab,28,CYAN if sig==.5 else MUTED,True,'mt')
    if labels:tx(d,(l-12,top-36),'Im(s)',25,MUTED,False,'rb')
    tx(d,(right+20,axis-25),'Re(s)',25,MUTED,False,'ra')
    if labels:
        for j,z in enumerate(zeros()):
            if (j+1)/3>u+.2:continue
            t=float(z.imag)
            dot(d,xy(.5,t),AMBER,12);dot(d,xy(.5,-t),AMBER,12)
    return xy
def frame(i,u=1.):
    u=max(0,min(1,u))
    title,k,sub=SCENES[i-1];im,d=base(i,title,k,sub)
    if i==1:
        primegrid(d,550,u)
        center(d,1043,'¿Qué tienen en común con esto?',35,AMBER,True)
        strip(d,(85,1110,935,1460),1,False)
        center(d,1124,'Una recta en el plano complejo',32,CYAN,True)
    elif i==2:
        eq(im,530,r'$\pi(x)=\#\{p\leq x:\ p\ \mathrm{primo}\}$')
        xx=np.arange(2,1001);end=max(10,int(1000*u))
        # Staircase with duplicate coordinates at jumps.
        xstep=np.repeat(xx,2)[1:];ystep=np.repeat(prime_count(xx),2)[:-1]
        lim=1000
        plot(d,(85,670,935,1160),(0,lim),(0,180),[(0,0),(250,250),(500,500),(750,750),(1000,1000)],[(0,0),(50,50),(100,100),(150,150)],
             [(xstep[xstep<=end],ystep[xstep<=end],CYAN,5),(xx[xx<=end],xx[xx<=end]/np.log(xx[xx<=end]),AMBER,4)],'x')
        tx(d,(130,1188),'Cian: conteo exacto',32,CYAN,True);tx(d,(560,1188),'Ámbar: x/ln x',32,AMBER,True)
        eq(im,1260,r'$\pi(x)\sim\frac{x}{\ln x}\quad(x\to\infty)$')
        center(d,1400,'Ejemplo: 168 primos hasta 1000',36,WHITE,True)
    elif i==3:
        panel(d,(85,560,935,860));center(d,595,'SERIE SOBRE LOS NATURALES',32,CYAN,True)
        eq(im,650,r'$\zeta(s)=\sum_{n=1}^{\infty}\frac{1}{n^s}$',dpi=142)
        center(d,809,'n = 1, 2, 3, 4, ...',31,MUTED)
        center(d,873,'=',66,AMBER,True)
        panel(d,(85,955,935,1275));center(d,985,'PRODUCTO SOBRE LOS PRIMOS',32,CYAN,True)
        eq(im,1050,r'$\zeta(s)=\prod_{p\ \mathrm{primo}}\frac{1}{1-p^{-s}}$',dpi=142)
        center(d,1210,'p = 2, 3, 5, 7, 11, ...',31,MUTED)
        eq(im,1323,r'$\mathrm{Re}(s)>1,\qquad \zeta(2)=\frac{\pi^2}{6}$')
    elif i==4:
        panel(d,(85,560,935,865));center(d,596,'s es un número complejo',40,CYAN,True)
        eq(im,675,r'$s=\sigma+it,\qquad i^2=-1$')
        lines(d,786,['La serie anterior exige Re(s) > 1.'],MUTED,30)
        panel(d,(85,905,935,1360));center(d,940,'EXTENSIÓN MEROMORFA',35,CYAN,True)
        center(d,1000,'Único polo simple: s = 1',37,AMBER,True)
        y=1175;arrow(d,(130,y),(908,y),MUTED,4)
        for n,x in [(-6,180),(-4,355),(-2,530),(0,705),(1,792)]:
            d.line((x,y-12,x,y+12),fill=GRID,width=3)
            tx(d,(x,y+40),str(n),27,MUTED,True,'mt')
            if n<0:dot(d,(x,y),CYAN,15)
            if n==1:tx(d,(x,y-45),'POLO',27,AMBER,True,'mb')
        center(d,1280,'ζ(−2) = ζ(−4) = ζ(−6) = ... = 0',33,CYAN,True)
        center(d,1400,'El resto de los ceros no son triviales.',32,WHITE)
    elif i==5:
        eq(im,516,r'$\zeta(s)=0,\quad 0<\mathrm{Re}(s)<1$')
        strip(d,(85,635,935,1220),u)
        center(d,1250,'Franja crítica: 0 < Re(s) < 1',32,MUTED)
        eq(im,1310,r'$\mathrm{Re}(s)=\frac{1}{2}$',dpi=165)
        center(d,1440,'Riemann, 1859',33,AMBER,True)
    elif i==6:
        eq(im,530,r'$|\zeta(\frac{1}{2}+it)|$')
        t,v=zeta_line();end=max(2,30*u);mask=t<=end
        xy=plot(d,(85,650,935,1080),(0,30),(0,3.4),[(0,0),(10,10),(20,20),(30,30)],[(0,0),(1,1),(2,2),(3,3)],[(t[mask],v[mask],CYAN,5)],'t')
        for j,z in enumerate(zeros()):
            if float(z.imag)<=end:dot(d,xy(float(z.imag),0),AMBER,10)
        panel(d,(85,1125,935,1445));center(d,1150,'ORDENADAS DE LOS PRIMEROS 3 CEROS',29,AMBER,True)
        for j,z in enumerate(zeros()):
            tx(d,(150,1225+62*j),f'{j+1}.',31,MUTED,True);tx(d,(300,1225+62*j),f't = {float(z.imag):.6f}',37,CYAN,True)
    elif i==7:
        eq(im,555,r'$\pi(x)=\mathrm{Li}(x)+O(\sqrt{x}\log x)$')
        center(d,640,'Equivalente a la hipótesis de Riemann',30,AMBER,True)
        xx=np.arange(2,1001);err=prime_count(xx)-li(xx);end=max(10,int(1000*u))
        plot(d,(85,710,935,1170),(0,1000),(-20,5),[(0,0),(250,250),(500,500),(750,750),(1000,1000)],[(-20,-20),(-10,-10),(0,0)],[(xx[xx<=end],err[xx<=end],CYAN,5)],'x')
        center(d,1200,'Ejemplo numérico: error π(x) − Li(x)',34,CYAN,True)
        center(d,1275,'π(1000) = 168',42,WHITE,True)
        center(d,1340,'Li(1000) ≈ 177,61',42,AMBER,True)
        center(d,1420,'Li: integral logarítmica',30,MUTED)
    elif i==8:
        panel(d,(85,555,935,870))
        center(d,585,'LEVENT ALPÖGE + CLAUDE',43,CYAN,True)
        center(d,655,'20 NOV 2026',37,MUTED,True)
        center(d,720,'≈ 17 millones',78,AMBER,True)
        center(d,815,'de líneas en la biblioteca Lean original',29,MUTED)
        for j,(a,b,c) in enumerate([('Enunciado Mathlib','Comparación exacta',CYAN),('Compilación','Biblioteca completa',WHITE),('Núcleo y otros verificadores','Prueba exportada comprobada',CYAN)]):
            y=910+j*153;panel(d,(85,y,935,y+130));center(d,y+20,a,37,c,True);center(d,y+74,b,30,MUTED)
        center(d,1400,'Fuente: Lean FRO y Mathlib, 21/11/2026',30,AMBER,True)
    elif i==9:
        panel(d,(85,555,935,885))
        center(d,586,'CLAY MATHEMATICS INSTITUTE',32,CYAN,True)
        center(d,655,'23 DIC 2026',42,WHITE,True)
        center(d,730,'Estado: ACTIVO',57,AMBER,True)
        center(d,812,'Reconoce anuncio y verificación formal',30,MUTED)
        for y,a,b,c in [(920,'Prueba formal','Verificación reportada',CYAN),(1090,'Comprensión rigurosa','Trabajo matemático en curso',AMBER)]:
            panel(d,(85,y,935,y+145));center(d,y+25,a,43,c,True);center(d,y+88,b,32,MUTED)
        center(d,1340,'¿Qué te sorprende más?',44,WHITE,True)
        center(d,1410,'Primos, recta crítica o Lean',33,CYAN,True)
    # Motion in otherwise static explanatory scenes: highlight the active
    # panel without covering text. The final frame equals the storyboard.
    stages={3:[(85,560,935,860),(85,955,935,1275)],
            4:[(85,560,935,865),(85,905,935,1360)],
            8:[(85,555,935,870),(85,910,935,1040),(85,1063,935,1193),(85,1216,935,1346)],
            9:[(85,555,935,885),(85,920,935,1065),(85,1090,935,1235)]}
    if i in stages and u<.94:
        choices=stages[i];idx=min(len(choices)-1,int(u*len(choices)))
        d.rounded_rectangle(choices[idx],32,outline=CYAN,width=5)
    return im
if __name__=='__main__':
    import sys
    target=Path(sys.argv[1]) if len(sys.argv)>1 else HERE/'frames'
    target.mkdir(exist_ok=True,parents=True)
    for i in range(1,10):frame(i,1).save(target/f'EP013_{i:02}.png')
