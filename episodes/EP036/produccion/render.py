"""EP035 visual storyboard and deterministic 1080x1920 animation frames."""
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
ASSETS=next((p/'assets' for p in HERE.parents if (p/'assets'/'identidad'/'Intellecta_Imagen_Perfil.png').is_file()),HERE.parent/'assets')
def font(n,b=False):return ImageFont.truetype(str(Path(os.environ.get('INTELLECTA_FONT_DIR',ASSETS/'fonts'))/('Inter-Bold.otf' if b else 'Inter-Regular.otf')),n)
def tx(d,xy,s,n=40,c=WHITE,b=False,anchor=None):d.text(xy,s,font=font(n,b),fill=c,anchor=anchor)
def center(d,y,s,n=45,c=WHITE,b=False):tx(d,(510,y),s,n,c,b,'mt')
def multiline(d,y,ls,n=44,c=WHITE,b=False,gap=12):
    for s in ls:center(d,y,s,n,c,b);y+=n+gap
def panel(d,box):d.rounded_rectangle(box,32,fill=PANEL,outline=GRID,width=3)
def base(i,title,kicker,subtitle):
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    logo=Image.open(ASSETS/'identidad'/'Intellecta_Imagen_Perfil.png').convert('RGB')
    im.paste(logo.resize((100,100)),(58,100))
    tx(d,(170,121),'INTELLECTA',31,WHITE,True);tx(d,(170,165),'MATEMÁTICA  /  CONTROL',23,MUTED)
    tx(d,(956,147),f'{i:02}/08',28,CYAN,True,'rm')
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

from model import triangle,overlap,rc_step,rc_impulse
SCENES=[
    (['¿Por qué aparece','un triángulo?'],'01  /  CONVOLUCIÓN',['Dos pulsos rectangulares entran.','Una función triangular sale.']),
    (['La integral de','convolución'],'02  /  DEFINICIÓN',['Invertir, desplazar, multiplicar','e integrar para cada instante t.']),
    (['Dos pulsos','rectangulares'],'03  /  EJEMPLO',['Ambos valen uno entre 0 y 1.','Fuera de ese intervalo valen cero.']),
    (['Invertir y','desplazar'],'04  /  MÉTODO GRÁFICO',['El área del producto cambia','a medida que desplazamos g.']),
    (['El solapamiento','dibuja la salida'],'05  /  RESULTADO',['Crece hasta t = 1 y decrece','hasta t = 2.']),
    (['De la señal','al sistema'],'06  /  LTI',['Conocida la respuesta al impulso,','podemos calcular la salida.']),
    (['Ejemplo real:','un circuito RC'],'07  /  CONTROL Y CIRCUITOS',['La convolución con un escalón','da la tensión del capacitor.']),
    (['También en','tiempo discreto'],'08  /  CIERRE',['En discreto, la integral se vuelve','una suma. En Z, un producto.'])
]
def axes(d,box,xlim,ylim,xticks,yticks,xlabel='t',ylabel=None):
    panel(d,box); x0,y0,x1,y1=box;plot=(x0+90,y0+45,x1-43,y1-66)
    def P(x,y):
        return (plot[0]+(x-xlim[0])/(xlim[1]-xlim[0])*(plot[2]-plot[0]),plot[3]-(y-ylim[0])/(ylim[1]-ylim[0])*(plot[3]-plot[1]))
    for x in xticks:
        a=P(x,ylim[0]);b=P(x,ylim[1]);d.line((a,b),fill=GRID,width=2);tx(d,(a[0],plot[3]+9),str(x).replace('.',','),24,MUTED,False,'mt')
    for y in yticks:
        a=P(xlim[0],y);b=P(xlim[1],y);d.line((a,b),fill=GRID,width=2);tx(d,(plot[0]-11,a[1]),str(y).replace('.',','),24,MUTED,False,'rm')
    tx(d,(plot[2]+24,plot[3]+4),xlabel,25,MUTED)
    if ylabel:tx(d,(plot[0],box[1]+7),ylabel,25,WHITE,True)
    return P
def path(d,P,points,c,w=5):d.line([P(*q) for q in points],fill=c,width=w)
def rect(d,P,a,b,c,w=6):
    path(d,P,[(a,0),(a,1),(b,1),(b,0)],c,w)
def pulse_pair(d,t,box):
    P=axes(d,box,(-1.2,2.5),(-.12,1.25),[-1,0,1,2],[0,1],xlabel='τ')
    lo,hi=overlap(t)
    if hi>lo:
        p=P(lo,1);q=P(hi,0);d.rectangle((*p,*q),fill='#395d51')
    rect(d,P,0,1,CYAN);rect(d,P,t-1,t,AMBER)
    return lo,hi
def triangle_plot(d,box,t=2.5):
    P=axes(d,box,(-.4,2.4),(-.08,1.15),[0,1,2],[0,1],ylabel='y(t)')
    ts=np.linspace(-.4,min(t,2.4),401)
    path(d,P,zip(ts,triangle(ts)),CYAN,7)
    if 0<=t<=2:dot(d,P(t,float(triangle(t))),CYAN,12)
def frame(i,u=1.):
    title,k,sub=SCENES[i-1];im,d=base(i,title,k,sub)
    if i==1:
        center(d,535,'f(t)   *   g(t)',50,CYAN,True)
        P=axes(d,(75,610,490,915),(-.4,1.4),(-.12,1.3),[0,1],[0,1],ylabel='f(t)')
        rect(d,P,0,1,CYAN)
        P=axes(d,(530,610,945,915),(-.4,1.4),(-.12,1.3),[0,1],[0,1],ylabel='g(t)')
        rect(d,P,0,1,AMBER)
        center(d,950,'↓',58,AMBER,True)
        triangle_plot(d,(75,1030,945,1430))
    elif i==2:
        panel(d,(80,545,940,890))
        eq(im,610,r'$(f*g)(t)=\int_{-\infty}^{\infty}f(\tau)g(t-\tau)\,d\tau$')
        center(d,795,'τ: variable de integración',33,MUTED)
        for k,(l,c) in enumerate([('1. Invertir: g(−τ)',AMBER),('2. Desplazar: g(t−τ)',AMBER),('3. Multiplicar: f(τ)g(t−τ)',CYAN),('4. Integrar: área con signo',CYAN)]):
            yy=930+125*k;d.rounded_rectangle((100,yy,920,yy+96),18,fill=PANEL,outline=GRID,width=2)
            tx(d,(135,yy+24),l,39,c,True)
    elif i==3:
        for label,c,y in [('f(t)',CYAN,540),('g(t)',AMBER,970)]:
            P=axes(d,(85,y,935,y+350),(-.4,2.4),(-.1,1.25),[0,1,2],[0,1],ylabel=label)
            rect(d,P,0,1,c)
        center(d,1380,'f(t) = g(t) = u(t) − u(t−1)',38,WHITE,True)
    elif i==4:
        t=-.2+2.4*u
        center(d,535,'Cian: f(τ)     Amarillo: g(t−τ)',32,MUTED,True)
        lo,hi=pulse_pair(d,t,(80,600,940,1125))
        center(d,1160,f't = {t:.2f}'.replace('.',','),45,CYAN,True)
        center(d,1235,'Área sombreada = integral del producto',35,WHITE)
        center(d,1315,f'(f*g)(t) = {float(triangle(t)):.2f}'.replace('.',','),50,AMBER,True)
    elif i==5:
        t=2*u
        triangle_plot(d,(80,550,940,1050),t)
        panel(d,(85,1090,935,1440))
        eq(im,1110,r'$y(t)=t\quad(0\leq t\leq 1)$')
        eq(im,1210,r'$y(t)=2-t\quad(1<t\leq 2)$')
        eq(im,1310,r'$y(t)=0\quad(t<0\;\mathrm{o}\;t>2)$')
    elif i==6:
        panel(d,(85,555,935,890))
        tx(d,(155,710),'x(t)',44,CYAN,True,'mm');arrow(d,(240,710),(335,710),CYAN)
        d.rounded_rectangle((340,625,685,795),25,fill='#123d4f',outline=CYAN,width=4)
        center(d,655,'Sistema LTI',46,WHITE,True);center(d,730,'g(t)',42,AMBER)
        arrow(d,(690,710),(790,710),CYAN);tx(d,(850,710),'y(t)',44,CYAN,True,'mm')
        eq(im,940,r'$y(t)=\int_0^t x(\tau)g(t-\tau)\,d\tau$')
        multiline(d,1130,['Lineal e invariante en el tiempo','Sistema y entrada causales','Condiciones iniciales nulas'],34,MUTED,False)
        eq(im,1350,r'$Y(s)=G(s)\,X(s)$')
    elif i==7:
        panel(d,(85,530,935,860))
        # series resistor, output on capacitor to ground
        d.line((160,650,260,650),fill=WHITE,width=6)
        d.rectangle((260,628,435,672),outline=WHITE,width=5)
        d.line((435,650,750,650),fill=WHITE,width=6);d.line((600,650,600,725),fill=WHITE,width=6)
        d.line((550,725,650,725),fill=WHITE,width=7);d.line((550,750,650,750),fill=WHITE,width=7)
        d.line((600,750,600,800),fill=WHITE,width=5);d.line((560,800,640,800),fill=WHITE,width=5);d.line((575,817,625,817),fill=WHITE,width=4);d.line((590,832,610,832),fill=WHITE,width=3)
        tx(d,(348,585),'R',38,AMBER,True,'mm');tx(d,(680,737),'C',38,AMBER,True)
        tx(d,(160,600),'x(t)',35,CYAN,True,'mm');tx(d,(780,600),'y(t)',35,CYAN,True,'mm')
        dot(d,(160,650),CYAN,6);dot(d,(750,650),CYAN,6)
        eq(im,880,r'$g(t)=\frac{1}{T}e^{-t/T}u(t),\quad T=RC$',160)
        center(d,975,'Entrada: escalón de 1 V; vC(0) = 0',34,MUTED)
        P=axes(d,(85,1030,935,1350),(0,5),(-.07,1.15),[0,1,2,3,4,5],[0,1],xlabel='t/T',ylabel='y(t) / V')
        ts=np.linspace(0,5*u,350);path(d,P,zip(ts,rc_step(ts)),CYAN,6)
        eq(im,1380,r'$y(t)=1\,\mathrm{V}\,(1-e^{-t/T})u(t)$',160)
    elif i==8:
        panel(d,(85,540,935,770));eq(im,565,r'$y[n]=\sum_{k=-\infty}^{\infty}x[k]g[n-k]$',170)
        for row,(v,c,lab) in enumerate([([1,2,1],CYAN,'x[n]'),([1,1],AMBER,'g[n]'),([1,3,3,1],PINK,'y[n]')]):
            top=790+195*row;panel(d,(85,top,935,top+182))
            tx(d,(120,top+18),lab,34,c,True)
            yy=top+137;d.line((265,yy,895,yy),fill=GRID,width=3)
            for k in range(4):
                x=310+170*k;z=v[k] if k<len(v) else 0
                d.line((x,yy,x,yy-29*z),fill=c,width=5);dot(d,(x,yy-29*z),c,7)
                tx(d,(x,yy-29*z-31),str(z),25,c,True,'mt');tx(d,(x,yy+11),str(k),24,MUTED,False,'mt')
            tx(d,(900,yy+13),'n',23,MUTED)
        center(d,1390,'Transformada Z: Y(z) = G(z) X(z)',40,CYAN,True)
    return im
if __name__=='__main__':
    out=HERE/'preview';out.mkdir(exist_ok=True)
    for n in range(1,9):frame(n,.85/2.4 if n==4 else 1.).save(out/f'EP036_{n:02}.png')
    frames=[Image.open(out/f'EP036_{n:02}.png').convert('RGB') for n in range(1,9)]
    frames[0].save(out/'EP036_fotogramas_v1.pdf',save_all=True,append_images=frames[1:],resolution=144)
    for k in range(2):
        sheet=Image.new('RGB',(1080,1920),BG)
        for j,im in enumerate(frames[k*4:k*4+4]):sheet.paste(im.resize((540,960),Image.Resampling.LANCZOS),((j%2)*540,(j//2)*960))
        sheet.save(out/f'EP036_v1_vista_{k+1}.jpg',quality=94)
