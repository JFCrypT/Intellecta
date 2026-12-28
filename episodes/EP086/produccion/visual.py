"""Preproducción ciclo 06; no audio, ni producción/publicación. Render reproducible.
INTELLECTA_FONT_DIR=repo/build/fuentes repo/build/venv/bin/python prioritarios/ciclo06/render.py
"""
from pathlib import Path
import sys, json, math, hashlib, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[2]
os.environ.setdefault('INTELLECTA_FONT_DIR',str(ROOT/'build/fuentes'))
sys.path.insert(0,str(ROOT))
from src.produccion.revision_didactica import compose,font,place_formula,BG,PANEL,GRID,WHITE,MUTED,CYAN,AMBER,draw_text,content_pixel_change
from cheatsheets import style as cs
def txt(d,xy,s,size=38,col=WHITE,b=False,anchor='lt'):
    d.text(xy,s,font=font(size,b),fill=col,anchor=anchor)
def mid(d,y,s,size=38,col=WHITE,b=False): txt(d,(512,y),s,size,col,b,'mt')
def box(d,r,accent=GRID,fill=PANEL): d.rounded_rectangle(r,18,fill=fill,outline=accent,width=3)
def arrow(d,p,q,col=CYAN,w=5):
    d.line([p,q],fill=col,width=w);a=math.atan2(q[1]-p[1],q[0]-p[0]);h=17
    d.polygon([q,(q[0]-h*math.cos(a-.5),q[1]-h*math.sin(a-.5)),(q[0]-h*math.cos(a+.5),q[1]-h*math.sin(a+.5))],fill=col)
def multiline(d,s,r,size=34,col=WHITE,b=False):
    draw_text(d,s,r,size,24,b,col,5,'center')
def flow(d,items,u=1):
    start=540;step=min(185,830//len(items))
    for i,(a,b) in enumerate(items):
        y=start+i*step
        box(d,(150,y,870,y+step-35),CYAN if i<int(math.ceil(u*len(items))) else GRID)
        mid(d,y+16,a,38,CYAN,True);mid(d,y+65,b,29,MUTED)
        if i<len(items)-1:arrow(d,(510,y+step-33),(510,y+step-5),AMBER)
def code(d,ls,title,y=530,sz=31):
    box(d,(92,y,932,y+73+len(ls)*(sz+11)),CYAN)
    txt(d,(118,y+18),title,26,CYAN,True)
    ff=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',sz)
    for i,l in enumerate(ls):
        assert ff.getlength(l)<790, l
        d.text((120,y+58+i*(sz+11)),l,font=ff,fill=WHITE)
def frame(ep,i,u=1):
    topic,rs=D[ep];a,b,c,e,k,voice=rs[i-1]
    return compose(art(k,u),topic,dict(title=a,definition=b,formula=c or '',application=e),i,len(rs),ep,u)
def plate(cid,i):
    title,subtitle,rows,end=CS[cid][i-1];im,d=cs.page(cid,title,subtitle,i,len(CS[cid]),'ROBÓTICA MATEMÁTICA')
    for j,(a,b,c) in enumerate(rows):
        y=260+j*260;cs.box(d,(60,y,1020,y+235),a)
        if b:place_formula(im,b,(90,y+66,990,y+142))
        else:cs.wrapped(d,(90,y+75),c,900,31,cs.FG)
        if b: assert cs.wrapped(d,(90,y+155),c,900,26,cs.MUTED)<y+238
    assert cs.wrapped(d,(77,1070),end,935,32,cs.TEAL,True)<1260
    return im
D={
'EP085':('BRAZO 2R: CINEMÁTICA DIRECTA',[
('¿Dónde termina el brazo?','La cinemática directa calcula la posición desde las coordenadas articulares.',r'\mathbf{p}=f(\mathbf{q})','Brazo educativo plano de dos articulaciones rotacionales y dos eslabones.','arm_intro','Imaginá un robot de mesa que mueve una pieza pequeña. Para conocer la posición de su extremo, necesitamos relacionar los ángulos de sus dos articulaciones con la geometría. Esa relación se llama cinemática directa.'),
('Dos eslabones y dos ángulos','q₁ se mide desde el eje x; q₂ respecto al primer eslabón.',r'\phi=q_1+q_2','L₁=0,20 m; L₂=0,15 m. La orientación final es la suma de ángulos.','arm_angles','Modelamos dos eslabones rígidos de veinte y quince centímetros. El primer ángulo se mide desde el eje horizontal. El segundo, respecto al eslabón anterior. Así, la orientación del segundo eslabón es la suma de los dos ángulos.'),
('Proyectá sobre x e y','Cada eslabón aporta sus componentes horizontal y vertical.',r'x=L_1\cos q_1+L_2\cos(q_1+q_2)','La proyección en y usa seno de los mismos ángulos.','arm_projection','La posición horizontal es la suma de las proyecciones de ambos eslabones usando coseno. En la dirección vertical usamos seno. Estas expresiones son válidas para un brazo ideal plano, con origen en la primera articulación.'),
('Ejemplo de posición','Con q₁=0° y q₂=90°, el primer eslabón queda horizontal y el segundo vertical.',r'y=L_1\sin q_1+L_2\sin(q_1+q_2)','Resultado: x=0,20 m; y=0,15 m. Orientación final: 90°.','arm_example','Con el primer ángulo en cero y el segundo en noventa grados, el primer eslabón aporta veinte centímetros horizontales y el otro quince verticales. La punta queda en cero coma veinte, cero coma quince metros.'),
('Calculá en Python','Pasá ángulos a radianes antes de evaluar las funciones trigonométricas.',r'\mathbf{q}=(0,\pi/2)','La función fk calcula x,y en metros; p es la posición de la punta.','arm_code','Pasamos los ángulos a radianes y calculamos las dos componentes con NumPy. Este mismo cálculo se puede repetir para muchos pares de ángulos. Si queremos una posición objetivo, el problema inverso será hallar los ángulos correspondientes.'),
('Del ángulo a la trayectoria','Cada instante aporta un par q₁(t), q₂(t) y una posición.',None,'La cinemática no calcula fuerzas ni torque; para eso hace falta la dinámica.','arm_motion','Si modificamos los dos ángulos con el tiempo, la cinemática directa produce una trayectoria de la punta. Esto es una simulación geométrica; no predice fuerzas, motores, precisión mecánica ni seguimiento real.')
]),
'EP086':('BRAZO 2R: CINEMÁTICA INVERSA',[
('¿Qué ángulos alcanzan un punto?','La cinemática inversa obtiene coordenadas articulares desde una posición deseada.',r'f(\mathbf{q})=\mathbf{p}_d','Ejemplo: destino (0,20; 0,15) m con L₁=0,20 m y L₂=0,15 m.','inverse_target','Ahora conocemos el punto que queremos alcanzar y buscamos los dos ángulos que colocan allí la punta. El brazo de dos eslabones puede tener más de una solución para una misma posición.'),
('¿Existe una solución?','Con giro libre ideal, la punta alcanza una corona circular alrededor del origen.',r'|L_1-L_2|\leq\sqrt{x_d^2+y_d^2}\leq L_1+L_2','Alcance geométrico del ejemplo: 0,05 m ≤ r ≤ 0,35 m.','workspace','El radio mínimo es la diferencia absoluta de las longitudes. El máximo, su suma. Para este brazo ideal sin topes ni obstáculos, la región alcanzable es una corona entre cinco y treinta y cinco centímetros.'),
('Resolvé el segundo ángulo','La ley de cosenos relaciona la distancia al origen con las longitudes.',r'c_2=\frac{x_d^2+y_d^2-L_1^2-L_2^2}{2L_1L_2}','q₂=±arccos(c₂), si |c₂|≤1. En el destino de ejemplo c₂=0.','law','La ley del coseno permite calcular el coseno del segundo ángulo. Si el resultado queda dentro de menos uno y uno, podemos obtener dos ramas usando arco coseno positivo y negativo. En nuestro ejemplo el coseno vale cero, por lo que el segundo ángulo es noventa o menos noventa grados.'),
('Resolvé el primer ángulo','La orientación del vector al destino menos el ángulo del triángulo da q₁.',r'q_1=\mathrm{atan2}(y_d,x_d)-\mathrm{atan2}(L_2\sin q_2,L_1+L_2\cos q_2)','Usá la misma rama de q₂ en la expresión de q₁.','branch','Para el primer ángulo, restamos al ángulo del punto objetivo el ángulo interno formado por los dos eslabones. Usamos atan dos para distinguir cuadrantes. La elección de la rama del segundo ángulo condiciona el primero.'),
('Dos configuraciones posibles','En el interior del alcance suelen existir dos ramas para el mismo destino.',None,'Ejemplo: (0°, 90°) o (73,74°, −90°). Misma punta, distinta orientación.','branches','Para el punto de ejemplo, una solución es cero y noventa grados. La otra es setenta y tres coma setenta y cuatro y menos noventa grados. Ambas alcanzan el mismo punto; la orientación del último eslabón es distinta.'),
('Verificá ambas ramas','Aplicá cinemática directa a los ángulos calculados y compará con el objetivo.',None,'Código Python: sign debe ser +1 o -1. Ambas ramas se validan con fk.','ikcode','Podemos implementar la solución analítica con NumPy. El parámetro sign debe ser más uno o menos uno. Comprobamos alcance, calculamos cada rama y usamos la función de cinemática directa para verificar el resultado. Las restricciones mecánicas reales deben comprobarse por separado.')
]),
'EP087':('JACOBIANO Y SINGULARIDADES',[
('¿Cómo se mueve la punta?','El Jacobiano de posición transforma velocidades articulares en velocidad cartesiana.',r'\dot{\mathbf{p}}=J(\mathbf{q})\dot{\mathbf{q}}','En el brazo plano 2R, J es una matriz 2×2 para x,y.','jac_intro','Para relacionar velocidades, derivamos la posición respecto al tiempo. El Jacobiano de posición contiene las derivadas parciales de las componentes horizontal y vertical respecto a cada ángulo. Multiplicar por las velocidades articulares da la velocidad de la punta.'),
('Construí el Jacobiano','Derivá las ecuaciones de cinemática directa respecto a q₁ y q₂.',r'J_{ij}=\frac{\partial p_i}{\partial q_j}','La primera columna corresponde a q₁; la segunda a q₂.','jac_matrix','La primera fila del Jacobiano contiene las derivadas de equis, y la segunda las de ye. Cada columna indica el aporte a la velocidad de un movimiento unitario de una articulación, manteniendo la otra fija.'),
('Ejemplo de velocidad','Evaluá J en q₁=0°, q₂=90° y multiplicá por las velocidades.',r'\dot q_1=0.1,\quad\dot q_2=0.2\ \mathrm{rad/s}','Resultado: vx=−0,045 m/s; vy=0,020 m/s.','velocity','En la configuración del ejemplo, introducimos velocidades de cero coma uno y cero coma dos radianes por segundo. La velocidad calculada en equis es menos cero coma cero cuarenta y cinco y en ye es cero coma cero veinte metros por segundo.'),
('¿Cuándo es singular?','Si el rango de J baja, la punta pierde una dirección instantánea de movimiento.',r'\det J=L_1L_2\sin q_2','Singular cuando q₂=0 o π (mód. 2π). Brazo alineado o plegado.','singular','El determinante del Jacobiano de posición es el producto de las longitudes por el seno del segundo ángulo. Cuando el brazo está completamente extendido o plegado, el determinante vale cero. En esa configuración no se puede generar cualquier dirección instantánea de movimiento.'),
('Trayectoria cartesiana interior','Elegí una ruta de mesa dentro del alcance y conservá una rama no singular.',r'\mathbf{p}(s)=(1-s)\mathbf{p}_A+s\mathbf{p}_B','0 <= s <= 1 (sin unidades); de (0,16; 0,10) a (0,22; 0,08) m.','path','Para una trayectoria de mesa, elegimos un segmento completamente interior al alcance. El parámetro ese, entre cero y uno, no equivale a un tiempo físico. Calculamos la inversa en cada punto usando una misma rama y comprobamos que ninguna de las cien muestras es singular.'),
('Validá la simulación','Recalculá la trayectoria mediante fk y compará contra el camino solicitado.',None,'100 muestras geométricas; no se implementó control físico ni dinámica.','pathcode','Calculamos cien posiciones sobre el segmento y aplicamos la inversa y luego la directa a cada una. La distancia entre posición pedida y calculada es el error geométrico numérico. Esto no mide seguimiento de un robot real ni garantiza restricciones físicas.')
])}
L1,L2=.20,.15
def fk(q):
    a,b=q
    return np.array([L1*np.cos(a)+L2*np.cos(a+b),L1*np.sin(a)+L2*np.sin(a+b)])
def ik(p, sign=1):
    if sign not in (1,-1): raise ValueError('sign debe ser +1 o -1')
    x,y=p;c=(x*x+y*y-L1**2-L2**2)/(2*L1*L2)
    if c < -1-1e-12 or c > 1+1e-12: raise ValueError('fuera de alcance')
    b=sign*np.arccos(np.clip(c,-1,1));a=np.arctan2(y,x)-np.arctan2(L2*np.sin(b),L1+L2*np.cos(b))
    return np.array([a,b])
def jac(q):
    a,b=q
    return np.array([[-L1*np.sin(a)-L2*np.sin(a+b),-L2*np.sin(a+b)],[L1*np.cos(a)+L2*np.cos(a+b), L2*np.cos(a+b)]])
def art(k,u=1):
    im=Image.new('RGB',(1080,1920),BG);d=ImageDraw.Draw(im)
    def graph(cx=510,cy=1000,scale=1900,workspace=False):
        if workspace:
            outer=(L1+L2)*scale;inner=abs(L1-L2)*scale
            d.ellipse((cx-outer,cy-outer,cx+outer,cy+outer),fill=PANEL,outline=CYAN,width=4)
            d.ellipse((cx-inner,cy-inner,cx+inner,cy+inner),fill=BG,outline=AMBER,width=4)
        arrow(d,(cx-365,cy),(cx+380,cy),MUTED,3);arrow(d,(cx,cy+370),(cx,cy-380),MUTED,3)
        txt(d,(cx+385,cy+12),'x',30,MUTED);txt(d,(cx+12,cy-385),'y',30,MUTED)
        return lambda p:(cx+float(p[0])*scale,cy-float(p[1])*scale)
    def dot(p,col=WHITE,r=13):d.ellipse((p[0]-r,p[1]-r,p[0]+r,p[1]+r),fill=col,outline=BG,width=3)
    def arm(q,P,col1=CYAN,col2=AMBER,label=True):
        a,b=q;e=np.array([L1*np.cos(a),L1*np.sin(a)]);p=fk(q)
        A,B,C=P((0,0)),P(e),P(p)
        d.line([A,B],fill=col1,width=24);d.line([B,C],fill=col2,width=23)
        for pt in (A,B,C):dot(pt)
        if label:
            x,y=(A[0]+B[0])/2,(A[1]+B[1])/2;txt(d,(x,y-34),'L₁',32,col1,True,'mm')
            x,y=(B[0]+C[0])/2,(B[1]+C[1])/2;txt(d,(x-35 if abs(B[0]-C[0])<20 else x,y-34),'L₂',32,col2,True,'mm')
        return C
    if k in ('arm_intro','arm_angles','arm_projection','arm_example','arm_motion','inverse_target','law','branch','jac_intro','velocity'):
        P=graph(365,1100,1540)
        q=np.array([.18,.75+.6*u]) if k in ('arm_intro','arm_angles','arm_projection','arm_motion','jac_intro') else np.array([0,np.pi/2])
        if k=='velocity':
            q=np.array([0,np.pi/2]);mid(d,530,'VELOCIDAD EN EL EXTREMO',38,CYAN,True)
        elif k=='arm_projection':mid(d,530,'SUMA DE PROYECCIONES',39,CYAN,True)
        elif k in ('law','branch'):mid(d,530,'TRIÁNGULO GEOMÉTRICO',42,CYAN,True)
        elif k=='arm_angles':mid(d,530,'q₁ ABSOLUTO · q₂ RELATIVO',36,CYAN,True)
        elif k=='inverse_target':mid(d,530,'DESTINO CONOCIDO',42,CYAN,True)
        elif k=='arm_motion':mid(d,530,'SECUENCIA DE POSICIONES',38,CYAN,True)
        elif k=='arm_example':mid(d,530,'EJEMPLO: q₁=0°, q₂=90°',37,CYAN,True)
        else:mid(d,530,'MODELO PLANO 2R',42,CYAN,True)
        p=arm(q,P)
        if k in ('arm_example','arm_projection','inverse_target'):
            x,y=p;b=P((fk(q)[0],0));a=P((0,fk(q)[1]))
            d.line([p,b],fill=MUTED,width=4);d.line([p,a],fill=MUTED,width=4)
            txt(d,(p[0]+15,p[1]-34),'P(x,y)',31,WHITE,True)
        if k in ('law','branch'):
            d.line([P((0,0)),p],fill=WHITE,width=4)
            txt(d,(p[0]-100,p[1]-50),'r=0,25 m',31,WHITE,True)
        if k=='arm_angles':
            def arc_angle(center,rad,start,end,col):
                pts=[(center[0]+rad*math.cos(a), center[1]-rad*math.sin(a)) for a in np.linspace(start,end,30)]
                d.line(pts,fill=col,width=5);arrow(d,pts[-2],pts[-1],col,4)
            a,b=q
            A=P((0,0));B=P((L1*math.cos(a),L1*math.sin(a)))
            d.line([B,(B[0]+160*math.cos(a),B[1]-160*math.sin(a))],fill=MUTED,width=4)
            arc_angle(A,105,0,a,CYAN);arc_angle(B,105,a,a+b,AMBER)
            txt(d,(A[0]+126,A[1]+20),'q₁',32,CYAN,True);txt(d,(B[0]+118,B[1]-78),'q₂',32,AMBER,True)
            mid(d,1310,'L₁ = 0,20 m    L₂ = 0,15 m',32,MUTED)
        elif k=='velocity':
            arrow(d,p,(p[0]-180,p[1]-80),AMBER,7);txt(d,(p[0]-185,p[1]-120),'v',35,AMBER,True)
            mid(d,1290,'v = (−0,045; 0,020) m/s',35,WHITE,True)
        elif k=='arm_motion':
            qs=[(.18,.75+.6*t) for t in np.linspace(0,u,20)];d.line([P(fk(q)) for q in qs],fill=WHITE,width=5)
            mid(d,1300,'Trayectoria geométrica simulada',33,MUTED)
        elif k=='jac_intro':
            arrow(d,p,(p[0]-115,p[1]-90),AMBER,7);mid(d,1300,'Velocidad de la punta',33,MUTED)
        elif k=='law':mid(d,1300,'c₂=0 → dos ramas ±90°',35,AMBER,True)
        elif k=='branch':mid(d,1300,'atan2 conserva cuadrantes',35,AMBER,True)
        elif k in ('arm_example','inverse_target'):mid(d,1300,'P=(0,20; 0,15) m',38,WHITE,True)
    elif k=='workspace':
        mid(d,530,'ESPACIO DE TRABAJO IDEAL',40,CYAN,True)
        P=graph(512,945,1060,True);arm([.6,1.6],P)
        mid(d,1380,'0,05 m ≤ r ≤ 0,35 m',34,AMBER,True)
    elif k=='branches':
        mid(d,530,'DOS RAMAS · UN DESTINO',42,CYAN,True);P=graph(365,1025,1540)
        arm(ik([.2,.15],1),P,CYAN,CYAN,False);p=arm(ik([.2,.15],-1),P,AMBER,AMBER,False);dot(p,WHITE,18)
        mid(d,1260,'Rama + : (0°, 90°)',36,CYAN,True);mid(d,1330,'Rama − : (73,74°, −90°)',36,AMBER,True)
    elif k=='arm_code':
        code(d,['import numpy as np','L1,L2=0.20,0.15','def fk(q):','    a,b=q','    x=L1*np.cos(a)+L2*np.cos(a+b)','    y=L1*np.sin(a)+L2*np.sin(a+b)','    return np.array([x,y])','q=np.deg2rad([0,90])','print(fk(q))'],'Python / cinemática directa',545,30)
        mid(d,1160,'Salida: [0.20 0.15] m',38,CYAN,True);mid(d,1230,'Ángulos en radianes',31,MUTED)
    elif k=='ikcode':
        code(d,['def ik(p,sign=1):','    if sign not in (1,-1):','        raise ValueError("sign")','    x,y=p','    c=(x*x+y*y-L1**2-L2**2)','    c=c/(2*L1*L2)','    if abs(c)>1+1e-12:','        raise ValueError("alcance")','    b=sign*np.arccos(np.clip(c,-1,1))','    a=np.arctan2(y,x)-np.arctan2(','      L2*np.sin(b),L1+L2*np.cos(b))','    return np.array([a,b])'],'Python / continuación de fk',520,26)
        code(d,['print(fk(ik([.20,.15], 1)))','print(fk(ik([.20,.15], -1)))'],'Verificar ambas ramas',1090,27);mid(d,1325,'Ambas: [0.20 0.15] m',32,CYAN,True)
    elif k=='jac_matrix':
        mid(d,550,'MATRIZ J(q)',43,CYAN,True)
        # explicit terms, readable as four entries, c12/s12 aliases
        for i,row in enumerate([[-1,-1],[1,1]]):
            for j,_ in enumerate(row):box(d,(120+j*405,720+i*210,505+j*405,910+i*210),CYAN if (i*2+j)<int(4*u) else GRID)
        expr=[r'-L_1s_1-L_2s_{12}',r'-L_2s_{12}',r'L_1c_1+L_2c_{12}',r'L_2c_{12}']
        for j,e in enumerate(expr):
            x=130+(j%2)*405;y=740+(j//2)*210;place_formula(im,e,(x,y,x+365,y+150))
        mid(d,1190,'s₁=sin q₁   c₁=cos q₁',35,WHITE);mid(d,1260,'s₁₂=sin(q₁+q₂)   c₁₂=cos(q₁+q₂)',30,MUTED)
    elif k=='singular':
        mid(d,530,'PÉRDIDA DE MOVILIDAD',40,CYAN,True);P=graph(315,1040,1580)
        p=arm([0,0],P,CYAN,AMBER,False)
        arrow(d,p,(p[0],p[1]-170),AMBER,7);arrow(d,p,(p[0],p[1]+170),AMBER,7)
        place_formula(im,r'v_y',tuple(map(int,(p[0]-110,p[1]-245,p[0]-30,p[1]-195))));place_formula(im,r'v_x=0',tuple(map(int,(p[0]-235,p[1]+50,p[0]-90,p[1]+100))))
        mid(d,1460,'Extendido horizontal: solo velocidad transversal',25,MUTED)
    elif k=='path':
        mid(d,530,'SEGMENTO INTERIOR AL ALCANCE',37,CYAN,True);P=graph(340,1060,1550)
        A=np.array([.16,.10]);B=np.array([.22,.08]);d.line([P(A),P(B)],fill=AMBER,width=7)
        p=(1-u)*A+u*B;arm(ik(p),P,label=False);dot(P(A),WHITE);dot(P(B),WHITE)
        txt(d,(440,1160),"L₁",30,CYAN,True);txt(d,(590,1000),"L₂",30,AMBER,True)
        txt(d,(P(A)[0]-10,P(A)[1]-55),'A',32,WHITE,True);txt(d,(P(B)[0]+10,P(B)[1]+15),'B',32,WHITE,True)
        mid(d,1300,'Misma rama q₂>0 en todo el tramo',34,MUTED)
    elif k=='pathcode':
        code(d,['A=np.array([.16,.10])','B=np.array([.22,.08])','P=np.linspace(A,B,100)','Q=np.array([ik(p) for p in P])','R=np.array([fk(q) for q in Q])','err=np.linalg.norm(R-P,axis=1)','print(err.max())'],'Python / usa fk e ik anteriores',550,30)
        mid(d,1080,'Error geométrico máximo < 10⁻¹² m',36,CYAN,True)
        mid(d,1160,'No representa precisión física',33,AMBER,True)
    else:raise ValueError(k)
    return im
CS={'CS032':[
('Cinemática directa 2R','01 / Modelo plano',[
('COORDENADAS',r'\mathbf{q}=(q_1,q_2),\quad\phi=q_1+q_2','q₁ desde x; q₂ respecto al eslabón 1. Longitudes L₁, L₂.'),
('POSICIÓN EN X',r'x=L_1\cos q_1+L_2\cos(q_1+q_2)','Proyección horizontal de ambos eslabones.'),
('POSICIÓN EN Y',r'y=L_1\sin q_1+L_2\sin(q_1+q_2)','L₁=0,20 m, L₂=0,15 m, q=(0°,90°) → p=(0,20;0,15) m.')],'Cinemática de posición, no dinámica ni cálculo de torque.'),
('Cinemática inversa 2R','02 / Resolver ambas ramas',[
('ALCANCE IDEAL',r'|L_1-L_2|\leq r\leq L_1+L_2,\quad r=\sqrt{x_d^2+y_d^2}','Giro libre ideal: 0,05 m ≤ r ≤ 0,35 m.'),
('SEGUNDO ÁNGULO',r'c_2=\frac{r^2-L_1^2-L_2^2}{2L_1L_2},\quad q_2=\pm\arccos(c_2)','Si |c₂|>1, no existe solución geométrica real.'),
('PRIMER ÁNGULO',r'q_1=\mathrm{atan2}(y_d,x_d)-\mathrm{atan2}(L_2\sin q_2,L_1+L_2\cos q_2)','Para p=(0,20;0,15): ramas (0°,90°) y (73,74°,−90°).')],'Validá con directa; verificar topes mecánicos y colisiones por separado.'),
('Jacobiano de posición','03 / Velocidades',[
('RELACIÓN',r'\dot{\mathbf{p}}=J(\mathbf{q})\dot{\mathbf{q}},\quad J_{ij}=\partial p_i/\partial q_j','J 2×2, p=(x,y). Las columnas son aportes de cada articulación.'),
('DETERMINANTE',r'\det J=L_1L_2\sin q_2','Singular en q₂=0 o π módulo 2π. No todas las velocidades de punta son alcanzables.'),
('EJEMPLO',r'\dot q_1=.1,\quad\dot q_2=.2\ \mathrm{rad/s}','q=(0°,90°) → v=(−0,045;0,020) m/s.')],'Para invertir J, comprobar singularidad y condicionamiento.'),
('Trayectoria y validación','04 / Procedimiento simulado',[
('CAMINO',r'\mathbf{p}(s)=(1-s)\mathbf{p}_A+s\mathbf{p}_B','0 <= s <= 1; parámetro adimensional. Todo el segmento dentro del alcance.'),
('INVERSA EN CADA MUESTRA',r'\mathbf{q}(s)=\mathrm{IK}(\mathbf{p}(s))','Conservar rama y analizar det J; respetar límites físicos si existen.'),
('ERROR GEOMÉTRICO',r'e=\max_i\Vert\mathrm{FK}(\mathbf{q}(s_i))-\mathbf{p}(s_i)\Vert_2','100 muestras simuladas de A=(0,16;0,10) a B=(0,22;0,08) m.')],'Una simulación geométrica no valida control, motores ni exactitud mecánica.')
]}
