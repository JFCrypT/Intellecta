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
EPID='EP048'
CATEGORY='CÁLCULO NUMÉRICO'
SCENES=[{'kick': '01 / INTEGRACIÓN', 'title': 'Medir un área con muestras', 'sub': ['Misma curva, distintas aproximaciones.', '¿Cuál se acerca más al valor exacto?'], 'cards': None, 'plot': {'x': [0, 0.5, 1, 1.5, 2], 'y': [0, 0.25, 1, 2.25, 4], 'exact': ([0.0, 0.02, 0.04, 0.06, 0.08, 0.1, 0.12, 0.14, 0.16, 0.18, 0.2, 0.22, 0.24, 0.26, 0.28, 0.3, 0.32, 0.34, 0.36, 0.38, 0.4, 0.42, 0.44, 0.46, 0.48, 0.5, 0.52, 0.54, 0.56, 0.58, 0.6, 0.62, 0.64, 0.66, 0.68, 0.7, 0.72, 0.74, 0.76, 0.78, 0.8, 0.82, 0.84, 0.86, 0.88, 0.9, 0.92, 0.94, 0.96, 0.98, 1.0, 1.02, 1.04, 1.06, 1.08, 1.1, 1.12, 1.14, 1.16, 1.18, 1.2, 1.22, 1.24, 1.26, 1.28, 1.3, 1.32, 1.34, 1.36, 1.38, 1.4, 1.42, 1.44, 1.46, 1.48, 1.5, 1.52, 1.54, 1.56, 1.58, 1.6, 1.62, 1.64, 1.66, 1.68, 1.7, 1.72, 1.74, 1.76, 1.78, 1.8, 1.82, 1.84, 1.86, 1.88, 1.9, 1.92, 1.94, 1.96, 1.98, 2.0], [0.0, 0.0004, 0.0016, 0.0036, 0.0064, 0.010000000000000002, 0.0144, 0.019600000000000003, 0.0256, 0.0324, 0.04000000000000001, 0.0484, 0.0576, 0.06760000000000001, 0.07840000000000001, 0.09, 0.1024, 0.11560000000000002, 0.1296, 0.1444, 0.16000000000000003, 0.17639999999999997, 0.1936, 0.2116, 0.2304, 0.25, 0.27040000000000003, 0.2916, 0.31360000000000005, 0.3364, 0.36, 0.3844, 0.4096, 0.43560000000000004, 0.4624000000000001, 0.48999999999999994, 0.5184, 0.5476, 0.5776, 0.6084, 0.6400000000000001, 0.6723999999999999, 0.7055999999999999, 0.7395999999999999, 0.7744, 0.81, 0.8464, 0.8835999999999999, 0.9216, 0.9603999999999999, 1.0, 1.0404, 1.0816000000000001, 1.1236000000000002, 1.1664, 1.2100000000000002, 1.2544000000000002, 1.2995999999999999, 1.3456, 1.3923999999999999, 1.44, 1.4884, 1.5376, 1.5876000000000001, 1.6384, 1.6900000000000002, 1.7424000000000002, 1.7956000000000003, 1.8496000000000004, 1.9043999999999996, 1.9599999999999997, 2.0164, 2.0736, 2.1315999999999997, 2.1904, 2.25, 2.3104, 2.3716, 2.4336, 2.4964000000000004, 2.5600000000000005, 2.6244000000000005, 2.6895999999999995, 2.7556, 2.8223999999999996, 2.8899999999999997, 2.9583999999999997, 3.0276, 3.0976, 3.1684, 3.24, 3.3124000000000002, 3.3856, 3.4596000000000005, 3.5343999999999998, 3.61, 3.6864, 3.7636, 3.8415999999999997, 3.9204, 4.0]), 'mode': None}, 'formula': 'f(x) = x²  ·  0 ≤ x ≤ 2', 'note': 'Área exacta: 8/3 ≈ 2,667'}, {'kick': '02 / RECTÁNGULOS', 'title': 'Altura del extremo izquierdo', 'sub': ['Aproximamos cada tramo por una constante.', 'La anchura de cada base vale h.'], 'cards': None, 'plot': {'x': [0, 0.5, 1, 1.5, 2], 'y': [0, 0.25, 1, 2.25, 4], 'exact': ([0.0, 0.02, 0.04, 0.06, 0.08, 0.1, 0.12, 0.14, 0.16, 0.18, 0.2, 0.22, 0.24, 0.26, 0.28, 0.3, 0.32, 0.34, 0.36, 0.38, 0.4, 0.42, 0.44, 0.46, 0.48, 0.5, 0.52, 0.54, 0.56, 0.58, 0.6, 0.62, 0.64, 0.66, 0.68, 0.7, 0.72, 0.74, 0.76, 0.78, 0.8, 0.82, 0.84, 0.86, 0.88, 0.9, 0.92, 0.94, 0.96, 0.98, 1.0, 1.02, 1.04, 1.06, 1.08, 1.1, 1.12, 1.14, 1.16, 1.18, 1.2, 1.22, 1.24, 1.26, 1.28, 1.3, 1.32, 1.34, 1.36, 1.38, 1.4, 1.42, 1.44, 1.46, 1.48, 1.5, 1.52, 1.54, 1.56, 1.58, 1.6, 1.62, 1.64, 1.66, 1.68, 1.7, 1.72, 1.74, 1.76, 1.78, 1.8, 1.82, 1.84, 1.86, 1.88, 1.9, 1.92, 1.94, 1.96, 1.98, 2.0], [0.0, 0.0004, 0.0016, 0.0036, 0.0064, 0.010000000000000002, 0.0144, 0.019600000000000003, 0.0256, 0.0324, 0.04000000000000001, 0.0484, 0.0576, 0.06760000000000001, 0.07840000000000001, 0.09, 0.1024, 0.11560000000000002, 0.1296, 0.1444, 0.16000000000000003, 0.17639999999999997, 0.1936, 0.2116, 0.2304, 0.25, 0.27040000000000003, 0.2916, 0.31360000000000005, 0.3364, 0.36, 0.3844, 0.4096, 0.43560000000000004, 0.4624000000000001, 0.48999999999999994, 0.5184, 0.5476, 0.5776, 0.6084, 0.6400000000000001, 0.6723999999999999, 0.7055999999999999, 0.7395999999999999, 0.7744, 0.81, 0.8464, 0.8835999999999999, 0.9216, 0.9603999999999999, 1.0, 1.0404, 1.0816000000000001, 1.1236000000000002, 1.1664, 1.2100000000000002, 1.2544000000000002, 1.2995999999999999, 1.3456, 1.3923999999999999, 1.44, 1.4884, 1.5376, 1.5876000000000001, 1.6384, 1.6900000000000002, 1.7424000000000002, 1.7956000000000003, 1.8496000000000004, 1.9043999999999996, 1.9599999999999997, 2.0164, 2.0736, 2.1315999999999997, 2.1904, 2.25, 2.3104, 2.3716, 2.4336, 2.4964000000000004, 2.5600000000000005, 2.6244000000000005, 2.6895999999999995, 2.7556, 2.8223999999999996, 2.8899999999999997, 2.9583999999999997, 3.0276, 3.0976, 3.1684, 3.24, 3.3124000000000002, 3.3856, 3.4596000000000005, 3.5343999999999998, 3.61, 3.6864, 3.7636, 3.8415999999999997, 3.9204, 4.0]), 'mode': 'rect'}, 'formula': 'Rᵢ = h · f(xᵢ)', 'note': 'h = 0,5 · suma izquierda = 1,750'}, {'kick': '03 / TRAPECIOS', 'title': 'Unir las dos alturas', 'sub': ['Interpolación lineal entre muestras.', 'Promedio de las dos alturas.'], 'cards': None, 'plot': {'x': [0, 0.5, 1, 1.5, 2], 'y': [0, 0.25, 1, 2.25, 4], 'exact': ([0.0, 0.02, 0.04, 0.06, 0.08, 0.1, 0.12, 0.14, 0.16, 0.18, 0.2, 0.22, 0.24, 0.26, 0.28, 0.3, 0.32, 0.34, 0.36, 0.38, 0.4, 0.42, 0.44, 0.46, 0.48, 0.5, 0.52, 0.54, 0.56, 0.58, 0.6, 0.62, 0.64, 0.66, 0.68, 0.7, 0.72, 0.74, 0.76, 0.78, 0.8, 0.82, 0.84, 0.86, 0.88, 0.9, 0.92, 0.94, 0.96, 0.98, 1.0, 1.02, 1.04, 1.06, 1.08, 1.1, 1.12, 1.14, 1.16, 1.18, 1.2, 1.22, 1.24, 1.26, 1.28, 1.3, 1.32, 1.34, 1.36, 1.38, 1.4, 1.42, 1.44, 1.46, 1.48, 1.5, 1.52, 1.54, 1.56, 1.58, 1.6, 1.62, 1.64, 1.66, 1.68, 1.7, 1.72, 1.74, 1.76, 1.78, 1.8, 1.82, 1.84, 1.86, 1.88, 1.9, 1.92, 1.94, 1.96, 1.98, 2.0], [0.0, 0.0004, 0.0016, 0.0036, 0.0064, 0.010000000000000002, 0.0144, 0.019600000000000003, 0.0256, 0.0324, 0.04000000000000001, 0.0484, 0.0576, 0.06760000000000001, 0.07840000000000001, 0.09, 0.1024, 0.11560000000000002, 0.1296, 0.1444, 0.16000000000000003, 0.17639999999999997, 0.1936, 0.2116, 0.2304, 0.25, 0.27040000000000003, 0.2916, 0.31360000000000005, 0.3364, 0.36, 0.3844, 0.4096, 0.43560000000000004, 0.4624000000000001, 0.48999999999999994, 0.5184, 0.5476, 0.5776, 0.6084, 0.6400000000000001, 0.6723999999999999, 0.7055999999999999, 0.7395999999999999, 0.7744, 0.81, 0.8464, 0.8835999999999999, 0.9216, 0.9603999999999999, 1.0, 1.0404, 1.0816000000000001, 1.1236000000000002, 1.1664, 1.2100000000000002, 1.2544000000000002, 1.2995999999999999, 1.3456, 1.3923999999999999, 1.44, 1.4884, 1.5376, 1.5876000000000001, 1.6384, 1.6900000000000002, 1.7424000000000002, 1.7956000000000003, 1.8496000000000004, 1.9043999999999996, 1.9599999999999997, 2.0164, 2.0736, 2.1315999999999997, 2.1904, 2.25, 2.3104, 2.3716, 2.4336, 2.4964000000000004, 2.5600000000000005, 2.6244000000000005, 2.6895999999999995, 2.7556, 2.8223999999999996, 2.8899999999999997, 2.9583999999999997, 3.0276, 3.0976, 3.1684, 3.24, 3.3124000000000002, 3.3856, 3.4596000000000005, 3.5343999999999998, 3.61, 3.6864, 3.7636, 3.8415999999999997, 3.9204, 4.0]), 'mode': 'trap'}, 'formula': 'Tᵢ = h (fᵢ + fᵢ₊₁)/2', 'note': 'h = 0,5 · suma = 2,750'}, {'kick': '04 / MISMA MALLA', 'title': 'Comparar el error absoluto', 'sub': ['Exacto: 2,667.', 'Los resultados dependen de la función.'], 'cards': [('Rectángulos izq. · 1,750', 'Error ≈ 0,917'), ('Rectángulos der. · 3,750', 'Error ≈ 1,083'), ('Trapecios · 2,750', 'Error ≈ 0,0833')], 'plot': None, 'formula': '', 'note': ''}, {'kick': '05 / REFINAMIENTO', 'title': 'Reducir el paso a la mitad', 'sub': ['La precisión suele mejorar al refinar.', 'Para f suave: trapecio de orden 2.'], 'cards': [('h = 0,5', 'Error trapecio = 0,0833'), ('h = 0,25', 'Error trapecio = 0,0208'), ('4 veces menor', 'En este ejemplo, al dividir h por 2.')], 'plot': None, 'formula': '', 'note': ''}, {'kick': '06 / SEÑALES REALES', 'title': 'Una muestra extra en memoria', 'sub': ['Muestras consecutivas ya disponibles.', 'No necesitamos medir un punto intermedio.'], 'cards': [('Sensor → muestra e[k]', 'Guardamos la muestra previa e[k−1].'), ('Rectángulo: h · e[k−1]', 'Multiplicar por h y acumular.'), ('Trapecio: (h/2)(e[k]+e[k−1])', 'Una suma adicional; h/2 se precalcula.')], 'plot': None, 'formula': '', 'note': ''}]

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
        xx,yy=xy(a,b); d.ellipse((xx-8,yy-8,xx+8,yy+8),fill=CYAN)
        if len(x)<=9 or j in (0,len(x)//2,len(x)-1):tx(d,(xx,y1+25),f'{a:g}',23,MUTED,False,'mt')
    a=min(maxx,minx+(maxx-minx)*u); d.line([xy(a,ymin),xy(a,ymax)],fill=WHITE,width=2)
def frame(i,u=1):
    u=float(np.clip(u,0,1));s=SCENES[i-1]
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    im.paste(Image.open(ASSETS/'identidad/Intellecta_Imagen_Perfil.png').convert('RGB').resize((100,100)),(58,100))
    tx(d,(170,120),'INTELLECTA',31,WHITE,True);tx(d,(170,165),CATEGORY,23,MUTED)
    tx(d,(955,147),f'{i:02}/{len(SCENES):02}',28,CYAN,True,'rm');d.line((70,230,960,230),fill=GRID,width=3)
    tx(d,(72,270),s['kick'],30,CYAN,True);txt(d,335,s['title'],54)
    if s.get('diagram'):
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
