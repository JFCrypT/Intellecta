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
from model import P,K,trace,expand,SBOX,M,mul,decrypt
T=trace(); KEYS=expand(K)
A,B,C,D,E=[t[2] for t in T[:5]]
Z=T[-1][2]
SCENES=[
('01 / AES · CIFRADO SIMÉTRICO','Una clave, dos operaciones',['La misma clave cifra y descifra.','Advanced Encryption Standard (AES).']),
('02 / ESQUEMA GENERAL','El recorrido de un bloque',['AES-128: nueve rondas completas.','La ronda 10 no lleva MixColumns.']),
('03 / ESTADO E INICIO','El bloque entra al cifrador',['16 bytes: matriz de 4 × 4 por columnas.','Se aplica XOR con la subclave inicial.']),
('04 / RONDA 1 · SUBBYTES','Introducir no linealidad',['Una S-box fija sustituye cada byte.','Su inversa permite descifrar.']),
('05 / RONDA 1 · SHIFTROWS','Redistribuir los bytes',['Cada fila gira a la izquierda.','Así cada columna recibe otros bytes.']),
('06 / RONDA 1 · MIXCOLUMNS','Difundir cada cambio',['Cada salida mezcla cuatro bytes.','La aritmética se hace en GF(2⁸).']),
('07 / EXPANSIÓN DE CLAVE','Derivar once subclaves',['AES-128 deriva K₀…K₁₀ de la clave.','No son once claves independientes.']),
('08 / RONDA 1 · ADDROUNDKEY','Incorporar la subclave K₁',['XOR entre bytes correspondientes.','El resultado alimenta la ronda 2.']),
('09 / REPETICIÓN DE RONDAS','Volver a transformar el estado',['Clave de 128 / 192 / 256 bits.','10 / 12 / 14 rondas, respectivamente.']),
('10 / CIFRADO Y DESCIFRADO','Recuperar el bloque original',['AES cifra bloques de 128 bits.','Los mensajes requieren un modo de operación.'])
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
    tx(d,(955,147),f'{i:02}/10',28,CYAN,True,'rm');d.line((70,230,960,230),fill=GRID,width=3)
    tx(d,(72,270),kick,30,CYAN,True)
    center(d,335,title, min(55,int(55*860/max(860,d.textlength(title,font=f(55,True))))),WHITE,True)
    d.rounded_rectangle((70,1508,950,1705),27,fill='#061623',outline=GRID,width=2)
    for j,l in enumerate(subtext):center(d,1545+j*53,l,35,WHITE)
    center(d,1760,'CONOCIMIENTO EN MOVIMIENTO',24,MUTED,True)
    a=0 if u==1 else min(15,int(u*16));rc=(a%4,a//4)
    if i==1:
        pair(d,P,Z,560,'TEXTO PLANO','CIFRADO',rc)
        panel(d,(85,980,935,1300),AMBER)
        line(d,1005,'Clave secreta compartida K',41,AMBER)
        line(d,1090,'C = AESₖ(P)',48)
        line(d,1165,'P = AESₖ⁻¹(C)',48,GREEN)
        center(d,1245,'Bloques fijos de 128 bits · clave variable',30,MUTED)
        center(d,1390,'Ejemplo de prueba oficial NIST · AES-128',30,MUTED)
    elif i==2:
        # Original overview based on FIPS 197 CIPHER and KEYEXPANSION.
        panel(d,(85,500,565,595),CYAN);tx(d,(325,548),'Bloque (128 bits)',35,CYAN,True,'mm')
        panel(d,(630,500,935,595),AMBER);tx(d,(782,548),'Clave K',34,AMBER,True,'mm')
        arrow(d,(325,600),(325,645),CYAN,5);arrow(d,(782,600),(782,646),AMBER,5)
        panel(d,(85,650,565,743),CYAN);tx(d,(325,696),'Estado 4 × 4',35,WHITE,True,'mm')
        panel(d,(630,650,935,790),AMBER);tx(d,(782,685),'Expansión',30,AMBER,True,'mm');tx(d,(782,741),'K₀ … K₁₀',33,WHITE,True,'mm')
        arrow(d,(325,749),(325,800),CYAN,5)
        panel(d,(85,805,565,890),AMBER);tx(d,(325,847),'XOR inicial (K₀)',32,WHITE,True,'mm')
        arrow(d,(325,896),(325,940),CYAN,5)
        panel(d,(85,945,565,1220),GREEN)
        tx(d,(325,975),'Rondas 1–9 (×9)',33,GREEN,True,'mt')
        for j,o in enumerate(['SubBytes','ShiftRows','MixColumns','AddRoundKey']):
            tx(d,(325,1041+j*44),o,30,WHITE,True,'mm')
        arrow(d,(325,1226),(325,1265),CYAN,5)
        panel(d,(85,1270,565,1410),GREEN);tx(d,(325,1290),'Ronda 10',33,GREEN,True,'mt');tx(d,(325,1343),'SubBytes → ShiftRows',27,WHITE,True,'mt');tx(d,(325,1378),'→ AddRoundKey',27,WHITE,True,'mt')
        d.line((782,790,782,1350),fill=AMBER,width=4)
        for yy,kk in [(847,'K₀'),(1090,'K₁…K₉'),(1350,'K₁₀')]:
            arrow(d,(782,yy),(575,yy),AMBER,5);tx(d,(800,yy),kk,30,AMBER,True,'lm')
        arrow(d,(325,1415),(325,1443),CYAN,5)
        tx(d,(325,1480),'Bloque cifrado',32,GREEN,True,'mb')
        # Animated path marker is separate from labels.
        y=800+610*u;d.ellipse((83,y-7,97,y+7),fill=CYAN)
    elif i==3:
        pair(d,P,A,560,'ESTADO DE ENTRADA','ESTADO S₀',rc)
        panel(d,(85,975,935,1390),AMBER)
        line(d,1010,'Primer byte',37,AMBER)
        line(d,1100,'6B  XOR  2B  =  40',49)
        line(d,1190,'01101011  ⊕  00101011',34)
        line(d,1275,'= 01000000',36,GREEN)
        center(d,1430,'Hexadecimal · s[r,c] = entrada[r + 4c]',30,MUTED)
    elif i==4:
        pair(d,A,B,560,'ESTADO S₀','SUBBYTES: S₁',rc)
        panel(d,(85,978,935,1380),AMBER)
        line(d,1010,'S-box: entrada 40',39,AMBER)
        line(d,1100,'fila 4 · columna 0',38)
        line(d,1190,'S(40) = 09',58,GREEN)
        center(d,1300,'Inverso en GF(2⁸) + transformación afín',29,MUTED)
    elif i==5:
        rr=min(3,int(u*4)); pair(d,B,C,560,'ENTRA S₁','SHIFTROWS: S₂',rr,'row')
        for r in range(4):
            panel(d,(85,985+110*r,935,1080+110*r),CYAN if r==rr else GRID)
            tx(d,(125,1030+110*r),f'Fila {r}',37,WHITE,True,'lm')
            tx(d,(888,1030+110*r),f'← {r} posiciones',37,CYAN,True,'rm')
    elif i==6:
        cc=0 if u==1 else min(3,int(u*4));pair(d,C,D,560,'ENTRA S₂','MIXCOLUMNS: S₃',cc,'col')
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
    elif i==7:
        pair(d,KEYS[0],KEYS[1],560,'K₀ ORIGINAL','K₁ EXPANDIDA',rc)
        panel(d,(85,980,935,1450),AMBER)
        line(d,1010,'AES-128: primera palabra nueva',35,AMBER)
        line(d,1090,'RotWord → SubWord → Rcon',36)
        line(d,1170,'2B7E1516 ⊕ 8B84EB01',35)
        line(d,1240,'= A0FAFE17',42,GREEN)
        line(d,1350,'K₁ se aplica al estado S₃',36,CYAN)
    elif i==8:
        pair(d,D,E,560,'ENTRA S₃','SALIDA RONDA 1',rc)
        panel(d,(85,975,935,1450),AMBER)
        line(d,1005,'Subclave de ronda K₁',37,AMBER)
        grid(d,380,1090,KEYS[1],65,AMBER,rc)
        line(d,1390,'52 ⊕ A0 = F2',38,GREEN)
    elif i==9:
        pair(d,E,T[8][2],540,'FIN RONDA 1','FIN RONDA 2',rc)
        center(d,905,'SubBytes → ShiftRows → MixColumns → XOR K₂',27,MUTED)
        center(d,975,'↓ Se repite hasta la ronda 9',35,GREEN,True)
        pair(d,T[36][2],Z,1080,'FIN RONDA 9','FIN RONDA 10',rc)
        center(d,1430,'SubBytes → ShiftRows → XOR K₁₀ (sin mezcla)',29,AMBER,True)
    else:
        pair(d,Z,decrypt(Z,K),560,'CIFRADO NIST','TEXTO RECUPERADO',rc)
        panel(d,(85,975,935,1245),GREEN)
        center(d,1000,'Cifrado (hex)',35,GREEN,True)
        line(d,1070,Z.hex().upper()[:16],43)
        line(d,1130,Z.hex().upper()[16:],43)
        center(d,1200,'Descifrado: operaciones inversas, misma K',29,MUTED)
        panel(d,(85,1270,935,1450),AMBER)
        line(d,1300,'MENSAJES COMPLETOS',39,AMBER)
        line(d,1375,'Modo de operación',36)
    if i in (3,4,5,6,7,8):
        labels=['XOR K₀','SubBytes','ShiftRows','MixCols','XOR K₁']
        current={3:0,4:1,5:2,6:3,7:4,8:4}[i]
        for j,label in enumerate(labels):
            x=80+j*174
            d.rounded_rectangle((x,420,x+160,477),10,fill=AMBER if j==current else PANEL,outline=AMBER if j==current else GRID,width=2)
            tx(d,(x+80,448),label,23,BG if j==current else MUTED,True,'mm')
    return im
if __name__=='__main__':
    import sys
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    for i in range(1,11):frame(i,1).save(out/f'EP038_v{"1.2" if i==10 else "1.1"}_{i:02}.png')
