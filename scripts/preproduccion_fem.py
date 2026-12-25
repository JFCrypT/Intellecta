"""Intellecta: ciclo FEM, preproducción visual original. Sin audio ni publicación."""
from pathlib import Path
import os,sys,json,hashlib,math
import numpy as np
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from src.produccion.revision_didactica import compose,font,draw_text,place_formula,BG,PANEL,GRID,WHITE,MUTED,CYAN,AMBER
from cheatsheets import style as cs
G='#85de91'; R='#ff8993'; B='#72bbff'
OUT=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else ROOT/'build/FEM_v1.0'
OUT.mkdir(exist_ok=True)
DATA={
'EP051':('MÉTODO DE ELEMENTOS FINITOS (FEM)',[
('Qué es el método FEM','Aproxima una solución continua mediante funciones definidas en elementos pequeños.',r'u_h(x)=\sum_i U_i\,N_i(x)','Cada Uᵢ representa un valor nodal; las funciones Nᵢ interpolan.', 'mesh'),
('Problema diferencial','Ejemplo 1D: Poisson en el intervalo unitario y condiciones de contorno fijas.',r'-u^{\prime\prime}=f,\quad u(0)=u(1)=0','Resolver el campo u en todo el dominio, no solo en los extremos.','pde'),
('De la forma fuerte a la débil','Multiplicamos por una función de prueba v que se anula en los extremos e integramos por partes.',r'\int_0^1 u^\prime v^\prime\,dx=\int_0^1 fv\,dx','Basta una derivada débil de primer orden; se admiten bases lineales continuas.','weak'),
('Funciones de forma lineales','En un elemento [x₁,x₂], las dos funciones de forma valen uno en su nodo y cero en el otro.',r'N_1=1-\xi,\quad N_2=\xi,\quad \xi=\frac{x-x_1}{h}','Una solución continua por tramos se construye con elementos conectados.','shape'),
('Matriz elemental y ensamblaje','Integramos productos de derivadas de la base; para f constante, la carga es simple.',r'K^e_{ij}=\int_e N_i^\prime N_j^\prime\,dx','Las contribuciones en nodos compartidos se suman: aparecen ecuaciones acopladas.','assemble'),
('Resolver y controlar el error','Imponemos las condiciones de contorno y resolvemos las incógnitas libres.',r'K_{ff}U_f=F_f-K_{fc}U_c','Refinar la malla y comprobar convergencia. FEM no equivale a una solución exacta.','solve')
]),
'EP052':('ELEMENTOS FINITOS EN ESTRUCTURAS',[
('Una barra escalonada bajo tracción','Modelo elástico lineal, axial, pequeños desplazamientos; extremo izquierdo fijo.',r'\sigma=E\varepsilon,\quad \varepsilon=u^\prime','Una fuerza de 1 kN actúa sobre dos tramos de distinta sección.','bar'),
('Rigidez de un elemento axial','Cada elemento une dos nodos. La rigidez depende del material, del área y de la longitud.',r'k_e=\frac{EA_e}{L_e}','Con E=200 GPa: k₁=40 MN/m y k₂=20 MN/m.','stiff'),
('Matriz global de rigidez','Los dos elementos comparten el nodo central. Se ensamblan las rigideces locales.',r'KU=F','El nodo 1 recibe la contribución de ambos elementos.','matrix'),
('Condición de contorno y solución','Fijamos U₀=0. Se resuelve el subsistema de los nodos libres 1 y 2.',r'U_1=0.025\,\mathrm{mm},\quad U_2=0.075\,\mathrm{mm}','La pendiente de u aumenta en el tramo de menor sección.','disp'),
('Deformación y tensión','La pendiente de u en cada elemento es la deformación axial; la ley de Hooke da la tensión.',r'\sigma_e=E\,\frac{U_j-U_i}{L_e}','Tramo 1: 10 MPa; tramo 2: 20 MPa. Ambos transmiten 1 kN.','stress'),
('Comprobar equilibrio y validez','La reacción en el apoyo compensa la carga aplicada; el modelo es 1D.',r'R_0+F=0','R₀=−1 kN. No predice concentraciones de tensión 2D/3D en el escalón.','equil')
]),
'EP053':('ELEMENTOS FINITOS TÉRMICOS EN PYTHON',[
('Difusión térmica estacionaria','Barra homogénea de 1 m con fuente térmica uniforme y ambos extremos a 20 °C.',r'-k T^{\prime\prime}=q','k=10 W/(m·K), q=800 W/m³. Modelo 1D sin pérdidas laterales.','heat'),
('Ecuaciones por elemento','Para sección constante, trabajamos por unidad de área y usamos una base lineal.',r'K^e_{ij}=k\int_e N_i^\prime N_j^\prime dx','La fuente uniforme contribuye qh/2 a cada nodo local.','thermal_ke'),
('Ensamblar con NumPy','Para cada elemento, sumamos su matriz y fuente en los índices globales.',r'K=\sum_e P_e^T K^e P_e','Pₑ extrae los valores nodales locales. El código replica el ensamblaje.','code'),
('Imponer temperaturas y resolver','Separar nodos libres de los dos valores de temperatura conocidos.',r'K_{ff}T_f=F_f-K_{fc}T_c','Resolvemos el sistema reducido con numpy.linalg.solve.','thermal_bc'),
('Solución numérica y exacta','El caso estacionario tiene una solución analítica parabólica útil para verificar FEM.',r'T_{\mathrm{exacta}}=20+40x(1-x)','x en metros, T en °C. El máximo exacto es 30 °C.','heat_solution'),
('Refinar: ¿cuánto mejora?','Comparamos la curva lineal por tramos con la solución analítica en toda la barra.',r'\max|T-T_h|=10h^2','Con 2, 4 y 8 elementos: 2,5; 0,625; 0,15625 °C.','error'),
('Extensión a dos dimensiones','Una malla triangular permite aproximar campos en geometrías de placas y disipadores.',r'-\nabla\cdot(k\nabla T)=q','El dibujo es una malla ilustrativa, no un campo térmico simulado.','heat2d')
])}
def txt(d,p,s,size=34,color=WHITE,b=False,anchor=None):
    f=font(size,b)
    d.text(p,s,font=f,fill=color,anchor=anchor)
def mid(d,y,s,size=32,color=WHITE,b=False): txt(d,(510,y),s,size,color,b,'mt')
def box(d,b,c=GRID,fill=PANEL): d.rounded_rectangle(b,22,fill=fill,outline=c,width=3)
def arrow(d,a,b,c=CYAN,w=5):
    d.line([a,b],fill=c,width=w)
    angle=math.atan2(b[1]-a[1],b[0]-a[0]);s=17
    d.polygon([b,(b[0]-s*math.cos(angle-.55),b[1]-s*math.sin(angle-.55)),(b[0]-s*math.cos(angle+.55),b[1]-s*math.sin(angle+.55))],fill=c)
def node(d,x,y,l=None,c=CYAN):
    d.ellipse((x-11,y-11,x+11,y+11),fill=c)
    if l is not None:txt(d,(x,y+26),str(l),29,WHITE,True,'mt')
def matrix(d,x,y,vals,cell=152,size=35):
    for i,row in enumerate(vals):
        for j,v in enumerate(row):
            b=(x+j*cell,y+i*cell,x+(j+1)*cell-6,y+(i+1)*cell-6)
            d.rounded_rectangle(b,10,fill=PANEL,outline=GRID,width=3)
            txt(d,((b[0]+b[2])//2,(b[1]+b[3])//2),str(v),size,WHITE,True,'mm')
def eq(im,s,b): return place_formula(im,s,b)
def chart(d,n=4,kind='heat',x0=145,y0=1215,w=740,h=510,labels=True):
    d.line((x0,y0,x0+w,y0),fill=MUTED,width=3);d.line((x0,y0,x0,y0-h),fill=MUTED,width=3)
    x=np.linspace(0,1,301); z=4*x*(1-x);xn=np.linspace(0,1,n+1);zn=4*xn*(1-xn)
    trans=lambda a,b:(round(x0+w*a),round(y0-h*b))
    for g in [0,.5,1.]:
        d.line((x0,y0-h*g,x0+w,y0-h*g),fill=GRID,width=2)
        txt(d,(x0-19,y0-h*g),str(round((20+10*g) if kind=='heat' else g,2)),26,MUTED,False,'rm')
    d.line([trans(a,b) for a,b in zip(x,z)],fill=AMBER,width=7)
    d.line([trans(a,b) for a,b in zip(xn,zn)],fill=CYAN,width=6)
    for a,b in zip(xn,zn): 
        u,v=trans(a,b);d.ellipse((u-8,v-8,u+8,v+8),fill=CYAN)
    for a in [0,.5,1.]:txt(d,(x0+w*a,y0+25),str(a),26,MUTED,False,'mt')
    if labels:mid(d,y0+80,'Exacta (ámbar)    ·    FEM lineal (turquesa)',28,WHITE)
def mesh(d,rect,n=6,selected=True):
    x,y,x2,y2=rect; nx=n;ny=max(3,n//2)
    for i in range(nx+1):
        a=x+(x2-x)*i/nx;d.line((a,y,a,y2),fill=CYAN,width=3)
    for j in range(ny+1):
        b=y+(y2-y)*j/ny;d.line((x,b,x2,b),fill=CYAN,width=3)
    for i in range(nx):
        for j in range(ny):
            a=x+(x2-x)*i/nx;b=y+(y2-y)*j/ny;aa=x+(x2-x)*(i+1)/nx;bb=y+(y2-y)*(j+1)/ny
            d.line((a,b,aa,bb),fill=CYAN,width=3)
            if selected and (i,j)==(2,1): d.polygon([(a,b),(aa,b),(aa,bb)],fill='#196661',outline=AMBER,width=4)
    for i in range(nx+1):
        for j in range(ny+1):
            a=x+(x2-x)*i/nx;b=y+(y2-y)*j/ny;d.ellipse((a-4,b-4,a+4,b+4),fill=WHITE)
def bar(d,yy=820,active=True):
    x0,x1,x2=145,510,875
    d.rectangle((x0,yy-85,x1,yy+85),fill='#1a5263',outline=CYAN,width=4)
    d.rectangle((x1,yy-45,x2,yy+45),fill='#1a5263',outline=CYAN,width=4)
    d.line((x0-18,yy-140,x0-18,yy+140),fill=WHITE,width=7)
    for i in range(-130,140,28):d.line((x0-55,yy+i+22,x0-18,yy+i),fill=MUTED,width=3)
    for i,x in enumerate([x0,x1,x2]):node(d,x,yy+155,i)
    d.line((x0,yy+155,x2,yy+155),fill=CYAN,width=3)
    arrow(d,(x2,yy),(945,yy),AMBER,6)
    txt(d,(880,yy-85),'F',36,AMBER,True)
    txt(d,(327,yy-130),'A₁ = 100 mm²',30,WHITE,True,'mt')
    txt(d,(692,yy-130),'A₂ = 50 mm²',30,WHITE,True,'mt')
    txt(d,(327,yy+230),'L₁ = 0.5 m',28,MUTED,False,'mt')
    txt(d,(692,yy+230),'L₂ = 0.5 m',28,MUTED,False,'mt')
def art(key,u=1):
    im=Image.new('RGB',(1080,1920),BG);d=ImageDraw.Draw(im)
    if key=='mesh':
        mid(d,540,'Dominio continuo → malla triangular',36,AMBER,True)
        mesh(d,(118,650,900,1110),6)
        mid(d,1190,'● Nodos     △ Elementos',35,CYAN,True)
        mid(d,1255,'Conectividad + funciones de forma',29,MUTED)
    elif key=='pde':
        mid(d,540,'Ejemplo: f(x)=8',40,AMBER,True)
        chart(d,4,'norm',labels=False)
        mid(d,1330,'u(0)=0  ·  u(1)=0;  exacta: 4x(1−x)',31,WHITE,True)
    elif key=='weak':
        box(d,(100,570,920,780));eq(im,r'-\int_0^1 u^{\prime\prime}v\,dx',(130,600,890,750))
        arrow(d,(510,790),(510,855),AMBER);mid(d,865,'Integración por partes',34,AMBER,True)
        box(d,(100,925,920,1115));eq(im,r'\int_0^1u^\prime v^\prime dx-[u^\prime v]_0^1',(120,950,900,1090))
        mid(d,1150,'Término de contorno = 0 (v=0)',32,CYAN,True)
        mid(d,1210,'La forma débil da el sistema FEM.',29,WHITE)
    elif key=='shape':
        x1,x2=175,845;y0,y1=1160,650
        for x in [x1,x2]:d.line((x,y0,x,y1),fill=GRID,width=3)
        d.line((x1,y0,x2,y0),fill=MUTED,width=4);d.line((x1,y1,x2,y0),fill=CYAN,width=8);d.line((x1,y0,x2,y1),fill=AMBER,width=8)
        for x,l in [(x1,'x₁ · ξ=0'),(x2,'x₂ · ξ=1')]:node(d,x,y0,l)
        txt(d,(120,y1),'1',32,MUTED,False,'rm')
        txt(d,(275,720),'N₁',41,CYAN,True);txt(d,(710,720),'N₂',41,AMBER,True)
        mid(d,1280,'N₁+N₂=1 dentro del elemento',33,WHITE,True)
    elif key=='assemble':
        mid(d,560,'Elementos vecinos: comparten nodo 1',33,AMBER,True)
        d.line((180,700,840,700),fill=CYAN,width=9)
        for i,x in enumerate([180,510,840]):node(d,x,700,i)
        mid(d,825,'Kᵉ = (1/h) ×',36,CYAN,True);matrix(d,358,885,[[1,-1],[-1,1]],152)
        mid(d,1240,'Fᵉ = (fh/2) [1, 1]ᵀ   si f es constante',31,WHITE,True)
        mid(d,1308,'Sumar en los índices globales.',31,MUTED)
    elif key=='solve':
        mid(d,555,'Malla más fina → más grados de libertad',34,AMBER,True)
        chart(d,8,'norm')
        mid(d,1380,'Controlar error y costo computacional.',27,MUTED)
    elif key=='bar':
        bar(d);mid(d,1220,'E = 200 GPa     ·     F = 1 kN',37,AMBER,True)
    elif key=='stiff':
        mid(d,555,'Matriz local Kᵉ [N/m]',36,AMBER,True)
        matrix(d,350,650,[[1,-1],[-1,1]],160,42)
        mid(d,995,'Multiplicar por EAₑ/Lₑ',38,CYAN,True)
        box(d,(105,1070,915,1290));mid(d,1100,'k₁ = 40 MN/m',39,WHITE,True);mid(d,1195,'k₂ = 20 MN/m',39,WHITE,True)
    elif key=='matrix':
        mid(d,535,'K global [MN/m]',42,AMBER,True)
        matrix(d,285,650,[[40,-40,0],[-40,60,-20],[0,-20,20]],150,37)
        mid(d,1150,'F = [R₀, 0, 1000]ᵀ N',35,CYAN,True)
        mid(d,1220,'Reacción R₀ aún desconocida.',30,MUTED)
    elif key=='disp':
        mid(d,540,'K reducida [MN/m] · U [m] · F [MN]',39,AMBER,True)
        matrix(d,195,640,[[60,-20],[-20,20]],145,36)
        matrix(d,495,640,[['U₁'],['U₂']],125,34)
        txt(d,(640,770),'=',42,WHITE,True)
        matrix(d,690,640,[[0],['0,001']],125,29)
        mid(d,965,'Desplazamiento real en milímetros',32,MUTED)
        x0,y0,x2=155,1270,865;d.line((x0,y0,x2,y0),fill=MUTED,width=3)
        d.line([(x0,y0),(510,y0-92),(x2,y0-275)],fill=CYAN,width=6)
        for x,y,l in [(x0,y0,'0'),(510,y0-92,'0,025'),(x2,y0-275,'0,075')]:
            node(d,x,y);txt(d,(x,y-42),l,30,WHITE,True,'mt')
        mid(d,1340,'Posición x: 0, 0,5 y 1 m',29,MUTED)
    elif key=='stress':
        mid(d,554,'Tensión axial σ [MPa]',41,AMBER,True)
        x0,x1,x2=155,510,865;y0=1210
        d.line((x0,y0,x2,y0),fill=MUTED,width=3);d.rectangle((x0,y0-225,x1,y0),fill='#14685e',outline=CYAN,width=4);d.rectangle((x1,y0-450,x2,y0),fill='#625022',outline=AMBER,width=4)
        txt(d,(330,y0-250),'10',39,WHITE,True,'mb');txt(d,(690,y0-475),'20',39,WHITE,True,'mb')
        for x,l in [(x0,'0'),(x1,'0,5'),(x2,'1 m')]:txt(d,(x,y0+20),l,28,MUTED,False,'mt')
        mid(d,1300,'σ₁A₁ = σ₂A₂ = 1000 N',33,CYAN,True)
    elif key=='equil':
        bar(d,800);arrow(d,(145,800),(75,800),R,7)
        mid(d,1160,'R₀ = −1000 N       F = +1000 N',33,AMBER,True)
        mid(d,1240,'Equilibrio axial · deformada 1D',33,CYAN,True)
    elif key=='heat':
        mid(d,535,'Fuente volumétrica uniforme q',35,AMBER,True)
        d.rectangle((145,760,875,980),fill='#1a5263',outline=CYAN,width=4)
        for x in range(210,866,90):
            for y in [805,865,925]:
                d.ellipse((x-8,y-8,x+8,y+8),fill=AMBER)
        mid(d,685,'Generación de calor dentro de la barra',31,AMBER,True)
        for x in [145,875]:d.line((x,730,x,1010),fill=B,width=10);txt(d,(x,1050),'20 °C',32,B,True,'mt')
        mid(d,1150,'0 ≤ x ≤ 1 m; k constante',38,WHITE,True)
        mid(d,1230,'Régimen estacionario (sin ∂T/∂t).',30,MUTED)
    elif key=='thermal_ke':
        mid(d,555,'Elemento lineal; h = x₂ − x₁',35,AMBER,True)
        matrix(d,350,650,[[1,-1],[-1,1]],160,40)
        mid(d,995,'Kᵉ = (k/h) × matriz',35,CYAN,True)
        box(d,(110,1080,910,1280));eq(im,r'F^e=\frac{qh}{2}(1,1)^T',(140,1110,880,1250))
    elif key=='code':
        box(d,(92,555,928,1360));lines=['import numpy as np','n = 4; h = 1/n','K = np.zeros((n+1,n+1))','F = np.zeros(n+1)','Ke = 10/h*np.array(','    [[1,-1],[-1,1]])','for e in range(n):','    I = np.arange(e,e+2)','    K[np.ix_(I,I)] += Ke','    F[I] += 800*h/2']
        for i,l in enumerate(lines):
            txt(d,(120,585+i*65),l,31,CYAN if i in [6,8,9] else WHITE,i in [6,8,9])
        mid(d,1290,'Matriz y carga global; n=4',29,AMBER,True)
    elif key=='thermal_bc':
        box(d,(92,560,928,1150));lines=['T = np.full(n+1,20.)','free = np.arange(1,n)','fixed = np.array([0,n])','Kff = K[np.ix_(free,free)]','Kfc = K[np.ix_(free,fixed)]','rhs = F[free]-Kfc@T[fixed]','T[free] = np.linalg.solve(Kff,rhs)']
        for i,l in enumerate(lines): txt(d,(112,600+i*70),l,30,CYAN if i in [5,6] else WHITE,False)
        mid(d,1210,'Resultado nodal [°C]',33,AMBER,True)
        mid(d,1270,'20, 27,5, 30, 27,5, 20',37,CYAN,True)
    elif key=='heat_solution':
        mid(d,550,'Solución para n = 4 elementos',36,AMBER,True)
        chart(d,4,'heat',x0=145,y0=1220,w=740,h=510)
    elif key=='error':
        mid(d,535,'Error máximo |T−Tₕ| [°C]',36,AMBER,True)
        box(d,(110,650,910,1225))
        for i,(n,e) in enumerate([(2,2.5),(4,.625),(8,.15625)]):
            y=720+i*143;txt(d,(147,y),f'n={n}',32,WHITE,True)
            length=int(500*e/2.5);d.rounded_rectangle((265,y+3,265+length,y+44),8,fill=CYAN)
            txt(d,(870,y),f'{e:g}',31,AMBER,True,'ra')
        mid(d,1270,'h/2 → un cuarto del error en este caso',30,WHITE,True)
    elif key=='heat2d':
        mid(d,540,'Placa 2D · ejemplo de discretización',33,AMBER,True)
        mesh(d,(122,665,898,1180),8)
        mid(d,1250,'Malla ilustrativa: sin mapa de temperatura',30,WHITE,True)
        mid(d,1305,'Condiciones de contorno + fuente + material',27,MUTED)
    return im
def make_video_frames():
    result=[]
    for ep,(topic,rows) in DATA.items():
        for i,(title,definition,formula,app,key) in enumerate(rows,1):
            scene=dict(title=title,definition=definition,formula=formula,application=app)
            im,report=compose(art(key),topic,scene,i,len(rows),ep,1,True)
            p=OUT/f'{ep}_v1.0_{i:02}.png';im.save(p,optimize=True)
            result.append({'id':ep,'file':p.name,'title':title,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size,'layout':report})
    return result
def solve_thermal(n):
    h=1/n;K=np.zeros((n+1,n+1));F=np.zeros(n+1);Ke=10/h*np.array([[1,-1],[-1,1]])
    for e in range(n):
        I=np.arange(e,e+2);K[np.ix_(I,I)]+=Ke;F[I]+=800*h/2
    T=np.full(n+1,20.)
    free=np.arange(1,n);fixed=np.array([0,n]);Kff=K[np.ix_(free,free)];Kfc=K[np.ix_(free,fixed)];rhs=F[free]-Kfc@T[fixed];T[free]=np.linalg.solve(Kff,rhs)
    return T
def checks():
    K=1e6*np.array([[40,-40,0],[-40,60,-20],[0,-20,20]],float);U=np.r_[0,np.linalg.solve(K[1:,1:],[0,1000])]
    assert np.allclose(U,[0,25e-6,75e-6]);assert np.allclose(K@U,[-1000,0,1000]);assert np.allclose(np.diff(U)/.5*200e9,[10e6,20e6])
    out=[]
    for n in [2,4,8,16,32]:
        T=solve_thermal(n);x=np.linspace(0,1,n+1);assert np.allclose(T,20+40*x*(1-x),atol=1e-9)
        xx=(x[:-1]+x[1:])/2;err=max(abs(20+40*xx*(1-xx)-(T[:-1]+T[1:])/2));assert np.isclose(err,10/n**2)
        out.append({'n':n,'T_at_nodes':T.tolist(),'max_error_C':err})
    return {'structural':{'U_m':U.tolist(),'reaction_N':float((K@U)[0]),'stress_Pa':(np.diff(U)/.5*200e9).tolist()},'thermal':out}
def cs_panel(im,d,y,title,formula,body):
    cs.box(d,(60,y,1020,y+235),title)
    eq(im,formula,(90,y+62,990,y+139))
    end=cs.wrapped(d,(90,y+157),body,900,28,cs.MUTED)
    assert end<y+238,(title,end)
def cheat():
    data=[
      ('FEM: formulación débil','01 · De una EDO/PDE al sistema discreto',[
      ('PROBLEMA 1D',r'-u^{\prime\prime}=f,\quad u(0)=u(1)=0','Forma fuerte. v pertenece a H¹₀(0,1).'),
      ('FORMA DÉBIL',r'\int u^\prime v^\prime dx=\int fv\,dx','Integrar por partes; v=0 en ambos extremos.'),
      ('APROXIMACIÓN GALERKIN',r'u_h=\sum_i U_i N_i,\quad v_h=N_j','Probar con cada función de base libre.')],
      'FEM discretiza el espacio, no necesariamente el tiempo.'),
      ('FEM: elemento lineal 1D','02 · Interpolación y ensamblaje',[
      ('FUNCIONES DE FORMA',r'N_1=1-\xi,\quad N_2=\xi','ξ=(x−x₁)/h; h=x₂−x₁>0. N₁+N₂=1.'),
      ('MATRIZ Y CARGA (POISSON)',r'K^e_{ij}=\int_e N_i^\prime N_j^\prime dx','Kᵉ=(1/h)[[1,−1],[−1,1]]; Fᵉ=(fh/2)[1,1]ᵀ si f constante.'),
      ('ENSAMBLAR Y RESOLVER',r'K_{ff}U_f=F_f-K_{fc}U_c','f: índices libres; c: conocidos por Dirichlet. Sumar aportes de nodos comunes.')],
      'Tras resolver, interpolar y evaluar error con refinamiento.'),
      ('FEM: barra elástica axial','03 · Rigidez, desplazamiento y esfuerzo',[
      ('RIGIDEZ ELEMENTAL',r'k_e=EA_e/L_e','Kᵉ=kₑ[[1,−1],[−1,1]]. E módulo de Young; A área.'),
      ('DEFORMACIÓN Y TENSIÓN',r'\varepsilon_e=(U_j-U_i)/L_e,\quad \sigma_e=E\varepsilon_e','Hipótesis: elasticidad lineal, desplazamientos pequeños, barra axial.'),
      ('EJEMPLO DE DOS ELEMENTOS',r'U_1=0.025\,\mathrm{mm},\quad U_2=0.075\,\mathrm{mm}','E=200 GPa; L₁=L₂=0,5 m; A₁=100, A₂=50 mm²; F=1 kN.')],
      'U₀=0; σ₁=10 MPa; σ₂=20 MPa; reacción −1 kN.'),
      ('FEM: conducción y error','04 · Poisson térmico estacionario',[
      ('ECUACIÓN TÉRMICA',r'-kT^{\prime\prime}=q','k [W/(m·K)]; q [W/m³]; sección constante; sin pérdida lateral.'),
      ('MATRIZ Y FUENTE',r'K^e_{ij}=k\int_e N_i^\prime N_j^\prime dx','Kᵉ=(k/h)[[1,−1],[−1,1]]; Fᵉ=(qh/2)[1,1]ᵀ.'),
      ('CONVERGENCIA DEL EJEMPLO',r'T=20+40x(1-x),\quad |E|_{\max}=10h^2','L=1 m, k=10, q=800, T(0)=T(1)=20 °C; x y h en m, P1 uniforme.')],
      'n=2,4,8: error máximo 2,5; 0,625; 0,15625 °C.') ]
    rec=[]
    for i,(title,sub,panels,end) in enumerate(data,1):
        im,d=cs.page('CS021',title,sub,i,len(data),'CÁLCULO NUMÉRICO')
        for j,panel in enumerate(panels):cs_panel(im,d,260+j*260,*panel)
        yy=cs.wrapped(d,(77,1070),end,935,32,cs.TEAL,True)
        assert yy<1260
        p=cs.export(im,'CS021',i,OUT);rec.append({'id':'CS021','file':p.name,'title':title,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size})
    return rec
if __name__=='__main__':
    qa=checks();frames=make_video_frames()+cheat()
    (OUT/'manifest.json').write_text(json.dumps({'version':'v1.0','state':'pendiente_aprobacion','frames':frames,'numerical_QA':qa},indent=2,ensure_ascii=False)+'\n')
    print(len(frames),'frames/plates; numeric QA PASS')
