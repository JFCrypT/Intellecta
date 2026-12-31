"""CS022 v3 five 1080x1350 static reference plates; faithful to old five plates."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import numpy as np,math
W,H=1080,1350
BG="#071A28"; CY="#35E4DE"; AM="#FFC66D"; WH="#F5F8FA"; SOFT="#ACC3D0"; PINK="#FF82B3"; GRID="#294B5A"; PANEL="#0D2737"
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OUT=Path(__file__).parent/"CS022"; OUT.mkdir(exist_ok=True)
P=np.array([[1,-1],[1,1]])/np.sqrt(2)
def font(sz,b=False):return ImageFont.truetype(BOLD if b else FONT,sz)
def box(d,x1,y1,x2,y2):d.rounded_rectangle((x1,y1,x2,y2),radius=22,fill=PANEL,outline=GRID,width=2)
def tx(d,x,y,s,sz=34,col=WH,b=False,limit=940):
    f=font(sz,b)
    while d.textlength(s,font=f)>limit and sz>22:
        sz-=1; f=font(sz,b)
    assert d.textlength(s,font=f)<=limit,(s,sz)
    assert x>=0 and y>=0 and x+d.textlength(s,font=f)<=W and y+sz*1.4<H,(x,y,s)
    d.text((x,y),s,font=f,fill=col)
    return y+int(sz*1.22)
def multiline(d,x,y,s,sz=34,col=WH,b=False,width=920,spacing=8):
    f=font(sz,b); lines=[]
    for para in s.split("\n"):
        line=""
        for word in para.split(" "):
            trial=(line+" "+word).strip()
            if line and d.textlength(trial,font=f)>width:
                lines.append(line); line=word
            else:line=trial
        lines.append(line)
    for l in lines:y=tx(d,x,y,l,sz,col,b,width)+spacing
    return y
def formula(d,x,y,s,sz=42,col=WH,limit=920):return tx(d,x,y,s,sz,col,True,limit)
def start(title,subtitle,n):
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    d.ellipse((52,58,70,76),fill=CY);tx(d,86,45,"INTELLECTA  /  CS022",27,CY,True)
    tx(d,780,46,"ÁLGEBRA LINEAL",22,SOFT,True,250)
    tx(d,58,100,title,56,WH,True,964);tx(d,60,179,subtitle,29,SOFT,False,955)
    d.line((60,232,1020,232),fill=GRID,width=3);d.line((60,1280,1020,1280),fill=GRID,width=3)
    tx(d,60,1293,"CONOCIMIENTO EN MOVIMIENTO",20,CY,True)
    tx(d,921,1291,f"{n:02d}/05",25,WH,True,100)
    return im,d
def arrow(d,p,q,col,width=6):
    d.line((p,q),fill=col,width=width)
    v=np.array(q)-np.array(p); length=np.linalg.norm(v)
    if length<5:return
    u=v/length; a=np.array(q)-15*u;n=np.array([-u[1],u[0]])*9
    d.polygon([tuple(q),tuple(a+n),tuple(a-n)],fill=col)
def axes(d,rect,lim=3,labels=("x","y"),grid=True):
    x0,y0,x1,y1=rect;c=np.array([(x0+x1)/2,(y0+y1)/2]);s=min(x1-x0,y1-y0)/(2*lim)
    def p(z):return tuple(c+np.array([s*z[0],-s*z[1]]))
    if grid:
        for k in range(-int(lim),int(lim)+1):
            d.line((p((-lim,k)),p((lim,k))),fill=GRID,width=1)
            d.line((p((k,-lim)),p((k,lim))),fill=GRID,width=1)
    arrow(d,p((-lim,0)),p((lim,0)),SOFT,2);arrow(d,p((0,-lim)),p((0,lim)),SOFT,2)
    d.text((p((lim,0))[0]-12,p((lim,0))[1]+7),labels[0],font=font(22,True),fill=SOFT)
    d.text((p((0,lim))[0]+8,p((0,lim))[1]),labels[1],font=font(22,True),fill=SOFT)
    return p

def curve(d,p,z,col=CY,width=6):
    xy=[p(v) for v in z]
    d.line(xy,fill=col,width=width,joint="curve")
def plot(d,rect,kind,basis="orig",col=CY):
    p=axes(d,rect,3.7,("x","y") if basis=="orig" else ("u","v"))
    if kind=="ellipse":
        t=np.linspace(0,2*np.pi,300); z=np.column_stack((np.sqrt(2)*np.cos(t),2*np.sin(t)));paths=[z]
    elif kind=="hyperbola":
        t=np.linspace(-.86,.86,220);paths=[np.column_stack((sg*2*np.cosh(t),2*np.sinh(t))) for sg in [1,-1]]
        if basis=="principal":
            for sg in [1,-1]:d.line((p((-3,-3*sg)),p((3,3*sg))),fill=SOFT,width=2)
    else:
        t=np.linspace(-2.05,2.05,230);paths=[np.column_stack((t,t*t/np.sqrt(2)))]
    for z in paths:curve(d,p,z@P.T if basis=="orig" else z,col,6)
    return p

def save(im,n): im.save(OUT/f"CS022_{n:02d}_v3.png")

# 01 — definitions and visible geometry
im,d=start("Autovalores y autovectores","01 • Definiciones que se usan en ejercicios",1)
box(d,60,258,1020,566)
tx(d,84,273,"DEFINICIÓN",25,CY,True)
formula(d,84,316,"Av = λv",57,WH);formula(d,84,386,"v ≠ 0",40,AM)
multiline(d,84,445,"A cuadrada; λ es real o complejo.\nEl vector v no es nulo.",31,SOFT,width=540)
p=axes(d,(691,291,985,535),3.8)
d.line((p((-3.6,-3.6)),p((3.6,3.6))),fill="#66513D",width=3)
arrow(d,p((0,0)),p((1,1)),WH,4);arrow(d,p((0,0)),p((3.3,3.3)),AM,6)
arrow(d,p((0,0)),p((2.5,.7)),PINK,5)
tx(d,784,315,"Av",25,AM,True,170)
box(d,60,584,1020,802);tx(d,84,600,"ECUACIÓN CARACTERÍSTICA",24,CY,True)
formula(d,84,646,"p(λ) = det(A − λI)",39,WH)
multiline(d,84,709,"Sus raíces p(λ)=0 son los autovalores. Si A es real, los complejos aparecen por pares conjugados.",30,SOFT,width=900)
box(d,60,820,1020,1028);tx(d,84,837,"AUTOESPACIO",25,CY,True)
formula(d,84,879,"ker(A − λI)",43,WH)
multiline(d,84,941,"Sus soluciones no nulas son autovectores; multiplicar por c ≠ 0 conserva λ.",30,SOFT,width=900)
box(d,60,1046,1020,1251);tx(d,84,1063,"CUIDADO",25,AM,True)
multiline(d,84,1108,"λ = 0 es válido si A es singular. El vector cero nunca es autovector.",35,WH,True,width=900)
save(im,1)

# 02 — calculation and diagonalization
im,d=start("Calcular y diagonalizar","02 • Ejemplo matricial 2×2",2)
box(d,60,258,1020,549);tx(d,84,275,"1   HALLAR LOS AUTOVALORES",24,CY,True)
formula(d,84,319,"A = [[3, 1], [1, 3]]",39,WH)
formula(d,84,381,"(3−λ)²−1 = (λ−4)(λ−2)",40,CY)
formula(d,84,451,"λ₁ = 4    |    λ₂ = 2",46,AM)
box(d,60,567,1020,882);tx(d,84,583,"2   RESOLVER (A − λI)v = 0",24,CY,True)
formula(d,84,631,"v₁ = (1, 1)ᵀ",40,AM)
formula(d,84,691,"v₂ = (−1, 1)ᵀ",40,CY)
multiline(d,84,753,"Son ortogonales. Normalizarlos dividiendo ambos por √2.",30,SOFT,width=545)
p=axes(d,(680,610,994,852),3)
arrow(d,p((0,0)),p((2.6,2.6)),AM,6);arrow(d,p((0,0)),p((-1.7,1.7)),CY,6)
box(d,60,900,1020,1251);tx(d,84,916,"3   DIAGONALIZACIÓN",24,CY,True)
formula(d,84,957,"D = P⁻¹AP",46,WH)
multiline(d,84,1035,"P: autovectores independientes por columnas; D: sus λ, en ese mismo orden.",31,SOFT,width=910)
multiline(d,84,1135,"A simétrica real: P ortogonal, P⁻¹=Pᵀ. Si faltan autovectores independientes, no diagonaliza.",30,WH,True,width=910)
save(im,2)

# 03 — matrices of conics and rotation
im,d=start("Rotación de cónicas","03 • Eliminar el término cruzado",3)
box(d,60,258,1020,491);tx(d,84,273,"FORMA CUADRÁTICA",24,CY,True)
formula(d,84,316,"q = ax² + bxy + cy² = xᵀQx",38,WH)
formula(d,84,381,"Q = [[a, b/2], [b/2, c]]",39,CY)
multiline(d,84,438,"El término cruzado se reparte entre dos entradas.",28,SOFT,width=920)
box(d,60,509,1020,820);tx(d,84,525,"ROTACIÓN DE EJES",24,CY,True)
formula(d,84,566,"x = Pz,    D = PᵀQP",42,WH,640)
multiline(d,84,638,"P ortogonal con det P=+1.\nPᵀ es la transpuesta. z=(u,v)ᵀ.",29,SOFT,width=580)
p=plot(d,(697,547,989,804),"ellipse","orig",CY)
arrow(d,p((-2.5/np.sqrt(2),-2.5/np.sqrt(2))),p((2.5/np.sqrt(2),2.5/np.sqrt(2))),AM,4)
arrow(d,p((2.5/np.sqrt(2),-2.5/np.sqrt(2))),p((-2.5/np.sqrt(2),2.5/np.sqrt(2))),PINK,4)
box(d,60,838,1020,1251);tx(d,84,854,"EJEMPLO: ELIPSE",24,CY,True)
formula(d,84,895,"3x² + 2xy + 3y² = 8",40,WH)
formula(d,84,957,"⇒ 4u² + 2v² = 8",42,CY)
formula(d,84,1015,"P = (1/√2) [[1,−1],[1,1]]",33,AM)
multiline(d,84,1069,"θ=45°; cot(2θ)=(a−c)/b si b≠0.",30,SOFT,width=920)
multiline(d,84,1135,"Si hay términos lineales, también se rotan. Puede ser necesaria una traslación.",30,WH,True,width=920)
save(im,3)

# 04 — canonical forms and classification cautions
im,d=start("Cónicas en ejes principales","04 • Clasificación y ejemplos",4)
items=[
    (258,545,"ELIPSE CENTRADA","u²/2 + v²/4 = 1","Semiejes √2 y 2; ambos coeficientes cuadráticos positivos y segundo miembro positivo.","ellipse"),
    (559,846,"HIPÉRBOLA","2xy=4 ⇒ u²−v²=4","Rotación 45°; autovalores de signos opuestos y segundo miembro no nulo.","hyperbola"),
    (860,1147,"PARÁBOLA","(x+y)²=2(y−x)\n⇒ v=u²/√2","λ₁=2, λ₂=0. Término lineal no nulo en la dirección de λ=0.","parabola"),
]
for y0,y1,head,eq,desc,kind in items:
    box(d,60,y0,1020,y1);tx(d,84,y0+15,head,24,CY,True,580)
    eqy=multiline(d,84,y0+55,eq,39,WH,True,width=610,spacing=4)
    multiline(d,84,eqy+18,desc,29,SOFT,width=575)
    plot(d,(735,y0+38,994,y1-33),kind,"principal",AM)
multiline(d,72,1166,"Considerar términos lineales y casos degenerados: los autovalores solos no bastan.",30,WH,True,width=936)
save(im,4)

# 05 — before/after graphical comparison
im,d=start("Cónicas: antes y después","05 • Las mismas curvas en dos sistemas de ejes",5)
tx(d,122,256,"EJES ORIGINALES x,y",25,CY,True,420);tx(d,605,256,"EJES PRINCIPALES u,v",25,AM,True,410)
for y0,kind,left,right in [(312,"ellipse","3x²+2xy+3y²=8","u²/2+v²/4=1"),(621,"hyperbola","2xy=4","u²−v²=4"),(930,"parabola","(x+y)²=2(y−x)","v=u²/√2")]:
    box(d,60,y0,523,y0+288);box(d,557,y0,1020,y0+288)
    tx(d,84,y0+12,kind.upper().replace("ELLIPSE","ELIPSE").replace("HYPERBOLA","HIPÉRBOLA").replace("PARABOLA","PARÁBOLA"),22,CY,True)
    tx(d,581,y0+12,"MISMA CURVA",22,AM,True)
    plot(d,(148,y0+45,435,y0+236),kind,"orig",CY)
    plot(d,(647,y0+45,930,y0+236),kind,"principal",AM)
    tx(d,84,y0+246,left,26,WH,True,415);tx(d,581,y0+246,right,26,WH,True,410)
save(im,5)
