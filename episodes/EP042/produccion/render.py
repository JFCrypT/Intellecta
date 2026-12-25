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
from model import *
SCENES=[
('01 / MODOS DE CIFRADO','Un bloque no es un mensaje',['AES transforma bloques de 128 bits.','El modo coordina varios bloques.']),
('02 / ECB','Bloques independientes',['Mismo P, misma K: mismo C.','Los patrones se conservan.']),
('03 / CBC','Encadenar el cifrado',['IV imprevisible para CBC.','Cada C alimenta el siguiente XOR.']),
('04 / CFB-128','Realimentar el criptograma',['AES genera un flujo a partir de C.','IV imprevisible; segmento de 128 bits.']),
('05 / OFB','Realimentar la salida AES',['El flujo no depende del texto.','IV único bajo la misma clave.']),
('06 / CTR','Cifrar contadores',['Nunca repetir un contador con K.','Los bloques pueden ir en paralelo.']),
('07 / GCM','Cifrar y autenticar',['CTR + autenticación GHASH.','Nonce único por clave; validar el tag.']),
('08 / ELECCIÓN','¿Qué protege cada modo?',['Confidencialidad ≠ integridad.','Usar AEAD en aplicaciones nuevas.']),
]
def box(d,x,y,w,h,s,c=CYAN,n=34):
    panel(d,(x,y,x+w,y+h),c);tx(d,(x+w//2,y+h//2),s,n,c,True,'mm')
def v(d,x,a,b,c=CYAN):arrow(d,(x,a),(x,b),c,5)
def wire(d,coords,c=AMBER):
    d.line(coords,fill=c,width=5);arrow(d,coords[-2],coords[-1],c,5)
def base(i):
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im);a,b,subs=SCENES[i-1]
    im.paste(Image.open(ASSETS/'identidad/Intellecta_Imagen_Perfil.png').convert('RGB').resize((100,100)),(58,100))
    tx(d,(175,120),'INTELLECTA',31,WHITE,True);tx(d,(175,165),'CRIPTOGRAFÍA / INFORMÁTICA',23,MUTED)
    tx(d,(955,147),f'{i:02}/08',28,CYAN,True,'rm');d.line((70,230,960,230),fill=GRID,width=3)
    tx(d,(72,270),a,29,CYAN,True);center(d,335,b,51,WHITE,True)
    panel(d,(70,1508,950,1705))
    for j,l in enumerate(subs):center(d,1545+j*53,l,34,WHITE)
    center(d,1760,'CONOCIMIENTO EN MOVIMIENTO',24,MUTED,True);return im,d
def lane(d,x,name,i):
    if name=='ECB':
        box(d,x-120,540,240,85,f'P{i}');v(d,x,630,780);box(d,x-115,780,230,90,'AESₖ',AMBER);v(d,x,875,1080);box(d,x-120,1080,240,85,f'C{i}',GREEN);return
    if name=='CBC':
        box(d,x-120,540,240,85,f'P{i}');v(d,x,630,700);box(d,x-48,700,96,80,'⊕',AMBER,44);v(d,x,785,840);box(d,x-115,840,230,90,'AESₖ',AMBER);v(d,x,935,1080);box(d,x-120,1080,240,85,f'C{i}',GREEN);return
    lab={'CFB-128':['IV','C1'],'OFB':['IV','O1'],'CTR':['T1','T2']}[name][i-1]
    box(d,x-120,515,240,85,lab,AMBER);v(d,x,605,690);box(d,x-115,690,230,90,'AESₖ',AMBER);v(d,x,785,850);box(d,x-48,850,96,80,'⊕',CYAN,44);v(d,x,935,1080);box(d,x-120,1080,240,85,f'C{i}',GREEN)
    # P arrows enter from left; input route within lane
    box(d,x-185,805,105,75,f'P{i}',CYAN,29);wire(d,[(x-80,843),(x-68,843),(x-68,890),(x-52,890)],CYAN)
    if name=='OFB':tx(d,(x+65,820),f'O{i}',28,AMBER,True)
def frame(i,u=1):
    u=max(0,min(1,float(u)));im,d=base(i)
    if i==1:
        center(d,478,'MENSAJE: tres bloques',31,MUTED,True)
        for j,c in enumerate((CYAN,BLUE,CYAN)):box(d,90+j*293,540,260,150,f'P{j+1}',c,44)
        v(d,510,700,790);box(d,90,790,846,165,'MODO + AESₖ',AMBER,48);v(d,510,960,1050)
        for j in range(3):box(d,90+j*293,1050,260,150,f'C{j+1}',GREEN,44)
        center(d,1295,'¿Qué pasa si P1 = P3?',46,WHITE,True)
    elif 2<=i<=6:
        name=['ECB','CBC','CFB-128','OFB','CTR'][i-2]
        lane(d,285,name,1);lane(d,735,name,2)
        if name=='CBC':
            box(d,86,680,115,85,'IV',AMBER,29);wire(d,[(201,722),(229,722),(229,740),(235,740)])
            wire(d,[(410,1123),(510,1123),(510,740),(685,740)])
        elif name=='CFB-128':wire(d,[(410,1123),(510,1123),(510,557),(615,557)])
        elif name=='OFB':wire(d,[(285,818),(510,818),(510,557),(615,557)])
        elif name=='CTR':center(d,965,'T₂ = siguiente contador',31,AMBER,True)
        code_name=name.split('-')[0]; vals=mode(code_name,P[:16]*2) if name=='ECB' else mode(code_name)
        center(d,1250,'P1 = P2 · primeros 4 bytes de C' if name=='ECB' else 'VECTOR AES · primeros 4 bytes de C',31,MUTED,True)
        for j,c in enumerate((vals[:4],vals[16:20])):
            box(d,100+j*450,1310,370,120,c.hex().upper(),GREEN,37)
        if name=='ECB':center(d,1450,'P1 = P2 ⇒ C1 = C2 (con K fija)',27,AMBER,True)
    elif i==7:
        box(d,85,500,850,90,'Nonce único → J₀; clave K',AMBER,39)
        v(d,510,595,655);box(d,85,660,850,110,'CTR: P ⊕ flujo → C',CYAN,38)
        v(d,510,775,835);box(d,85,840,850,135,'S = GHASH(AAD, C, longitudes)',AMBER,32)
        v(d,510,980,1040);box(d,85,1045,850,105,'Tag = GHASH ⊕ Eₖ(J₀)',GREEN,38)
        center(d,1190,'RECEPTOR VERIFICA',33,MUTED,True)
        box(d,85,1250,410,145,'Tag válido ✓',GREEN,36);box(d,525,1250,410,145,'Alterado: rechazar',PINK,32)
    else:
        for j,(a,b) in enumerate([('ECB','Sin IV · revela patrones'),('CBC / CFB','IV imprevisible'),('OFB','IV único'),('CTR','Contadores únicos'),('GCM','AEAD + nonce único')]):
            y=500+j*168;box(d,85,y,280,130,a,CYAN,34);box(d,382,y,553,130,b,GREEN if j==4 else MUTED,30)
        center(d,1380,'Nunca reutilizar nonces en GCM.',35,AMBER,True)
    # visible tracking pulse along active data flow, always changes between subframes
    d.ellipse((86+int(822*u),1460,102+int(822*u),1476),fill=CYAN)
    return im
if __name__=='__main__':
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    for i in range(1,len(SCENES)+1):frame(i,1).save(out/f'EP042_v1.0_{i:02}.png')
