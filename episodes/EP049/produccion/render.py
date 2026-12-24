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
EPID='EP049'
CATEGORY='CÁLCULO NUMÉRICO'
SCENES=[{'kick': '01 / SIMPSON 1/3', 'title': 'Curvar la aproximación', 'sub': ['Trapecios unen muestras con rectas.', 'Simpson usa arcos parabólicos.'], 'cards': None, 'plot': {'x': [0, 0.5, 1, 1.5, 2], 'y': [0, 0.0625, 1, 5.0625, 16], 'exact': ([0.0, 0.02, 0.04, 0.06, 0.08, 0.1, 0.12, 0.14, 0.16, 0.18, 0.2, 0.22, 0.24, 0.26, 0.28, 0.3, 0.32, 0.34, 0.36, 0.38, 0.4, 0.42, 0.44, 0.46, 0.48, 0.5, 0.52, 0.54, 0.56, 0.58, 0.6, 0.62, 0.64, 0.66, 0.68, 0.7, 0.72, 0.74, 0.76, 0.78, 0.8, 0.82, 0.84, 0.86, 0.88, 0.9, 0.92, 0.94, 0.96, 0.98, 1.0, 1.02, 1.04, 1.06, 1.08, 1.1, 1.12, 1.14, 1.16, 1.18, 1.2, 1.22, 1.24, 1.26, 1.28, 1.3, 1.32, 1.34, 1.36, 1.38, 1.4, 1.42, 1.44, 1.46, 1.48, 1.5, 1.52, 1.54, 1.56, 1.58, 1.6, 1.62, 1.64, 1.66, 1.68, 1.7, 1.72, 1.74, 1.76, 1.78, 1.8, 1.82, 1.84, 1.86, 1.88, 1.9, 1.92, 1.94, 1.96, 1.98, 2.0], [0.0, 1.6e-07, 2.56e-06, 1.2959999999999998e-05, 4.096e-05, 0.00010000000000000002, 0.00020735999999999997, 0.00038416000000000014, 0.00065536, 0.0010497599999999998, 0.0016000000000000003, 0.00234256, 0.0033177599999999995, 0.004569760000000001, 0.006146560000000002, 0.0081, 0.01048576, 0.013363360000000005, 0.016796159999999997, 0.02085136, 0.025600000000000005, 0.031116959999999996, 0.03748096, 0.044774560000000005, 0.05308415999999999, 0.0625, 0.07311616000000001, 0.08503056000000002, 0.09834496000000004, 0.11316495999999997, 0.1296, 0.14776335999999998, 0.16777216, 0.18974736000000003, 0.21381376000000007, 0.24009999999999995, 0.26873855999999996, 0.29986576, 0.33362176, 0.3701505600000001, 0.4096000000000001, 0.4521217599999999, 0.49787135999999993, 0.54700816, 0.59969536, 0.6561, 0.7163929600000001, 0.7807489599999998, 0.8493465599999999, 0.9223681599999999, 1.0, 1.08243216, 1.1698585600000002, 1.2624769600000003, 1.3604889600000003, 1.4641000000000004, 1.5735193600000006, 1.6889601599999995, 1.8106393599999995, 1.9387777599999996, 2.0736, 2.2153345599999996, 2.3642137599999997, 2.5204737600000002, 2.68435456, 2.8561000000000005, 3.0359577600000005, 3.224179360000001, 3.421020160000001, 3.626739359999999, 3.8415999999999992, 4.0658689599999995, 4.299816959999999, 4.543718559999999, 4.79785216, 5.0625, 5.33794816, 5.62448656, 5.922408960000001, 6.232012960000001, 6.553600000000001, 6.887475360000002, 7.233948159999998, 7.593331359999999, 7.965941759999999, 8.352099999999998, 8.75213056, 9.16636176, 9.59512576, 10.03875856, 10.4976, 10.971993760000002, 11.462287360000001, 11.968832160000003, 12.491983359999997, 13.032099999999998, 13.589544959999998, 14.164684959999999, 14.757890559999998, 15.36953616, 16.0]), 'mode': 'trap'}, 'formula': 'f(x) = x⁴  ·  0 ≤ x ≤ 2', 'note': 'Área exacta: 6,4'}, {'kick': '02 / INTERPOLACIÓN', 'title': 'Tres puntos por parábola', 'sub': ['Dos intervalos de igual longitud.', 'Se interpola una función cuadrática.'], 'cards': None, 'plot': {'x': [0, 0.5, 1, 1.5, 2], 'y': [0, 0.0625, 1, 5.0625, 16], 'exact': ([0.0, 0.02, 0.04, 0.06, 0.08, 0.1, 0.12, 0.14, 0.16, 0.18, 0.2, 0.22, 0.24, 0.26, 0.28, 0.3, 0.32, 0.34, 0.36, 0.38, 0.4, 0.42, 0.44, 0.46, 0.48, 0.5, 0.52, 0.54, 0.56, 0.58, 0.6, 0.62, 0.64, 0.66, 0.68, 0.7, 0.72, 0.74, 0.76, 0.78, 0.8, 0.82, 0.84, 0.86, 0.88, 0.9, 0.92, 0.94, 0.96, 0.98, 1.0, 1.02, 1.04, 1.06, 1.08, 1.1, 1.12, 1.14, 1.16, 1.18, 1.2, 1.22, 1.24, 1.26, 1.28, 1.3, 1.32, 1.34, 1.36, 1.38, 1.4, 1.42, 1.44, 1.46, 1.48, 1.5, 1.52, 1.54, 1.56, 1.58, 1.6, 1.62, 1.64, 1.66, 1.68, 1.7, 1.72, 1.74, 1.76, 1.78, 1.8, 1.82, 1.84, 1.86, 1.88, 1.9, 1.92, 1.94, 1.96, 1.98, 2.0], [0.0, 1.6e-07, 2.56e-06, 1.2959999999999998e-05, 4.096e-05, 0.00010000000000000002, 0.00020735999999999997, 0.00038416000000000014, 0.00065536, 0.0010497599999999998, 0.0016000000000000003, 0.00234256, 0.0033177599999999995, 0.004569760000000001, 0.006146560000000002, 0.0081, 0.01048576, 0.013363360000000005, 0.016796159999999997, 0.02085136, 0.025600000000000005, 0.031116959999999996, 0.03748096, 0.044774560000000005, 0.05308415999999999, 0.0625, 0.07311616000000001, 0.08503056000000002, 0.09834496000000004, 0.11316495999999997, 0.1296, 0.14776335999999998, 0.16777216, 0.18974736000000003, 0.21381376000000007, 0.24009999999999995, 0.26873855999999996, 0.29986576, 0.33362176, 0.3701505600000001, 0.4096000000000001, 0.4521217599999999, 0.49787135999999993, 0.54700816, 0.59969536, 0.6561, 0.7163929600000001, 0.7807489599999998, 0.8493465599999999, 0.9223681599999999, 1.0, 1.08243216, 1.1698585600000002, 1.2624769600000003, 1.3604889600000003, 1.4641000000000004, 1.5735193600000006, 1.6889601599999995, 1.8106393599999995, 1.9387777599999996, 2.0736, 2.2153345599999996, 2.3642137599999997, 2.5204737600000002, 2.68435456, 2.8561000000000005, 3.0359577600000005, 3.224179360000001, 3.421020160000001, 3.626739359999999, 3.8415999999999992, 4.0658689599999995, 4.299816959999999, 4.543718559999999, 4.79785216, 5.0625, 5.33794816, 5.62448656, 5.922408960000001, 6.232012960000001, 6.553600000000001, 6.887475360000002, 7.233948159999998, 7.593331359999999, 7.965941759999999, 8.352099999999998, 8.75213056, 9.16636176, 9.59512576, 10.03875856, 10.4976, 10.971993760000002, 11.462287360000001, 11.968832160000003, 12.491983359999997, 13.032099999999998, 13.589544959999998, 14.164684959999999, 14.757890559999998, 15.36953616, 16.0]), 'mode': None, 'other': ([0.0, 0.02, 0.04, 0.06, 0.08, 0.1, 0.12, 0.14, 0.16, 0.18, 0.2, 0.22, 0.24, 0.26, 0.28, 0.3, 0.32, 0.34, 0.36, 0.38, 0.4, 0.42, 0.44, 0.46, 0.48, 0.5, 0.52, 0.54, 0.56, 0.58, 0.6, 0.62, 0.64, 0.66, 0.68, 0.7, 0.72, 0.74, 0.76, 0.78, 0.8, 0.82, 0.84, 0.86, 0.88, 0.9, 0.92, 0.94, 0.96, 0.98, 1.0, 1.02, 1.04, 1.06, 1.08, 1.1, 1.12, 1.14, 1.16, 1.18, 1.2, 1.22, 1.24, 1.26, 1.28, 1.3, 1.32, 1.34, 1.36, 1.38, 1.4, 1.42, 1.44, 1.46, 1.48, 1.5, 1.52, 1.54, 1.56, 1.58, 1.6, 1.62, 1.64, 1.66, 1.68, 1.7, 1.72, 1.74, 1.76, 1.78, 1.8, 1.82, 1.84, 1.86, 1.88, 1.9, 1.92, 1.94, 1.96, 1.98, 2.0], [2.249616310588573e-17, -0.01429999999999997, -0.027199999999999967, -0.038699999999999964, -0.04879999999999996, -0.057499999999999954, -0.06479999999999994, -0.07069999999999994, -0.07519999999999995, -0.07829999999999995, -0.07999999999999995, -0.08029999999999995, -0.07919999999999996, -0.07669999999999996, -0.07279999999999996, -0.06749999999999996, -0.0608, -0.05269999999999999, -0.043200000000000016, -0.03230000000000001, -0.019999999999999997, -0.0063000000000000295, 0.008799999999999933, 0.02529999999999994, 0.0431999999999999, 0.06249999999999991, 0.08319999999999993, 0.10529999999999995, 0.12879999999999991, 0.15369999999999975, 0.17999999999999985, 0.2076999999999998, 0.23679999999999973, 0.2672999999999998, 0.29919999999999974, 0.33249999999999963, 0.3671999999999996, 0.4032999999999997, 0.44079999999999964, 0.47969999999999957, 0.5199999999999997, 0.5616999999999994, 0.6047999999999994, 0.6492999999999994, 0.6951999999999994, 0.7424999999999995, 0.7911999999999995, 0.8412999999999993, 0.8927999999999991, 0.9456999999999993, 0.9999999999999992, 1.0305000000000266, 1.0720000000000258, 1.1245000000000243, 1.188000000000022, 1.2625000000000224, 1.3480000000000203, 1.4445000000000192, 1.5520000000000174, 1.6705000000000165, 1.800000000000015, 1.9405000000000143, 2.092000000000013, 2.2545000000000126, 2.4280000000000097, 2.6125000000000043, 2.8080000000000034, 3.0145000000000017, 3.2319999999999993, 3.460499999999996, 3.699999999999994, 3.950499999999991, 4.211999999999989, 4.484499999999988, 4.7679999999999865, 5.062499999999984, 5.367999999999983, 5.6844999999999795, 6.011999999999977, 6.35049999999997, 6.699999999999967, 7.060499999999966, 7.431999999999958, 7.814499999999955, 8.207999999999952, 8.612499999999951, 9.027999999999947, 9.454499999999944, 9.891999999999943, 10.340499999999938, 10.799999999999937, 11.270499999999933, 11.75199999999993, 12.24449999999992, 12.74799999999991, 13.262499999999907, 13.787999999999904, 14.324499999999901, 14.871999999999897, 15.430499999999894, 15.99999999999989])}, 'formula': 'Ámbar: función · Verde: parábola', 'note': 'Cada par de intervalos tiene su parábola.'}, {'kick': '03 / FÓRMULA SIMPLE', 'title': 'Pesos 1 · 4 · 1', 'sub': ['El centro recibe peso cuatro.', 'h es la distancia entre muestras.'], 'cards': [('Extremo izquierdo', 'f₀'), ('Punto medio', '4 f₁'), ('Extremo derecho · f₂', 'S = h/3 · (f₀ + 4f₁ + f₂)')], 'plot': None, 'formula': '', 'note': ''}, {'kick': '04 / COMPUESTA', 'title': 'Construir pares de intervalos', 'sub': ['n debe ser par y las muestras equidistantes.', 'Los pesos interiores alternan 4 y 2.'], 'cards': [('h = (b − a)/n', 'Ejemplo: n = 4 · h = 0,5'), ('S = h/3 · suma ponderada', 'f₀ + 4f₁ + 2f₂ + 4f₃ + f₄'), ('Resultados', 'T = 7,0625   ·   S = 6,4167')], 'plot': None, 'formula': '', 'note': ''}, {'kick': '05 / EXACTITUD', 'title': 'Error y refinamiento', 'sub': ['Simpson es exacto hasta grado 3.', 'Para f suave, error compuesto de orden 4.'], 'cards': [('Exacto · 6,4000', 'Integral de x⁴ entre 0 y 2.'), ('Trapecios · 7,0625', 'Error 0,6625'), ('Simpson · 6,4167', 'Error 0,0167')], 'plot': None, 'formula': '', 'note': ''}, {'kick': '06 / ELECCIÓN', 'title': '¿Qué método conviene?', 'sub': ['No hay garantía para señales ruidosas.', 'Considerar muestreo, suavidad y costo.'], 'cards': [('Trapecios', 'Procesa cada nuevo intervalo.'), ('Simpson', 'Necesita pares de intervalos.'), ('Misma malla', 'Ambos reutilizan muestras disponibles.')], 'plot': None, 'formula': '', 'note': ''}]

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
