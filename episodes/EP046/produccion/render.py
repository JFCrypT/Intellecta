"""Deterministic previews and animation frames; only brand image reused."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np, math, os, sys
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
from model import PARAMS,A,s,e,b,q
SCENES=[
('01 / ML-KEM','Acordar secretos poscuánticos',['ML-KEM: mecanismo de encapsulación.','Basado en Module Learning With Errors.']),
('02 / KEM','Una clave pública, un secreto',['KeyGen → Encaps → Decaps.','No cifra directamente documentos.']),
('03 / FUNDAMENTO','Ecuaciones con errores',['Ejemplo pequeño de LWE: pedagógico.','El error dificulta recuperar el secreto.']),
('04 / ÁLGEBRA','De enteros a polinomios',['ML-KEM usa módulos sobre un anillo.','q = 3329; grado de polinomio < 256.']),
('05 / ENCAPSULACIÓN','Enviar un encapsulado',['El emisor usa la clave pública.','El secreto compartido no se transmite.']),
('06 / DECAPSULACIÓN','Recuperar y verificar',['El receptor usa su clave privada.','Rechazo implícito: secreto sustituto.']),
('07 / PARÁMETROS','Tres niveles estandarizados',['El secreto siempre mide 32 bytes.','Compromiso seguridad / tamaño / costo.']),
('08 / USO REAL','Un KEM no es todo el protocolo',['Autenticar claves y derivar material.','Cifrado simétrico protege los datos.']),
]
def box(d,x,y,w,h,s,c=CYAN,n=36):
 panel(d,(x,y,x+w,y+h),c);tx(d,(x+w//2,y+h//2),s,n,c,True,'mm')
def frame(i,u=1):
 u=float(np.clip(u,0,1));im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im);a,z,subs=SCENES[i-1]
 im.paste(Image.open(ASSETS/'identidad/Intellecta_Imagen_Perfil.png').convert('RGB').resize((100,100)),(58,100));tx(d,(175,120),'INTELLECTA',31,WHITE,True);tx(d,(175,165),'CRIPTOGRAFÍA / INFORMÁTICA',23,MUTED);tx(d,(955,147),f'{i:02}/08',28,CYAN,True,'rm');d.line((70,230,960,230),fill=GRID,width=3);tx(d,(72,270),a,29,CYAN,True);center(d,335,z,51,WHITE,True);panel(d,(70,1508,950,1705))
 for j,l in enumerate(subs):center(d,1545+j*53,l,34,WHITE)
 center(d,1760,'CONOCIMIENTO EN MOVIMIENTO',24,MUTED,True)
 if i==1:
  box(d,85,520,850,175,'RSA / Diffie–Hellman / ECC',AMBER,39);center(d,745,'Shor amenaza sus problemas base',32,WHITE,True)
  arrow(d,(510,830),(510,920),CYAN);box(d,85,930,850,175,'ML-KEM: FIPS 203',GREEN,48);center(d,1190,'Resistencia cuántica esperada',36,GREEN,True);center(d,1260,'No es una garantía matemática absoluta.',30,MUTED)
 elif i==2:
  for j,(x0,l) in enumerate(((85,'EMISOR'),(525,'RECEPTOR'))):box(d,x0,520,410,100,l,CYAN if j==0 else AMBER,38)
  box(d,525,670,410,130,'KeyGen → ek, dk',AMBER,31)
  arrow(d,(525,735),(495,735),CYAN);box(d,85,670,410,130,'Recibe ek pública',CYAN,31)
  box(d,85,865,410,130,'Encaps(ek) → c, K',CYAN,32);box(d,525,865,410,130,'Decaps(dk,c) → K′',AMBER,30)
  arrow(d,(495,930),(525,930),CYAN,5);center(d,1040,'c viaja por el canal público',34,MUTED,True)
  box(d,85,1170,850,150,'K = K′ (caso válido)',GREEN,47)
 elif i==3:
  box(d,85,500,850,135,'b = A·s + e (mod q)',AMBER,48)
  mat(d,(130,745),A,105,CYAN);mat(d,(400,745),s.reshape(-1,1),105,AMBER);mat(d,(640,745),e.reshape(-1,1),105,PINK)
  tx(d,(235,990),'A pública',30,CYAN,True,'mt');tx(d,(450,990),'s secreto',30,AMBER,True,'mt');tx(d,(690,990),'e pequeño',30,PINK,True,'mt')
  center(d,1080,'A·s = [18, 22]',39,WHITE,True);box(d,85,1160,850,140,'[19, 21] mod 17 = [2, 4]',GREEN,40);center(d,1360,'q = 17 · ejemplo inseguro',31,MUTED,True)
 elif i==4:
  box(d,85,520,850,145,'R = Z₃₃₂₉[x] / (x²⁵⁶ + 1)',CYAN,37);center(d,735,'Cada elemento: 256 coeficientes',37,WHITE,True)
  for j in range(5):
   box(d,85+j*172,830,155,125,['a₀','a₁','a₂','…','a₂₅₅'][j],AMBER,36)
  box(d,85,1060,850,140,'Vectores y matrices sobre R',GREEN,39);center(d,1300,'Retículos modulares · Module-LWE',33,MUTED,True)
 elif i==5:
  box(d,85,520,850,115,'ek pública + aleatoriedad',AMBER,41);arrow(d,(510,640),(510,720),CYAN);box(d,85,730,850,140,'Encapsulación',CYAN,48)
  arrow(d,(510,880),(260,1000),CYAN);arrow(d,(510,880),(760,1000),GREEN);box(d,85,1010,350,160,'c público',CYAN,45);box(d,585,1010,350,160,'K privado',GREEN,45);center(d,1350,'c viaja · K permanece local',35,WHITE,True)
 elif i==6:
  box(d,85,520,850,120,'dk privada + c recibido',AMBER,42);arrow(d,(510,645),(510,720),CYAN);box(d,85,730,850,125,'Decapsular y comprobar',CYAN,38)
  arrow(d,(510,860),(280,960),GREEN);arrow(d,(510,860),(740,960),PINK);box(d,85,970,410,140,'Válido: K′ = K',GREEN,35);box(d,525,970,410,140,'Alterado: K*',PINK,35)
  center(d,1250,'K* distinto: rechazo implícito',36,WHITE,True);center(d,1320,'Sin liberar el secreto original.',31,MUTED)
 elif i==7:
  center(d,480,'Encapsulado (c) · bytes',37,MUTED,True)
  for j,(bits,ek,dk,c) in enumerate(PARAMS):
   y=550+j*240;box(d,85,y,850,105,f'ML-KEM-{bits}',CYAN,39)
   box(d,85,y+115,410,100,f'ek: {ek}',AMBER,32);box(d,525,y+115,410,100,f'c: {c}',GREEN,32)
  center(d,1320,'Verificados nativamente con OpenSSL',34,GREEN,True)
 else:
  box(d,85,530,850,130,'Intercambio autenticado',AMBER,39);arrow(d,(510,665),(510,725),CYAN);box(d,85,735,850,130,'ML-KEM + KDF',CYAN,44);arrow(d,(510,870),(510,930),CYAN);box(d,85,940,850,130,'Clave para cifrado simétrico',GREEN,40)
  center(d,1250,'Usar protocolos y librerías auditadas.',33,MUTED,True)
 d.ellipse((86+int(822*u),1460,102+int(822*u),1476),fill=CYAN);return im
if __name__=='__main__':
 out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
 for i in range(1,len(SCENES)+1):frame(i,1).save(out/f'EP046_v1.0_{i:02}.png')
