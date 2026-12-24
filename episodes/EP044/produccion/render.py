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
EPID='EP044'
CATEGORY='ELECTRÓNICA ANALÓGICA'
SCENES=[{'kick': '01 / BJT', 'title': 'Amplificar una señal pequeña', 'sub': ['Un transistor usa energía de la fuente.', 'La entrada controla la corriente.'], 'cards': [('Entrada: 2 mV pico', 'Señal pequeña sobre la polarización.'), ('NPN en emisor común', 'RC = 5 kΩ · VCC = 10 V'), ('Salida: ≈ 0,39 V pico', 'Amplificación de tensión e inversión.')], 'plot': None, 'formula': '', 'note': ''}, {'kick': '02 / CIRCUITO', 'title': 'El colector entrega la salida', 'sub': ['Emisor a GND; polarización ideal.', 'Fuente de base ajusta ICQ a 1 mA.'], 'cards': None, 'plot': None, 'formula': 'vC = VCC − iC RC', 'note': 'Modelo didáctico; salida sin carga.', 'diagram': 'bjt'}, {'kick': '03 / PUNTO Q', 'title': 'Dejar margen para variar', 'sub': ['En reposo, iC = 1 mA.', 'La tensión del colector es 5 V.'], 'cards': [('VCC = 10 V', 'Límite superior al corte.'), ('VCQ = 10 − 0,001·5000 = 5 V', 'Punto Q dentro de región activa.'), ('VCE(sat) ≈ 0,2 V', 'Límite inferior orientativo.')], 'plot': None, 'formula': '', 'note': ''}, {'kick': '04 / SEÑAL', 'title': 'La salida se invierte', 'sub': ['Al subir vbe, aumenta iC.', 'La caída en RC crece y vC baja.'], 'cards': None, 'plot': None, 'formula': 'Pequeña señal: ΔvC ≈ −gm RC Δvbe', 'note': '', 'dual': [{'x': [0.0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.1, 0.11, 0.12, 0.13, 0.14, 0.15, 0.16, 0.17, 0.18, 0.19, 0.2, 0.21, 0.22, 0.23, 0.24, 0.25, 0.26, 0.27, 0.28, 0.29, 0.3, 0.31, 0.32, 0.33, 0.34, 0.35, 0.36, 0.37, 0.38, 0.39, 0.4, 0.41, 0.42, 0.43, 0.44, 0.45, 0.46, 0.47, 0.48, 0.49, 0.5, 0.51, 0.52, 0.53, 0.54, 0.55, 0.56, 0.57, 0.58, 0.59, 0.6, 0.61, 0.62, 0.63, 0.64, 0.65, 0.66, 0.67, 0.68, 0.69, 0.7, 0.71, 0.72, 0.73, 0.74, 0.75, 0.76, 0.77, 0.78, 0.79, 0.8, 0.81, 0.82, 0.83, 0.84, 0.85, 0.86, 0.87, 0.88, 0.89, 0.9, 0.91, 0.92, 0.93, 0.94, 0.95, 0.96, 0.97, 0.98, 0.99, 1.0], 'y': [0.0, 0.12558103905862675, 0.2506664671286085, 0.3747626291714492, 0.4973797743297096, 0.6180339887498948, 0.7362491053693558, 0.8515585831301454, 0.9635073482034306, 1.0716535899579933, 1.1755705045849463, 1.2748479794973793, 1.3690942118573772, 1.457937254842823, 1.5410264855515785, 1.618033988749895, 1.6886558510040302, 1.7526133600877274, 1.8096541049320392, 1.8595529717765027, 1.902113032590307, 1.9371663222572622, 1.9645745014573772, 1.9842294026289558, 1.9960534568565431, 2.0, 1.9960534568565431, 1.9842294026289555, 1.9645745014573772, 1.9371663222572624, 1.9021130325903073, 1.8595529717765027, 1.809654104932039, 1.752613360087727, 1.68865585100403, 1.618033988749895, 1.5410264855515785, 1.4579372548428229, 1.3690942118573777, 1.2748479794973797, 1.1755705045849465, 1.071653589957994, 0.9635073482034312, 0.8515585831301458, 0.7362491053693563, 0.618033988749895, 0.49737977432970965, 0.37476262917145003, 0.25066646712860907, 0.12558103905862716, 2.4492935982947064e-16, -0.1255810390586267, -0.25066646712860857, -0.37476262917144954, -0.49737977432971003, -0.6180339887498955, -0.7362491053693566, -0.8515585831301445, -0.96350734820343, -1.0716535899579929, -1.175570504584946, -1.2748479794973793, -1.3690942118573775, -1.4579372548428227, -1.5410264855515787, -1.6180339887498947, -1.6886558510040306, -1.7526133600877272, -1.8096541049320396, -1.8595529717765023, -1.902113032590307, -1.937166322257262, -1.9645745014573774, -1.9842294026289555, -1.9960534568565431, -2.0, -1.9960534568565431, -1.9842294026289558, -1.9645745014573774, -1.9371663222572622, -1.9021130325903073, -1.8595529717765025, -1.8096541049320398, -1.7526133600877276, -1.688655851004031, -1.6180339887498951, -1.5410264855515792, -1.457937254842823, -1.369094211857378, -1.2748479794973793, -1.1755705045849467, -1.0716535899579926, -0.9635073482034306, -0.8515585831301444, -0.7362491053693574, -0.6180339887498952, -0.4973797743297107, -0.37476262917144937, -0.2506664671286093, -0.12558103905862653, -4.898587196589413e-16], 'lab': 'Δvbe [mV]', 'name': 't/T'}, {'x': [0.0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.1, 0.11, 0.12, 0.13, 0.14, 0.15, 0.16, 0.17, 0.18, 0.19, 0.2, 0.21, 0.22, 0.23, 0.24, 0.25, 0.26, 0.27, 0.28, 0.29, 0.3, 0.31, 0.32, 0.33, 0.34, 0.35, 0.36, 0.37, 0.38, 0.39, 0.4, 0.41, 0.42, 0.43, 0.44, 0.45, 0.46, 0.47, 0.48, 0.49, 0.5, 0.51, 0.52, 0.53, 0.54, 0.55, 0.56, 0.57, 0.58, 0.59, 0.6, 0.61, 0.62, 0.63, 0.64, 0.65, 0.66, 0.67, 0.68, 0.69, 0.7, 0.71, 0.72, 0.73, 0.74, 0.75, 0.76, 0.77, 0.78, 0.79, 0.8, 0.81, 0.82, 0.83, 0.84, 0.85, 0.86, 0.87, 0.88, 0.89, 0.9, 0.91, 0.92, 0.93, 0.94, 0.95, 0.96, 0.97, 0.98, 0.99, 1.0], 'y': [-0.0, -0.02434943408055168, -0.04872064926054853, -0.07301593457947675, -0.09713649005247071, -0.1209828522171208, -0.14445534464798016, -0.16745455109167695, -0.18988180839742408, -0.2116397159543293, -0.23263265790785526, -0.2527673340232084, -0.27195329470303564, -0.29010347536008396, -0.3071347251012424, -0.3229683245055548, -0.3375304871820273, -0.35075283977875404, -0.3625728751865642, -0.37293437384011696, -0.3817877882667886, -0.38909058636696914, -0.3948075493242109, -0.398911020533953, -0.40138110249739567, -0.40220579924263755, -0.40138110249739567, -0.398911020533953, -0.3948075493242109, -0.38909058636696914, -0.3817877882667886, -0.37293437384011696, -0.3625728751865642, -0.35075283977875293, -0.3375304871820273, -0.3229683245055548, -0.3071347251012424, -0.29010347536008396, -0.27195329470303564, -0.2527673340232084, -0.23263265790785526, -0.2116397159543293, -0.18988180839742408, -0.16745455109167695, -0.14445534464798127, -0.1209828522171208, -0.09713649005247071, -0.07301593457947675, -0.04872064926054853, -0.02434943408055168, -0.0, 0.02423142976022641, 0.048250490218432196, 0.07196501599943173, 0.09528535310172837, 0.11812464101958631, 0.14039906556703285, 0.16202808310747496, 0.18293461721053783, 0.20304522903457745, 0.2222902629676171, 0.24060396925063177, 0.2579246054553247, 0.27419451879467927, 0.2893602113100524, 0.30337239000530314, 0.31618600398873653, 0.3277602706400251, 0.3380586927445256, 0.3470490684344385, 0.35470349564799886, 0.36099837266724555, 0.3659143961249067, 0.3694365576842762, 0.3715541403955114, 0.3722607155201535, 0.3715541403955114, 0.3694365576842762, 0.3659143961249067, 0.36099837266724555, 0.35470349564799886, 0.3470490684344385, 0.3380586927445256, 0.3277602706400251, 0.31618600398873653, 0.30337239000530314, 0.2893602113100524, 0.27419451879467927, 0.2579246054553247, 0.24060396925063177, 0.2222902629676171, 0.20304522903457745, 0.18293461721053839, 0.16202808310747496, 0.14039906556703285, 0.11812464101958575, 0.09528535310172837, 0.07196501599943173, 0.048250490218432196, 0.02423142976022641, -0.0], 'lab': 'ΔvC [V]', 'name': 't/T'}]}, {'kick': '05 / GANANCIA', 'title': 'Una pendiente alrededor de Q', 'sub': ['gm = ICQ/VT, con VT≈25,85 mV.', 'Válido para variaciones pequeñas.'], 'cards': [('gm ≈ 38,7 mS', 'ICQ = 1 mA, temperatura cercana a 300 K.'), ('Av ≈ −193 V/V', 'Sin efecto Early ni carga externa.'), ('2 mV → ≈ 0,387 V', 'Magnitud de pico; signo negativo = inversión.')], 'plot': None, 'formula': '', 'note': ''}, {'kick': '06 / LÍMITES', 'title': 'El transistor no es lineal globalmente', 'sub': ['La polarización permite oscilar.', 'Entradas grandes causan distorsión y recorte.'], 'cards': [('Corte', 'iC ≈ 0, vC se acerca a VCC.'), ('Saturación', 'vC queda cerca del emisor.'), ('Diseño real', 'Elegir polarización, carga y acoplamiento.')], 'plot': None, 'formula': '', 'note': ''}]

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
