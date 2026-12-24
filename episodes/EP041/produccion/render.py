"""Deterministic previews and animation frames; only brand image reused."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np, math, os
from functools import lru_cache
from model import M,T,R,Srot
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
SCENES=[
 ('01 / ORDEN','De un número a un tensor',['Orden = cantidad de índices.','No es el rango de una matriz.']),
 ('02 / PRODUCTO TENSORIAL','Dos vectores → matriz',['Cada entrada combina una','componente de a y una de b.']),
 ('03 / TERCER ÍNDICE','¿Y si agregamos otro vector?',['Tres índices: Tᵢⱼₖ.','Contraer un índice con c deja dos.']),
 ('04 / TENSOR DE TENSIONES','La misma física, otra base',['Cambian las componentes,','no el tensor físico representado.']),
 ('05 / APLICACIONES','¿Dónde aparecen?',['En física describen relaciones.','En IA, arreglos de datos.']),
 ('06 / PYTHON · NUMPY','Producto y contracción',['einsum indica los índices','que permanecen y los que se suman.']),
 ('07 / GNU OCTAVE','El mismo resultado',['Octave admite arreglos 3D','sin paquetes adicionales.'])
]
def frame(i,u=1.0):
    u=float(np.clip(u,0,1));kick,title,sub=SCENES[i-1]
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    im.paste(Image.open(ASSETS/'identidad/Intellecta_Imagen_Perfil.png').convert('RGB').resize((100,100)),(58,100))
    tx(d,(170,120),'INTELLECTA',31,WHITE,True);tx(d,(170,165),'MATEMÁTICAS / INGENIERÍA',23,MUTED)
    tx(d,(955,147),f'{i:02}/07',28,CYAN,True,'rm');d.line((70,230,960,230),fill=GRID,width=3)
    tx(d,(72,270),kick,30,CYAN,True)
    # Fit headline to native design-safe region.
    words=title.split(); ll=[];line=''
    for w in words:
        nxt=(line+' '+w).strip()
        if d.textlength(nxt,font=f(61,True))>880:ll.append(line);line=w
        else:line=nxt
    ll.append(line)
    for j,l in enumerate(ll):center(d,335+j*75,l,61,WHITE,True)
    d.rounded_rectangle((70,1508,950,1705),27,fill='#061623',outline=GRID,width=2)
    for j,l in enumerate(sub):center(d,1545+j*53,l,40,WHITE)
    center(d,1760,'CONOCIMIENTO EN MOVIMIENTO',24,MUTED,True)
    if i==1:
        for j,(lab,desc,col) in enumerate([('0 · ESCALAR','Un valor: 7',CYAN),('1 · VECTOR','Un índice: aᵢ',AMBER),('2 · MATRIZ','Dos índices: Mᵢⱼ',PINK),('3 · ORDEN TRES','Tres índices: Tᵢⱼₖ',GREEN)]):
            y=510+j*224;panel(d,(85,y,932,y+197),col)
            tx(d,(112,y+28),lab,37,col,True);tx(d,(112,y+105),desc,33,WHITE)
            if j==0:mat(d,(724,y+50),[[7]],88,col)
            if j==1:mat(d,(730,y+22),[[1],[2]],72,col)
            if j==2:mat(d,(720,y+22),M,72,col,(min(1,int(2*u)),min(1,int(2*u))))
            if j==3:
                mat(d,(650,y+47),M,58,AMBER);mat(d,(786,y+47),2*M,58,PINK)
        center(d,1420,'Ejemplos en una base fija',29,MUTED)
    elif i==2:
        panel(d,(85,535,935,875)); center(d,560,'a = (1, 2)    b = (3, 4)',45,CYAN,True)
        mat(d,(340,665),[[1],[2]],75,AMBER);mat(d,(490,704),[[3,4]],75,PINK)
        arrow(d,(510,890),(510,960),CYAN)
        center(d,978,'M = a ⊗ b',45,WHITE,True)
        mat(d,(344,1080),M,166,CYAN,(min(1,int(2*u)),min(1,int(2*u))))
        center(d,1435,'Mᵢⱼ = aᵢ bⱼ  ·  producto 2 × 2',31,MUTED)
    elif i==3:
        center(d,520,'c = (1, 2)   →   T = M ⊗ c',40,CYAN,True)
        panel(d,(85,600,935,1005));tx(d,(165,630),'Capa k = 1',32,AMBER,True,mono=True);tx(d,(590,630),'Capa k = 2',32,PINK,True,mono=True)
        mat(d,(155,710),T[:,:,0],140,AMBER);mat(d,(570,710),T[:,:,1],140,PINK)
        center(d,1018,'T tiene forma 2 × 2 × 2',35,MUTED)
        arrow(d,(510,1075),(510,1135),GREEN)
        center(d,1150,'R = 1·M + 2·(2M) = 5M',39,GREEN,True)
        mat(d,(390,1230),R,120,GREEN,(min(1,int(2*u)),min(1,int(2*u))))
    elif i==4:
        panel(d,(85,540,935,978),CYAN)
        x,y=290,758; s=108
        d.rectangle((x-s,y-s,x+s,y+s),fill='#123d50',outline=WHITE,width=4)
        for a,b in [((x+s,y),(x+s+90*u,y)),((x-s,y),(x-s-90*u,y)),((x,y-s),(x,y-s-32*u)),((x,y+s),(x,y+s+32*u))]:arrow(d,a,b,AMBER if a[1]==y else BLUE,5)
        tx(d,(160,565),'Tensiones 2D (MPa)',34,CYAN,True)
        tx(d,(626,605),'σ',43,AMBER,True,'mt');mat(d,(510,690),[[6,0],[0,2]],115,AMBER)
        center(d,1000,'t = σ n  ·  n: normal unitaria',40,WHITE,True)
        panel(d,(85,1080,935,1452),GREEN)
        center(d,1103,'Cambio de base ortonormal 45°',34,GREEN,True)
        tx(d,(250,1170),'σ′ = QσQ',39,WHITE,True,'mt');tx(d,(334,1169),'T',25,WHITE,True,'lt');tx(d,(260,1230),'Q: ant. → nueva',28,MUTED,False,'mt')
        mat(d,(580,1170),np.rint(Srot).astype(int),120,GREEN)
        tx(d,(260,1330),'mismos autovalores',26,MUTED,False,'mt');tx(d,(260,1375),'6 y 2 MPa',38,AMBER,True,'mt')
    elif i==5:
        boxtext(d,520,'MECÁNICA','Tensiones e inercia',CYAN)
        boxtext(d,725,'FLUIDOS','Tensor de tensiones viscosas',AMBER)
        boxtext(d,930,'INTELIGENCIA ARTIFICIAL','Imagen: altura × ancho × RGB',PINK)
        for j,col in enumerate(['#f66c75','#70d8a8','#72bbff']):
            x=258+j*110*u;y=1255-j*32*u;d.rectangle((x,y,x+255,y+140),fill=col,outline=WHITE,width=4)
        center(d,1430,'Tres canales de datos, no un tensor físico',28,MUTED)
    elif i==6:
        code(d,530,['import numpy as np','a = np.array([1, 2])','b = np.array([3, 4])','c = np.array([1, 2])','M = np.outer(a, b)',"T = np.einsum('ij,k->ijk', M, c)","R = np.einsum('ijk,k->ij', T, c)"])
        center(d,1100,'Resultado R  ·  2 × 2',43,GREEN,True);mat(d,(370,1190),R,140,GREEN,(min(1,int(2*u)),min(1,int(2*u))))
    elif i==7:
        code(d,530,['a = [1; 2];','b = [3; 4];','c = [1; 2];',"M = a*b.';",'T = cat(3, c(1)*M, c(2)*M);','R = sum(T .* reshape(c,1,1,2),3);'])
        center(d,1060,'Resultado R  ·  2 × 2',43,GREEN,True);mat(d,(370,1140),R,140,GREEN,(min(1,int(2*u)),min(1,int(2*u))))
        center(d,1455,'La misma contracción que en Python',28,MUTED)
    return im
if __name__=='__main__':
    out=HERE.parent/'frames';out.mkdir(exist_ok=True)
    for i in range(1,8):frame(i,1).save(out/f'EP041_{i:02}.png')
