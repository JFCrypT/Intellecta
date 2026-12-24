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
from model import P,G,A_PRIV,B_PRIV,A,B,ZA,ZB,powers
SCENES=[
('01 / INTERCAMBIO DE CLAVES','Un secreto sin enviarlo',['El canal puede ser observable.','El secreto no viaja por él.']),
('02 / PARÁMETROS','Públicos y privados',['p y g son públicos.','a y b nunca se transmiten.']),
('03 / EXPONENCIACIÓN MODULAR','Calculan sus valores públicos',['A y B pueden verse en la red.','El módulo toma el resto.']),
('04 / REHOOK','Dos valores cruzan la red',['¿Cómo llegan a un mismo secreto','sin revelar a ni b?']),
('05 / SECRETO COMPARTIDO','Los resultados coinciden',['La multiplicación ab = ba.','El secreto Z nunca se transmite.']),
('06 / SEGURIDAD','Lo público no basta',['Ejemplo pequeño: inseguro.','Usar grupos estandarizados.']),
('07 / APLICACIÓN','Del secreto a las claves',['DH no cifra ni autentica por sí solo.','Usar protocolos y bibliotecas auditados.'])
]
def card(d,x,y,w,h,title,lines,col):
    panel(d,(x,y,x+w,y+h),col)
    tx(d,(x+w//2,y+30),title,38,col,True,'mt')
    for j,s in enumerate(lines):tx(d,(x+w//2,y+110+j*70),s,42,WHITE,True,'mt')
def person(d,x,y,label,col):
    d.ellipse((x-58,y-110,x+58,y+6),fill=col)
    d.rounded_rectangle((x-100,y+15,x+100,y+160),38,fill='#123d50',outline=col,width=4)
    tx(d,(x,y+187),label,37,col,True,'mt')
def token(d,x,y,s,col):
    d.rounded_rectangle((x-88,y-41,x+88,y+41),18,fill=col)
    tx(d,(x,y),s,33,BG,True,'mm')
def frame(i,u=1):
    u=float(np.clip(u,0,1));kick,title,sub=SCENES[i-1]
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    im.paste(Image.open(ASSETS/'identidad/Intellecta_Imagen_Perfil.png').convert('RGB').resize((100,100)),(58,100))
    tx(d,(170,120),'INTELLECTA',31,WHITE,True);tx(d,(170,165),'CRIPTOGRAFÍA / MATEMÁTICAS',23,MUTED)
    tx(d,(955,147),f'{i:02}/07',28,CYAN,True,'rm');d.line((70,230,960,230),fill=GRID,width=3)
    tx(d,(72,270),kick,30,CYAN,True)
    words=title.split();ll=[];line=''
    for word in words:
        nxt=(line+' '+word).strip()
        if d.textlength(nxt,font=f(59,True))>880:ll.append(line);line=word
        else:line=nxt
    ll.append(line)
    for j,l in enumerate(ll):center(d,335+75*j,l,59,WHITE,True)
    d.rounded_rectangle((70,1508,950,1705),27,fill='#061623',outline=GRID,width=2)
    for j,l in enumerate(sub):center(d,1545+j*53,l,37,WHITE)
    center(d,1760,'CONOCIMIENTO EN MOVIMIENTO',24,MUTED,True)
    if i==1:
        person(d,230,660,'ALICIA',CYAN);person(d,790,660,'BRUNO',AMBER)
        arrow(d,(350,700),(670,700),MUTED)
        x=350+320*u;token(d,x,700,'?',GREEN)
        center(d,930,'CANAL PÚBLICO',32,MUTED,True)
        panel(d,(87,1005,935,1390),GREEN)
        center(d,1040,'Mismo secreto',46,GREEN,True)
        token(d,270,1210,'Z',GREEN);token(d,750,1210,'Z',GREEN)
        center(d,1300,'Sin enviarlo',37,WHITE,True)
    elif i==2:
        card(d,88,540,846,260,'ACUERDO PÚBLICO',['p = 23   ·   g = 5'],BLUE)
        card(d,88,850,407,340,'ALICIA',['a = 6','Privado'],CYAN)
        card(d,525,850,407,340,'BRUNO',['b = 15','Privado'],AMBER)
        token(d,230,1280+40*u,'a',CYAN);token(d,790,1280+40*u,'b',AMBER)
        center(d,1425,'Ejemplo didáctico · p primo, g generador',29,MUTED)
    elif i==3:
        card(d,87,515,845,355,'ALICIA',['A = 5⁶ mod 23 = 8','15 625 = 23 × 679 + 8'],CYAN)
        card(d,87,915,845,320,'BRUNO',['B = 5¹⁵ mod 23 = 19'],AMBER)
        seq=list(powers(G,A_PRIV,P))
        center(d,1270,'Restos sucesivos de las potencias de 5',31,MUTED)
        for j,v in enumerate(seq):
            x=99+137*j;box=(x,1340,x+119,1435)
            d.rounded_rectangle(box,12,fill=CYAN if j==min(5,int(u*6)) else PANEL,outline=CYAN,width=2)
            tx(d,(x+60,1387),v,38,BG if j==min(5,int(u*6)) else WHITE,True,'mm')
    elif i==4:
        person(d,230,650,'ALICIA',CYAN);person(d,790,650,'BRUNO',AMBER)
        arrow(d,(170,960),(850,960),CYAN);arrow(d,(850,1150),(170,1150),AMBER)
        token(d,260+500*u,960,'A = 8',CYAN);token(d,760-500*u,1150,'B = 19',AMBER)
        center(d,1260,'Únicamente A y B',40,WHITE,True)
        center(d,1350,'a = 6 y b = 15 quedan en cada extremo',30,MUTED)
    elif i==5:
        card(d,85,515,847,275,'ALICIA: VALOR DE BRUNO + a',['Z = 19⁶ mod 23 = 2'],CYAN)
        card(d,85,825,847,275,'BRUNO: VALOR DE ALICIA + b',['Z = 8¹⁵ mod 23 = 2'],AMBER)
        arrow(d,(510,1110),(510,1175),GREEN)
        d.ellipse((502,1110+60*u,518,1126+60*u),fill=WHITE)
        panel(d,(85,1190,932,1455),GREEN)
        center(d,1220,'Z = gᵃᵇ mod p',48,GREEN,True)
        center(d,1300,'(gᵇ)ᵃ = (gᵃ)ᵇ = gᵃᵇ',44,WHITE)
        center(d,1390,'Ambos obtienen 2',36,GREEN,True)
    elif i==6:
        panel(d,(85,515,933,835),BLUE)
        center(d,545,'OBSERVADOR',39,BLUE,True)
        center(d,635,'p = 23 · g = 5',44,WHITE,True)
        center(d,715,'A = 8 · B = 19',44,WHITE,True)
        panel(d,(85,875,933,1185),PINK)
        center(d,910,'Ejemplo: se puede buscar a',36,PINK,True)
        seq=list(powers(G,A_PRIV,P))
        for j,v in enumerate(seq):
            x=99+137*j
            d.rounded_rectangle((x,1000,x+119,1090),12,fill=PINK if j==min(5,int(u*6)) else PANEL,outline=PINK,width=2)
            tx(d,(x+60,1045),v,38,BG if j==min(5,int(u*6)) else WHITE,True,'mm')
        center(d,1120,'a = 6 hallado por prueba directa',32,WHITE)
        center(d,1240,'En grupos apropiados:',37,GREEN,True)
        center(d,1310,'Logaritmo discreto / problema DH',34,WHITE)
        center(d,1380,'No es seguridad incondicional ni poscuántica.',28,MUTED)
    else:
        card(d,85,515,845,230,'INTERCAMBIO AUTENTICADO',['Secreto compartido Z'],CYAN)
        arrow(d,(510,760),(510,825),GREEN)
        d.ellipse((502,760+55*u,518,776+55*u),fill=WHITE)
        card(d,85,845,845,230,'KDF',['Derivación de claves'],GREEN)
        arrow(d,(510,1085),(510,1150),AMBER)
        d.ellipse((502,1085+55*u,518,1101+55*u),fill=WHITE)
        card(d,85,1170,845,240,'CIFRADO AUTENTICADO',['Ejemplo: AES-GCM'],AMBER)
        center(d,1440,'Sin autenticación: intermediario activo.',30,PINK,True)
    return im
if __name__=='__main__':
    out=HERE.parent/'frames';out.mkdir(exist_ok=True)
    for i in range(1,8):frame(i,.85).save(out/f'EP008_{i:02}.png')
