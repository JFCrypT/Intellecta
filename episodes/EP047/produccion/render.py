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
EPID='EP047'
CATEGORY='ELECTRÓNICA DE POTENCIA'
SCENES=[{'kick': '01 / MOSFET', 'title': 'Un interruptor electrónico', 'sub': ['La tensión puerta-fuente controla conducción.', 'Encendido real: resistencia no nula.'], 'cards': [('OFF', 'Corriente casi nula.'), ('ON', 'Resistencia RDS(on) pequeña.'), ('TRANSICIÓN', 'Tensión y corriente pueden coexistir.')], 'plot': None, 'formula': '', 'note': ''}, {'kick': '02 / CIRCUITO', 'title': 'Una carga resistiva con NMOS', 'sub': ['Interruptor de lado bajo.', 'Ejemplo de modelo ideal con RDS(on).'], 'cards': None, 'plot': None, 'formula': 'Carga = 6 Ω · alimentación 12 V', 'note': 'Masa común; símbolo simplificado sin diodo.', 'diagram': 'mos'}, {'kick': '03 / CONDUCCIÓN', 'title': 'Cuánto disipa cuando está ON', 'sub': ['RDS(on) depende de VGS y temperatura.', 'El umbral no garantiza baja resistencia.'], 'cards': [('I = 12/(6+0,05) ≈ 1,98 A', 'RDS(on) = 0,05 Ω, supuesto.'), ('PON = I² RDS(on) ≈ 0,197 W', 'Instantánea en régimen encendido.'), ('D = 50 % → ≈ 0,098 W', 'Promedio de conducción, régimen ideal.')], 'plot': None, 'formula': '', 'note': ''}, {'kick': '04 / CONMUTACIÓN', 'title': 'La puerta no cambia al instante', 'sub': ['El driver carga la capacitancia de puerta.', 'La carga del transistor condiciona el tiempo.'], 'cards': None, 'plot': None, 'formula': 'Ejemplo: encendido con rampa de corriente', 'note': '', 'dual': [{'x': [0.0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.1, 0.11, 0.12, 0.13, 0.14, 0.15, 0.16, 0.17, 0.18, 0.19, 0.2, 0.21, 0.22, 0.23, 0.24, 0.25, 0.26, 0.27, 0.28, 0.29, 0.3, 0.31, 0.32, 0.33, 0.34, 0.35, 0.36, 0.37, 0.38, 0.39, 0.4, 0.41, 0.42, 0.43, 0.44, 0.45, 0.46, 0.47, 0.48, 0.49, 0.5, 0.51, 0.52, 0.53, 0.54, 0.55, 0.56, 0.57, 0.58, 0.59, 0.6, 0.61, 0.62, 0.63, 0.64, 0.65, 0.66, 0.67, 0.68, 0.69, 0.7, 0.71, 0.72, 0.73, 0.74, 0.75, 0.76, 0.77, 0.78, 0.79, 0.8, 0.81, 0.82, 0.83, 0.84, 0.85, 0.86, 0.87, 0.88, 0.89, 0.9, 0.91, 0.92, 0.93, 0.94, 0.95, 0.96, 0.97, 0.98, 0.99, 1.0], 'y': [12.0, 11.88099173553719, 11.76198347107438, 11.64297520661157, 11.52396694214876, 11.40495867768595, 11.28595041322314, 11.16694214876033, 11.047933884297521, 10.928925619834711, 10.809917355371901, 10.690909090909091, 10.571900826446281, 10.452892561983472, 10.333884297520662, 10.214876033057852, 10.095867768595042, 9.976859504132232, 9.857851239669422, 9.738842975206612, 9.619834710743802, 9.500826446280993, 9.381818181818183, 9.262809917355371, 9.143801652892563, 9.024793388429753, 8.905785123966941, 8.786776859504132, 8.667768595041322, 8.548760330578514, 8.429752066115702, 8.310743801652894, 8.191735537190082, 8.072727272727272, 7.953719008264462, 7.8347107438016526, 7.715702479338843, 7.596694214876033, 7.477685950413223, 7.358677685950413, 7.239669421487603, 7.120661157024793, 7.001652892561983, 6.8826446280991735, 6.763636363636364, 6.644628099173554, 6.525619834710743, 6.406611570247934, 6.287603305785124, 6.168595041322314, 6.049586776859504, 5.930578512396694, 5.811570247933883, 5.692561983471075, 5.573553719008264, 5.454545454545453, 5.335537190082643, 5.216528925619835, 5.097520661157025, 4.9785123966942155, 4.859504132231405, 4.740495867768594, 4.621487603305786, 4.502479338842975, 4.383471074380164, 4.2644628099173545, 4.1454545454545455, 4.026446280991735, 3.907438016528925, 3.788429752066115, 3.669421487603305, 3.550413223140497, 3.4314049586776854, 3.3123966942148755, 3.1933884297520656, 3.0743801652892557, 2.955371900826446, 2.836363636363636, 2.717355371900826, 2.5983471074380162, 2.4793388429752063, 2.3603305785123965, 2.2413223140495866, 2.1223140495867767, 2.003305785123967, 1.884297520661157, 1.765289256198347, 1.6462809917355372, 1.5272727272727273, 1.4082644628099175, 1.2892561983471076, 1.1702479338842977, 1.051239669421486, 0.9322314049586762, 0.8132231404958681, 0.6942148760330582, 0.5752066115702483, 0.45619834710743845, 0.3371900826446286, 0.2181818181818187, 0.09917355371900882], 'lab': 'vDS [V]', 'name': 't/tr'}, {'x': [0.0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.1, 0.11, 0.12, 0.13, 0.14, 0.15, 0.16, 0.17, 0.18, 0.19, 0.2, 0.21, 0.22, 0.23, 0.24, 0.25, 0.26, 0.27, 0.28, 0.29, 0.3, 0.31, 0.32, 0.33, 0.34, 0.35, 0.36, 0.37, 0.38, 0.39, 0.4, 0.41, 0.42, 0.43, 0.44, 0.45, 0.46, 0.47, 0.48, 0.49, 0.5, 0.51, 0.52, 0.53, 0.54, 0.55, 0.56, 0.57, 0.58, 0.59, 0.6, 0.61, 0.62, 0.63, 0.64, 0.65, 0.66, 0.67, 0.68, 0.69, 0.7, 0.71, 0.72, 0.73, 0.74, 0.75, 0.76, 0.77, 0.78, 0.79, 0.8, 0.81, 0.82, 0.83, 0.84, 0.85, 0.86, 0.87, 0.88, 0.89, 0.9, 0.91, 0.92, 0.93, 0.94, 0.95, 0.96, 0.97, 0.98, 0.99, 1.0], 'y': [0.0, 0.019834710743801654, 0.03966942148760331, 0.05950413223140496, 0.07933884297520662, 0.09917355371900827, 0.11900826446280992, 0.1388429752066116, 0.15867768595041323, 0.17851239669421487, 0.19834710743801653, 0.2181818181818182, 0.23801652892561984, 0.25785123966942153, 0.2776859504132232, 0.2975206611570248, 0.31735537190082647, 0.33719008264462813, 0.35702479338842974, 0.3768595041322314, 0.39669421487603307, 0.41652892561983473, 0.4363636363636364, 0.45619834710743806, 0.47603305785123967, 0.49586776859504134, 0.5157024793388431, 0.5355371900826447, 0.5553719008264464, 0.5752066115702479, 0.5950413223140496, 0.6148760330578512, 0.6347107438016529, 0.6545454545454545, 0.6743801652892563, 0.6942148760330579, 0.7140495867768595, 0.7338842975206612, 0.7537190082644628, 0.7735537190082645, 0.7933884297520661, 0.8132231404958677, 0.8330578512396695, 0.8528925619834711, 0.8727272727272728, 0.8925619834710744, 0.9123966942148761, 0.9322314049586776, 0.9520661157024793, 0.971900826446281, 0.9917355371900827, 1.0115702479338844, 1.0314049586776861, 1.0512396694214876, 1.0710743801652893, 1.090909090909091, 1.1107438016528928, 1.130578512396694, 1.1504132231404958, 1.1702479338842975, 1.1900826446280992, 1.209917355371901, 1.2297520661157024, 1.2495867768595041, 1.2694214876033059, 1.2892561983471076, 1.309090909090909, 1.3289256198347108, 1.3487603305785125, 1.368595041322314, 1.3884297520661157, 1.4082644628099172, 1.428099173553719, 1.4479338842975207, 1.4677685950413224, 1.487603305785124, 1.5074380165289256, 1.5272727272727273, 1.547107438016529, 1.5669421487603308, 1.5867768595041323, 1.606611570247934, 1.6264462809917355, 1.6462809917355372, 1.666115702479339, 1.6859504132231404, 1.7057851239669422, 1.7256198347107439, 1.7454545454545456, 1.765289256198347, 1.7851239669421488, 1.8049586776859505, 1.8247933884297522, 1.844628099173554, 1.8644628099173552, 1.884297520661157, 1.9041322314049587, 1.9239669421487604, 1.943801652892562, 1.9636363636363636, 1.9834710743801653], 'lab': 'iD [A]', 'name': 't/tr'}]}, {'kick': '05 / ENERGÍA', 'title': 'Integrar potencia durante la transición', 'sub': ['El solapamiento genera calor.', 'La pérdida crece con las conmutaciones.'], 'cards': None, 'plot': {'x': [0.0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.1, 0.11, 0.12, 0.13, 0.14, 0.15, 0.16, 0.17, 0.18, 0.19, 0.2, 0.21, 0.22, 0.23, 0.24, 0.25, 0.26, 0.27, 0.28, 0.29, 0.3, 0.31, 0.32, 0.33, 0.34, 0.35, 0.36, 0.37, 0.38, 0.39, 0.4, 0.41, 0.42, 0.43, 0.44, 0.45, 0.46, 0.47, 0.48, 0.49, 0.5, 0.51, 0.52, 0.53, 0.54, 0.55, 0.56, 0.57, 0.58, 0.59, 0.6, 0.61, 0.62, 0.63, 0.64, 0.65, 0.66, 0.67, 0.68, 0.69, 0.7, 0.71, 0.72, 0.73, 0.74, 0.75, 0.76, 0.77, 0.78, 0.79, 0.8, 0.81, 0.82, 0.83, 0.84, 0.85, 0.86, 0.87, 0.88, 0.89, 0.9, 0.91, 0.92, 0.93, 0.94, 0.95, 0.96, 0.97, 0.98, 0.99, 1.0], 'y': [0.0, 0.23565603442387817, 0.46659107984427295, 0.6928051362611843, 0.9142982036746125, 1.131070282084557, 1.3431213714910184, 1.5504514718939966, 1.7530605832934911, 1.950948705689502, 2.14411583908203, 2.3325619834710745, 2.5162871388566357, 2.695291305238714, 2.8695744826173084, 3.039136670992419, 3.2039778703640467, 3.364098080732191, 3.5194973020968514, 3.670175534458029, 3.8161327778157235, 3.957369032169934, 4.0938842975206615, 4.2256785738679055, 4.352751861211666, 4.475104159551944, 4.592735468888738, 4.705645789222047, 4.813835120551875, 4.917303462878219, 5.016050816201079, 5.110077180520457, 5.19938255583635, 5.28396694214876, 5.363830339457688, 5.438972747763131, 5.509394167065091, 5.575094597363568, 5.6360740386585615, 5.692332490950072, 5.743869954238098, 5.790686428522641, 5.832781913803702, 5.870156410081279, 5.9028099173553725, 5.930742435625982, 5.953953964893108, 5.972444505156751, 5.9862140564169115, 5.995262618673588, 5.999590191926782, 5.999196776176491, 5.994082371422716, 5.98424697766546, 5.969690594904719, 5.950413223140496, 5.926414862372789, 5.897695512601598, 5.864255173826924, 5.826093846048768, 5.783211529267127, 5.735608223482002, 5.683283928693396, 5.626238644901305, 5.56447237210573, 5.497985110306672, 5.426776859504132, 5.350847619698107, 5.2701973908886, 5.184826173075608, 5.094733966259135, 4.999920770439179, 4.900386585615736, 4.796131411788812, 4.687155248958404, 4.5734580971245125, 4.455039956287139, 4.33190082644628, 4.20404070760194, 4.071459599754115, 3.934157502902807, 3.7921344170480156, 3.645390342189741, 3.493925278327983, 3.337739225462742, 3.1768321835940165, 3.0112041527218087, 2.840855132846117, 2.6657851239669426, 2.485994126084284, 2.3014821391981424, 2.1122491633085176, 1.9182951984154062, 1.7196202445188145, 1.5162243016187424, 1.308107369715184, 1.0952694488081423, 0.8777105388976172, 0.6554306399836086, 0.4284297520661167, 0.19670787514514146], 'exact': None, 'mode': None, 'lab': 'p [W]', 'name': 't/tr'}, 'formula': 'E = ∫ vDS(t) iD(t) dt', 'note': 'Modelo resistivo ilustrativo, no medido'}, {'kick': '06 / DISEÑO', 'title': 'Balancear pérdidas', 'sub': ['Psw ≈ fsw(Eon + Eoff).', 'A mayor frecuencia, mayor pérdida de transición.'], 'cards': [('Conducción', 'Buscar RDS(on) adecuado a VGS y T.'), ('Conmutación', 'Carga de puerta y capacidad del driver.'), ('Comprobar límites', 'Térmicos, SOA y carga real.')], 'plot': None, 'formula': '', 'note': ''}]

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
            wire((x,865),(x,915));wire((x,915),(x-55,915));wire((x-55,915),(x-55,955));wire((x-55,980),(x-55,1005));wire((x-55,1030),(x-55,1070));wire((x-125,928),(x-125,1055),CYAN)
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
