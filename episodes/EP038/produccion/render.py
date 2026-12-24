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
from model import P,K,trace,expand,SBOX,M,mul
T=trace(); KEYS=expand(K)
A,B,C,D,E=[t[2] for t in T[:5]]
Z=T[-1][2]
SCENES=[
('01 / AES','¿Qué les pasa a 16 bytes?',['El mismo tamaño de bloque.','Transformado por una clave secreta.']),
('02 / ESTADO Y XOR','Un bloque, una matriz',['AES siempre opera sobre 128 bits.','Los bytes se colocan por columnas.']),
('03 / SUBBYTES','Sustituir cada byte',['La S-box es no lineal e invertible.','Se aplica a los 16 bytes, uno por uno.']),
('04 / SHIFTROWS','Desplazar las filas',['Rotaciones circulares a la izquierda.','Los bytes cambian de columna.']),
('05 / MIXCOLUMNS','Mezclar las columnas',['Cálculo en el campo finito GF(2⁸).','No es multiplicación entera ordinaria.']),
('06 / CLAVES DE RONDA','Expandir la clave',['La clave original genera subclaves.','AddRoundKey combina bytes con XOR.']),
('07 / ADDROUNDKEY','Combinar con la subclave',['XOR entre bytes correspondientes.','No se suma con acarreo.']),
('08 / RONDAS','Encadenar las operaciones',['La última ronda omite MixColumns.','El bloque siempre tiene 128 bits.']),
('09 / RESULTADO','Del bloque al cifrado',['AES no autentica por sí solo.','GCM requiere un nonce único por clave.'])
]
def grid(d,x,y,s,cell=85,col=CYAN,active=None,axis='cell'):
    for r in range(4):
        for c in range(4):
            on=(r,c)==active if axis=='cell' else (r==active if axis=='row' else c==active)
            b=(x+c*cell,y+r*cell,x+(c+1)*cell-5,y+(r+1)*cell-5)
            d.rounded_rectangle(b,9,fill=col if on else '#123d50',outline=col,width=2)
            tx(d,(x+(c+.5)*cell-2,y+(r+.5)*cell-2),f'{s[r+4*c]:02X}',int(cell*.44),BG if on else WHITE,True,'mm',True)
def pair(d,s1,s2,y,t1,t2,a=None,axis='cell'):
    tx(d,(269,y-28),t1,30,CYAN,True,'mb');tx(d,(749,y-28),t2,30,GREEN,True,'mb')
    grid(d,99,y,s1,85,CYAN,a,axis); grid(d,579,y,s2,85,GREEN,a,axis)
    arrow(d,(451,y+169),(555,y+169),AMBER,6)
def line(d,y,s,n=35,c=WHITE):center(d,y,s,n,c,True)
def frame(i,u=1):
    u=float(np.clip(u,0,1));kick,title,subtext=SCENES[i-1]
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    im.paste(Image.open(ASSETS/'identidad/Intellecta_Imagen_Perfil.png').convert('RGB').resize((100,100)),(58,100))
    tx(d,(170,120),'INTELLECTA',31,WHITE,True);tx(d,(170,165),'CRIPTOGRAFÍA / INFORMÁTICA',23,MUTED)
    tx(d,(955,147),f'{i:02}/09',28,CYAN,True,'rm');d.line((70,230,960,230),fill=GRID,width=3)
    tx(d,(72,270),kick,30,CYAN,True)
    center(d,335,title,55,WHITE,True)
    d.rounded_rectangle((70,1508,950,1705),27,fill='#061623',outline=GRID,width=2)
    for j,l in enumerate(subtext):center(d,1545+j*53,l,35,WHITE)
    center(d,1760,'CONOCIMIENTO EN MOVIMIENTO',24,MUTED,True)
    a=0 if u==1 else min(15,int(u*16));rc=(a%4,a//4)
    if i==1:
        pair(d,P,Z,560,'TEXTO PLANO','CIFRADO',rc)
        panel(d,(85,980,935,1300),AMBER)
        line(d,1020,'AES-128 / 192 / 256',48,AMBER)
        line(d,1110,'128 bits por bloque',42)
        line(d,1200,'Clave: 128, 192 o 256 bits',35)
        center(d,1390,'Ejemplo de prueba oficial NIST · AES-128',30,MUTED)
    elif i==2:
        pair(d,P,A,560,'ENTRADA','XOR CON K₀',rc)
        panel(d,(85,975,935,1390),AMBER)
        line(d,1010,'Primer byte',37,AMBER)
        line(d,1100,'6B  XOR  2B  =  40',49)
        line(d,1190,'01101011  ⊕  00101011',34)
        line(d,1275,'= 01000000',36,GREEN)
        center(d,1430,'Hexadecimal · s[r,c] = entrada[r + 4c]',30,MUTED)
    elif i==3:
        pair(d,A,B,560,'ANTES','SUBBYTES',rc)
        panel(d,(85,978,935,1380),AMBER)
        line(d,1010,'S-box: entrada 40',39,AMBER)
        line(d,1100,'fila 4 · columna 0',38)
        line(d,1190,'S(40) = 09',58,GREEN)
        center(d,1300,'Inverso en GF(2⁸) + transformación afín',29,MUTED)
    elif i==4:
        rr=min(3,int(u*4)); pair(d,B,C,560,'ANTES','SHIFTROWS',rr,'row')
        for r in range(4):
            panel(d,(85,985+110*r,935,1080+110*r),CYAN if r==rr else GRID)
            tx(d,(125,1030+110*r),f'Fila {r}',37,WHITE,True,'lm')
            tx(d,(888,1030+110*r),f'← {r} posiciones',37,CYAN,True,'rm')
    elif i==5:
        cc=0 if u==1 else min(3,int(u*4));pair(d,C,D,560,'ANTES','MIXCOLUMNS',cc,'col')
        panel(d,(85,960,935,1470),AMBER)
        line(d,990,'Primer byte de la primera columna',34,AMBER)
        line(d,1065,'02·09 ⊕ 03·28 ⊕ 7F ⊕ 47',38)
        line(d,1135,'12 ⊕ 78 ⊕ 7F ⊕ 47 = 52',38,GREEN)
        for r,row in enumerate(M):
            for c,v in enumerate(row):
                tx(d,(145+c*63,1228+r*40),f'{v:02X}',27,CYAN,True,'mm',True)
        d.line((109,1200,109,1381),fill=CYAN,width=3);d.line((370,1200,370,1381),fill=CYAN,width=3)
        tx(d,(405,1210),'Matriz fija · GF(2⁸)',30,WHITE,True)
        tx(d,(405,1260),'02·BF = 65 (hex)',31,CYAN,True)
        tx(d,(405,1310),'17E ⊕ 11B = 65',30,MUTED)
        center(d,1410,'Reducción: x⁸ + x⁴ + x³ + x + 1',31,WHITE)
    elif i==6:
        pair(d,KEYS[0],KEYS[1],560,'K₀ ORIGINAL','K₁ EXPANDIDA',rc)
        panel(d,(85,980,935,1450),AMBER)
        line(d,1010,'AES-128: primera palabra nueva',35,AMBER)
        line(d,1090,'RotWord → SubWord → Rcon',36)
        line(d,1170,'2B7E1516 ⊕ 8B84EB01',35)
        line(d,1240,'= A0FAFE17',42,GREEN)
        line(d,1350,'En ronda 1: 52 ⊕ A0 = F2',38,CYAN)
    elif i==7:
        pair(d,D,E,560,'MIXCOLUMNS','ADDROUNDKEY',rc)
        panel(d,(85,975,935,1450),AMBER)
        line(d,1005,'Subclave de ronda K₁',37,AMBER)
        grid(d,380,1090,KEYS[1],65,AMBER,rc)
        line(d,1390,'52 ⊕ A0 = F2',38,GREEN)
    elif i==8:
        panel(d,(85,512,935,660),CYAN);line(d,550,'Inicial: AddRoundKey',40,CYAN)
        arrow(d,(510,665),(510,700),MUTED)
        ops=['SubBytes','ShiftRows','MixColumns','AddRoundKey']
        pos=min(3,int(u*4))
        for j,o in enumerate(ops):
            panel(d,(145,720+j*99,875,810+j*99),AMBER if j==pos else GRID)
            tx(d,(510,765+j*99),o,36,AMBER if j==pos else WHITE,True,'mm')
        center(d,1135,'Rondas 1 a 9 (AES-128)',33,WHITE,True)
        panel(d,(85,1200,935,1385),GREEN)
        line(d,1225,'Ronda 10: sin MixColumns',37,GREEN)
        line(d,1294,'SubBytes → ShiftRows → XOR K₁₀',31)
        center(d,1430,'128 / 192 / 256 bits → 10 / 12 / 14 rondas',31,MUTED)
    else:
        pair(d,P,Z,560,'ENTRADA','RESULTADO NIST',rc)
        panel(d,(85,975,935,1205),GREEN)
        center(d,1010,'Bloque cifrado (hex)',35,GREEN,True)
        line(d,1080,Z.hex().upper()[:16],43)
        line(d,1140,Z.hex().upper()[16:],43)
        panel(d,(85,1250,935,1450),AMBER)
        line(d,1285,'AES-GCM',43,AMBER)
        line(d,1360,'Confidencialidad + autenticación',33)
    return im
if __name__=='__main__':
    import sys
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    for i in range(1,10):frame(i,1).save(out/f'EP038_{i:02}.png')
