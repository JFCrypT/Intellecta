"""EP012 deterministic original diagrams, 1080×1920, no media input beyond logo."""
from pathlib import Path
import os,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
from io import BytesIO
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
from model import multiples,affine_mod,np_mod,a_p
W,H=1080,1920
BG='#071c29';PANEL='#0b2b3c';GRID='#214656';WHITE='#f5f2e9';MUTED='#b5c7d0';CYAN='#0ed6c2';AMBER='#ffc66a';PINK='#ff829b';LILAC='#c29aff';GREEN='#85de91';BLUE='#72bbff'
HERE=Path(__file__).resolve().parent
ASSETS=next((p/'assets' for p in (HERE,*HERE.parents) if (p/'assets'/'identidad'/'Intellecta_Imagen_Perfil.png').exists()),HERE/'assets')
@lru_cache(None)
def font(n,b=False):
    root=Path(os.environ.get('INTELLECTA_FONT_DIR',str(ASSETS/'fonts')))
    files=('Inter-Bold.ttf','Inter_700Bold.ttf','Inter-Bold.otf') if b else ('Inter-Regular.ttf','Inter_400Regular.ttf','Inter-Regular.otf')
    p=next((r/f for r in (root,Path('/usr/share/fonts/truetype/artifacts/inter')) for f in files if (r/f).is_file()),None)
    if p is None:raise FileNotFoundError('Inter')
    return ImageFont.truetype(str(p),n)
def tx(d,xy,s,n=38,c=WHITE,b=False,anchor=None):
    d.text(xy,str(s),font=font(n,b),fill=c,anchor=anchor)
def center(d,y,s,n=42,c=WHITE,b=False):tx(d,(510,y),s,n,c,b,'mt')
def lines(d,y,ls,n=38,c=WHITE,b=False,gap=10):
    for s in ls:center(d,y,s,n,c,b);y+=n+gap
def panel(d,box,outline=GRID):d.rounded_rectangle(box,30,fill=PANEL,outline=outline,width=3)
@lru_cache(None)
def equation(s,maxw,n,dpi):
    buf=BytesIO();math_to_image(s,buf,dpi=dpi,format='png',color='black',prop=FontProperties(size=n))
    a=np.asarray(Image.open(buf).convert('RGB'));rgba=np.zeros((*a.shape[:2],4),np.uint8);rgba[:,:,:3]=(245,242,233);rgba[:,:,3]=255-a[:,:,0]
    b=Image.fromarray(rgba,'RGBA')
    if b.width>maxw:b=b.resize((maxw,round(b.height*maxw/b.width)),Image.Resampling.LANCZOS)
    return b
def eq(im,y,s,maxw=810,n=29,dpi=155):
    b=equation(s,maxw,n,dpi);im.paste(b,(510-b.width//2,y),b)
def arrow(d,a,b,c=CYAN,w=5):
    d.line((a,b),fill=c,width=w);th=math.atan2(b[1]-a[1],b[0]-a[0]);s=18
    d.polygon([b,(b[0]-s*math.cos(th-.45),b[1]-s*math.sin(th-.45)),(b[0]-s*math.cos(th+.45),b[1]-s*math.sin(th+.45))],fill=c)
SCENES=[
 ('01 / BIRCH–SWINNERTON-DYER',['¿Finitas o infinitas','soluciones racionales?'],['Dos ecuaciones, una pregunta:','¿cómo conocer su rango?']),
 ('02 / RANGO CERO',['La primera curva'],['Tres puntos afines y el infinito.','Cuatro puntos racionales.']),
 ('03 / RANGO UNO',['Un punto genera','infinitos otros'],['El rango cuenta generadores','independientes de orden infinito.']),
 ('04 / CONTEOS MODULARES',['¿Qué tienen que ver','los números primos?'],['Los conteos construyen factores','de una función L.']),
 ('05 / LA CONJETURA',['Una igualdad','extraordinaria'],['Rango = orden de anulación','en s = 1.']),
 ('06 / RESULTADO DE 2026',['Una propuesta','verificada en Lean'],['Verificación formal independiente','del enunciado de igualdad.']),
 ('07 / ALCANCE Y ESTADO',['¿Está resuelto','el problema?'],['La comprensión humana y el','reconocimiento siguen su proceso.'])
]
@lru_cache(None)
def base_cached(i):
    kick,title,sub=SCENES[i-1];im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    logo=Image.open(ASSETS/'identidad'/'Intellecta_Imagen_Perfil.png').convert('RGB')
    im.paste(logo.resize((100,100)),(58,100));tx(d,(170,121),'INTELLECTA',31,WHITE,True)
    tx(d,(170,165),'MATEMÁTICAS / TEORÍA DE NÚMEROS',22,MUTED)
    tx(d,(956,147),f'{i:02}/07',28,CYAN,True,'rm');d.line((70,230,960,230),fill=GRID,width=3)
    tx(d,(72,270),kick,30,CYAN,True);lines(d,335,title,61,WHITE,True,2)
    d.rounded_rectangle((70,1508,950,1705),27,fill='#061623',outline=GRID,width=2)
    lines(d,1545,sub,42,WHITE,False,11);center(d,1760,'CONOCIMIENTO EN MOVIMIENTO',24,MUTED,True)
    return im
def curve(d,box,a3,points,col,u,mini=False):
    # Parametrización por x; dibujar solamente segmentos reales conectados.
    l,t,r,b=box;xmin,xmax=-1.65,2.65;ymin,ymax=-3.55,3.0
    def xy(x,y):return l+(x-xmin)*(r-l)/(xmax-xmin),b-(y-ymin)*(b-t)/(ymax-ymin)
    for x in range(-1,3):
        X,_=xy(x,0);d.line((X,t,X,b),fill=GRID,width=2)
        if not mini:tx(d,(X,b+13),x,24,MUTED,False,'mt')
    for y in (-3,-2,-1,0,1,2,3):
        _,Y=xy(0,y);d.line((l,Y,r,Y),fill=GRID,width=2)
        if not mini:tx(d,(l-10,Y),y,22,MUTED,False,'rm')
    X,Y=xy(0,0);d.line((l,Y,r,Y),fill=MUTED,width=2);d.line((X,t,X,b),fill=MUTED,width=2)
    n=800;xs=np.linspace(xmin,xmax,n)
    for sign in (-1,1):
        segment=[]
        for x in xs:
            delta=a3*a3+4*(x*x*x-x)
            y=(-a3+sign*math.sqrt(max(delta,0)))/2
            if delta>=0 and ymin<=y<=ymax:
                segment.append(xy(x,y))
            else:
                if len(segment)>1:d.line(segment,fill=col,width=4)
                segment=[]
        if len(segment)>1:d.line(segment,fill=col,width=4)
    for j,p in enumerate(points):
        if j>=max(1,math.ceil(len(points)*u)):break
        x,y=map(float,p)
        if xmin<=x<=xmax and ymin<=y<=ymax:
            X,Y=xy(x,y);s=9 if mini else 13
            d.ellipse((X-s,Y-s,X+s,Y+s),fill=WHITE,outline=col,width=3)
    if not mini:tx(d,(r-3,b+24),'x',26,MUTED,True,'rt');tx(d,(l+5,t-27),'y',26,MUTED,True,'lm')
    return xy
def local_plot(d,box,order,col,u):
    l,t,r,b=box
    x0=(l+r)/2;y0=(t+b)/2
    d.line((l,y0,r,y0),fill=MUTED,width=2);d.line((x0,t,x0,b),fill=GRID,width=2)
    tx(d,(x0,b+9),'1',24,MUTED,False,'mt');tx(d,(r-5,b+8),'s',24,MUTED,True,'rt')
    tx(d,(l+3,t-5),'L',24,MUTED,True,'lm')
    pts=[]
    for j in range(100):
        x=-1+2*j/99;y=.46 if order==0 else .7*x
        pts.append((x0+x*(r-l)/2,y0-y*(b-t)/2))
    d.line(pts[:max(2,int(100*u))],fill=col,width=6)
    dot=(x0,y0-(.46 if order==0 else 0)*(b-t)/2)
    d.ellipse((dot[0]-8,dot[1]-8,dot[0]+8,dot[1]+8),fill=WHITE,outline=col,width=2)
def frame(i,u=1.):
    u=max(0,min(1,u));im=base_cached(i).copy();d=ImageDraw.Draw(im)
    if i==1:
        for y,k,c,lab,points in [(570,0,CYAN,'E₀: y² = x³ − x',[(-1,0),(0,0),(1,0)]),(1035,1,AMBER,'E₁: y² + y = x³ − x',multiples(5))]:
            panel(d,(85,y,935,y+395));center(d,y+22,lab,37,c,True)
            curve(d,(145,y+92,875,y+360),k,points,c,u,True)
        center(d,1460,'Gráficas reales; puntos racionales destacados.',27,MUTED)
    elif i==2:
        center(d,470,'E₀: y² = x³ − x',45,CYAN,True)
        panel(d,(85,560,935,1130));curve(d,(150,630,885,1055),0,[(-1,0),(0,0),(1,0)],CYAN,u)
        center(d,1164,'(−1, 0), (0, 0), (1, 0)',40,WHITE,True)
        center(d,1232,'+ O (punto del infinito)',34,MUTED)
        panel(d,(85,1315,935,1450),CYAN);center(d,1347,'RANGO 0  /  4 puntos en total',43,CYAN,True)
    elif i==3:
        center(d,547,'E₁: y² + y = x³ − x',40,AMBER,True)
        panel(d,(85,600,935,1110));curve(d,(150,665,885,1035),1,multiples(5),AMBER,u)
        for j,(label,pt) in enumerate([('P',(0,0)),('2P',(1,0)),('3P',(-1,-1)),('4P',(2,-3))]):
            x=115+(j%2)*420;y=1145+(j//2)*65
            tx(d,(x,y),label,32,AMBER,True);tx(d,(x+92,y),f'({pt[0]}, {pt[1]})',32,WHITE)
        panel(d,(85,1310,935,1455),AMBER);center(d,1342,'RANGO 1  /  infinitos puntos',43,AMBER,True)
        center(d,1410,'Ejemplo: P tiene orden infinito (LMFDB).',26,MUTED)
    elif i==4:
        center(d,545,'E₁: p = 7',43,CYAN,True)
        panel(d,(85,600,935,1070))
        pts=affine_mod(7,1);active=set(pts[:max(1,math.ceil(u*len(pts)))])
        for x in range(7):
            for y in range(7):
                X=210+x*81;Y=1000-y*53
                d.ellipse((X-10,Y-10,X+10,Y+10),fill=CYAN if (x,y) in active else GRID)
        for k in range(7):
            tx(d,(210+k*81,1030),k,25,MUTED,False,'mt');tx(d,(180,1000-k*53),k,24,MUTED,False,'rm')
        tx(d,(830,1005),'x',26,MUTED,True);tx(d,(150,630),'y',26,MUTED,True)
        center(d,1090,'8 afines + O = 9 puntos',37,CYAN,True)
        eq(im,1170,r'$a_p=p+1-N_p$',dpi=150)
        center(d,1250,'p = 7:  a₇ = 7 + 1 − 9 = −1',35,WHITE,True)
        eq(im,1330,r'$(1-a_p p^{-s}+p^{1-2s})^{-1}$',dpi=137)
        center(d,1435,'Factor local para un primo de buena reducción.',27,MUTED)
    elif i==5:
        eq(im,518,r'$\mathrm{rank}\,E(\mathbb{Q})=\mathrm{ord}_{s=1}L(E,s)$',maxw=855,dpi=165)
        for y,r,c,label in [(670,0,CYAN,'E₀ · orden 0'),(1050,1,AMBER,'E₁ · orden 1')]:
            panel(d,(85,y,935,y+325));tx(d,(125,y+22),label,37,c,True)
            local_plot(d,(165,y+84,865,y+260),r,c,u)
            tx(d,(886,y+285),'Esquema local',25,MUTED,False,'rt')
        center(d,1430,'E₀ no se anula; E₁ tiene un cero simple.',32,WHITE,True)
    elif i==6:
        panel(d,(85,555,935,820),CYAN);center(d,587,'19 DIC 2026',34,CYAN,True)
        center(d,656,'OpenAI publica la propuesta',43,WHITE,True)
        center(d,725,'Igualdad de rangos sobre los racionales',32,MUTED)
        arrow(d,(510,835),(510,896),CYAN,5)
        panel(d,(85,920,935,1270),AMBER);center(d,953,'20 DIC 2026',34,AMBER,True)
        center(d,1006,'Andrew Sutherland (MIT)',39,WHITE,True)
        center(d,1066,'Lean: 8 de 8 controles',43,AMBER,True)
        for j in range(8):
            x=175+j*94;d.rounded_rectangle((x,1145,x+58,1203),10,fill=GREEN if j<max(1,int(8*u)) else GRID)
            tx(d,(x+29,1174),'✓',29,BG,True,'mm')
        lines(d,1300,['Comprobaciones del enunciado BSD.','No es revisión humana completa.'],35,MUTED,False,12)
    elif i==7:
        panel(d,(85,555,935,850),CYAN)
        center(d,590,'IGUALDAD DE RANGOS',34,CYAN,True)
        eq(im,665,r'$r_{\mathrm{alg}}=r_{\mathrm{an}}$',dpi=160)
        center(d,782,'Propuesta + verificación formal',31,WHITE)
        panel(d,(85,905,935,1145),AMBER);center(d,937,'FÓRMULA REFINADA',35,AMBER,True)
        lines(d,1017,['Coeficiente principal:','sin determinar en general'],35,WHITE,True,10)
        panel(d,(85,1205,935,1430),CYAN if u>.5 else GRID)
        center(d,1240,'CLAY · 23 DIC 2026',34,CYAN,True);center(d,1305,'Problema activo',48,WHITE,True)
        center(d,1376,'Reconocimiento aún no concluido.',30,MUTED)
    return im
if __name__=='__main__':
    import sys
    path=Path(sys.argv[1]) if len(sys.argv)>1 else HERE/'frames';path.mkdir(exist_ok=True,parents=True)
    for i in range(1,8):frame(i,1).save(path/f'EP012_{i:02}.png')
