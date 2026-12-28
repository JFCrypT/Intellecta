from pathlib import Path
import sys,json,hashlib,math,os
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT))
os.environ.setdefault('INTELLECTA_FONT_DIR','/usr/share/fonts/truetype/artifacts/inter')
os.environ.setdefault('MPLCONFIGDIR',str(ROOT/'build/cache'))
from PIL import Image,ImageDraw
from src.produccion.revision_didactica import compose,font,place_formula,BG,PANEL,GRID,WHITE,MUTED,CYAN,AMBER
from cheatsheets import style as cs
D={
'EP082':('DEL SILICIO AL MICROCHIP',[
('¿Por qué se usa silicio?','El silicio semiconductor permite modificar la conducción eléctrica.',r'\sigma=q(n\mu_n+p\mu_p)','La conductividad depende de electrones, huecos y sus movilidades.','carriers','El silicio es un semiconductor. La conductividad, en el modelo de deriva de bajo campo, depende de la carga elemental, de las densidades de electrones y huecos y de sus respectivas movilidades.'),
('Dopaje: tipos n y p','Introducir átomos donadores o aceptores cambia los portadores mayoritarios.',r'n>p\;\mathrm{(tipo\ n)}\qquad p>n\;\mathrm{(tipo\ p)}','Fósforo: donador. Boro: aceptor. El material no queda globalmente cargado.','doping','En silicio dopado con fósforo se favorecen los electrones libres; con boro, los huecos. Los iones fijos tienen carga opuesta a los portadores correspondientes, conservando la neutralidad global en regiones homogéneas.'),
('Del cristal a la oblea','En CMOS de silicio se emplean típicamente obleas de silicio monocristalino.',r'D=300\;\mathrm{mm}\quad A=\pi(150)^2','Área circular ideal ≈ 70 686 mm². El área útil real es menor.','wafer','En la fabricación CMOS de silicio, se purifica el silicio, se obtiene un lingote monocristalino y se corta en obleas que se pulen. Existen otros tipos de obleas y sustratos. Una oblea de trescientos milímetros de diámetro tiene un área circular ideal cercana a setenta mil seiscientos ochenta y seis milímetros cuadrados, antes de descontar bordes y otras exclusiones.'),
('Construí patrones por capas','La fabricación alterna deposición, litografía, grabado y otros procesos.',None,'Esquema simplificado: cada capa puede requerir varias operaciones y máscaras.','process','Sobre la oblea se depositan películas, se recubren con un material fotosensible, se transfieren patrones y se graba o modifica el material. También se implanta dopante y se realizan muchos pasos adicionales según la etapa de fabricación.'),
('Conectá los transistores','Las interconexiones metálicas y vías conectan dispositivos en el circuito.',None,'Las capas de metal se separan por aislantes y se enlazan mediante vías.','metal','Tras construir los dispositivos, se forman niveles metálicos que los conectan mediante vías verticales en materiales aislantes. En este corte simplificado de interconexiones, o BEOL, vemos los niveles metálicos y las vías; los contactos a transistores no están detallados.'),
('De la oblea al encapsulado','Los dies se separan, se encapsulan y se someten a pruebas.',r'Y=\frac{N_{buenos}}{N_{evaluados}}\times100\%','Ejemplo hipotético: 90 dies válidos de 100 evaluados → rendimiento 90 %.','package','En la oblea hay múltiples copias de circuitos. Se evalúan, se separan los dies, se encapsulan según la aplicación y se realizan pruebas adicionales. Si en una etapa se evalúan cien dies y noventa resultan buenos, el rendimiento de esa etapa es noventa por ciento.')
]),
'EP083':('LITOGRAFÍA DUV Y EUV',[
('Imprimir a escala nanométrica','La litografía transfiere un patrón óptico a un material fotosensible.',None,'Máscara → óptica → fotoresist sobre la oblea; después se revela.','expose','Un sistema de litografía proyecta el patrón de una máscara sobre el material fotosensible depositado en la oblea. Este esquema corresponde a DUV por transmisión; en EUV se emplea óptica reflectiva. En un material de tono positivo, las zonas expuestas pueden eliminarse al revelar.'),
('De la máscara al material','El patrón del resist permite modificar las zonas que quedaron abiertas.',None,'Ejemplo de resist positivo: se eliminan zonas expuestas y se graba el material.','etch','Tras exposición y revelado de un resist positivo, quedan zonas abiertas donde puede grabarse la película subyacente. Se retira el resist restante después del grabado. El proceso real depende de la capa y sus materiales.'),
('DUV: ultravioleta profundo','DUV usa fuentes UV; en litografía ArF la longitud de onda es 193 nm.',r'\lambda_{ArF}=193\;\mathrm{nm}','Lentes refractivas; inmersión óptica permite NA de hasta 1,35 en sistemas ASML.','duv','La litografía DUV con fuente de fluoruro de argón usa luz de ciento noventa y tres nanómetros. En los equipos de inmersión, una capa de agua aumenta la apertura numérica alcanzable entre la lente y la oblea.'),
('EUV: ultravioleta extremo','EUV usa luz de 13,5 nm y óptica reflectiva en vacío.',r'\lambda_{EUV}=13.5\;\mathrm{nm}','ASML: NA 0,33 en NXE y 0,55 en High-NA EUV.','euv','En EUV la luz es fuertemente absorbida por muchos materiales, por eso se utiliza una máscara reflectiva, espejos multicapa y vacío. Con la longitud de onda de trece coma cinco nanómetros se pueden imprimir características más pequeñas.'),
('Resolución: criterio de Rayleigh','El tamaño crítico depende de la longitud de onda, la apertura y el proceso.',r'CD=k_1\frac{\lambda}{NA}','Ejemplo ilustrativo k₁=0,33: DUV ≈47,18 nm; EUV NA 0,33 ≈13,50 nm.','rayleigh','El criterio de Rayleigh relaciona la dimensión crítica con la longitud de onda, la apertura numérica y un factor de proceso k uno. Si tomamos un mismo k uno de cero coma treinta y tres como ejercicio, la combinación DUV de ciento noventa y tres nanómetros y apertura uno coma treinta y cinco da cuarenta y siete coma dieciocho nanómetros. En EUV con apertura cero coma treinta y tres resultan trece coma cinco.'),
('Mayor apertura, menor CD','Con λ y k₁ constantes, incrementar NA reduce la dimensión crítica calculada.',r'CD=0.33\cdot\frac{13.5}{0.55}=8.1\;\mathrm{nm}','Ejemplo nominal; ASML anuncia resolución 8 nm para High-NA. No equivale al nodo.','highna','Para EUV con apertura cero coma cincuenta y cinco y el mismo factor de proceso ilustrativo, obtenemos ocho coma uno nanómetros. ASML declara ocho nanómetros de resolución nominal para su familia High-NA. El nombre comercial de un nodo no equivale a esa resolución ni a una dimensión universal.')
]),
'EP084':('MOSFET PLANAR, FINFET Y GAAFET',[
('El transistor controla corriente','Un MOSFET usa un campo eléctrico de compuerta para controlar el canal.',r'V_{GS}>V_{TH},\quad 0<V_{DS}<V_{GS}-V_{TH}','nMOS de enriquecimiento: electrones S→D; corriente convencional I_D de D→S.','mos','Un MOSFET es un transistor de efecto de campo con compuerta aislada. En el nMOS de enriquecimiento idealizado, si la tensión compuerta-fuente supera el umbral, se forma un canal de inversión. Para el canal continuo dibujado usamos la región lineal: cero menor que VDS, menor que VGS menos VTH. Los electrones se desplazan de fuente a drenador, mientras la corriente convencional de drenador circula en dirección contraria. Sin diferencia de potencial drenador-fuente no hay corriente neta de drenador en este modelo.'),
('MOSFET planar','La compuerta está sobre una superficie plana del canal.',None,'Al reducir la longitud de canal, los efectos de canal corto cobran importancia.','planar','El MOSFET planar tiene una región de canal bajo la compuerta. La compuerta domina principalmente desde la cara superior. Al acortar mucho el canal, el drenador afecta más el potencial interno y aumenta el desafío electrostático.'),
('FinFET: canal en aleta','El canal forma una aleta vertical; la compuerta lo controla por tres caras.',None,'El control electrostático mejora frente a una geometría planar comparable.','fin','La aleta de silicio se eleva con respecto al sustrato. La compuerta rodea los laterales y la parte superior a través de un dieléctrico aislante. Esto mejora el control electrostático del canal.'),
('GAAFET: rodeá el canal','La compuerta de un transistor GAA rodea toda la sección del canal.',None,'En nanosheets apiladas, varias hojas de silicio forman canales en paralelo.','gaa','En un transistor gate-all-around, la compuerta rodea completamente cada canal, aislada por el dieléctrico. Una realización consiste en nanosheets horizontales apiladas que aumentan el ancho efectivo por área ocupada.'),
('Compará las arquitecturas','La geometría modifica el control del canal y el diseño de la celda.',None,'Planar: superior. FinFET: tres caras. GAA: todo el perímetro.','compare','Comparar las secciones ayuda a comprender por qué rodear el canal mejora su control. No permite asignar directamente una velocidad o consumo sin conocer materiales, dimensiones, polarización y circuito.'),
('¿Qué significa el nodo de 2 nm?','El nodo identifica una generación de tecnología de fabricación.',None,'Pitch de compuertas, pitch metálico y longitud de canal son métricas distintas.','node','Hoy el nombre de un nodo no es una dimensión física única. Para comparar tecnologías hay que examinar métricas concretas como longitud de canal, distancias repetitivas entre compuertas e interconexiones, densidad y rendimiento medido en condiciones comparables.')
])}
CS=[
('Silicio, dopaje y obleas','01 / Fundamentos de semiconductores',[
('CONDUCTIVIDAD',r'\sigma=q(n\mu_n+p\mu_p)','Modelo de deriva: n, p densidades; μn, μp movilidades.'),('DOPAJE',r'n>p\;(n)\qquad p>n\;(p)','Fósforo donador, boro aceptor en Si; portadores mayoritarios.'),('OBLEA',r'A=\pi(D/2)^2','D=300 mm: área circular ideal ≈70 686 mm²; útil menor.')],'La conductividad depende también de temperatura y movilidad.'),
('Fabricación por capas','02 / Procesos e interconexión',[
('PATRÓN',r'\mathrm{Deposicion}\to\mathrm{litografia}\to\mathrm{grabado}','Fotoresist, exposición y revelado; se repiten procesos según capa.'),('INTERCONEXIONES',r'\mathrm{metal}\;\leftrightarrow\;\mathrm{vias}','Niveles separados por dieléctricos; vías para conexiones verticales.'),('TEST Y RENDIMIENTO',r'Y=100\frac{N_{buenos}}{N_{evaluados}}','Ejemplo hipotético: 90 de 100 dies válidos, Y=90 %.')],'La oblea es evaluada y cortada; los dies se encapsulan y vuelven a probar.'),
('DUV y EUV: resolución','03 / Criterio de Rayleigh',[
('DIMENSIÓN CRÍTICA',r'CD=k_1\lambda/NA','λ: longitud de onda; NA: apertura numérica; k₁: factor del proceso.'),('DUV ArF',r'\lambda=193\;\mathrm{nm}\quad NA=1.35','Con k₁=0,33, CD≈47,18 nm. Ejemplo de inmersión.'),('EUV / HIGH-NA',r'\lambda=13.5\;\mathrm{nm}\quad NA=0.33,0.55','Mismo k₁: CD=13,5 y 8,1 nm. Ejercicio, no medición.')],'Resolución de litografía ≠ nombre del nodo. ASML declara 8 nm para High-NA.'),
('Arquitecturas MOSFET','04 / Control electrostático',[
('PLANAR',r'\mathrm{gate}\;\mathrm{sobre}\;\mathrm{canal}','Compuerta aislada en la cara superior; efecto de campo.'),('FINFET',r'\mathrm{gate}\;\mathrm{en}\;3\;\mathrm{caras}','Canal en aleta; compuerta por laterales y cara superior.'),('GAAFET',r'\mathrm{gate}\;\mathrm{rodea}\;\mathrm{canal}','Compuerta rodea cada nanosheet; dieléctrico entre gate y canal.')],'El nodo es una generación de proceso, no una medida universal.')
]
def tx(d,x,y,s,n=33,c=WHITE,b=False,anchor='mt'):
    f=font(n,b);assert f.getlength(s)<900,(s,f.getlength(s))
    d.text((x,y),s,font=f,fill=c,anchor=anchor)
def mid(d,y,s,n=33,c=WHITE,b=False):tx(d,510,y,s,n,c,b)
def box(d,rect,col=GRID):d.rounded_rectangle(rect,20,fill=PANEL,outline=col,width=4)
def ar(d,a,b,col=CYAN):
    d.line((a,b),fill=col,width=6);q=math.atan2(b[1]-a[1],b[0]-a[0]);d.polygon((b,(b[0]-20*math.cos(q-.5),b[1]-20*math.sin(q-.5)),(b[0]-20*math.cos(q+.5),b[1]-20*math.sin(q+.5))),fill=col)
def dim(d,a,b,t,off=(0,-45)):ar(d,a,b,AMBER);ar(d,b,a,AMBER);tx(d,(a[0]+b[0])//2+off[0],(a[1]+b[1])//2+off[1],t,28,AMBER,True)
def flow(d,rows):
    for i,(title,sub) in enumerate(rows):
        y=535+i*210;box(d,(130,y,890,y+162),CYAN if i==len(rows)-1 else GRID)
        mid(d,y+22,title,35,CYAN,True);mid(d,y+85,sub,29)
        if i<len(rows)-1:ar(d,(510,y+162),(510,y+205))
SI='#247a86';GATE='#f3b85a';OX='#f5f2e9';SUB='#154253';MET='#778fbc';RES='#9269ac'
def slab(d,x,y,w,h,col):d.rectangle((x,y,x+w,y+h),fill=col,outline=BG,width=3)
def cross(d,k,x,y,s=1):
    # cross-section normal to direction of channel; not fabricated dimensions.
    def rect(a,b,c,e,f):slab(d,x+int(a*s),y+int(b*s),int(c*s),int(e*s),f)
    rect(0,255,280,68,SUB)
    if k=='planar':
        rect(65,212,150,43,SI);rect(55,196,170,16,OX);rect(50,130,180,66,GATE)
    elif k=='fin':
        rect(95,90,90,165,SI);rect(80,75,15,180,OX);rect(185,75,15,180,OX);rect(95,75,90,15,OX)
        rect(42,35,38,220,GATE);rect(200,35,38,220,GATE);rect(80,35,120,40,GATE)
    elif k=='gaa':
        rect(40,24,200,220,GATE)
        for j in range(3):
            rect(65,40+j*69,150,50,OX);rect(79,54+j*69,122,22,SI)
def legend(d,y=1280):
    for x,c,t in [(130,SI,'Canal Si'),(385,OX,'Dieléctrico'),(690,GATE,'Gate')]:
        d.rounded_rectangle((x,y,x+25,y+25),4,fill=c);tx(d,x+37,y,t,29,WHITE,False,'lt')
def art(k):
    im=Image.new('RGB',(1080,1920),BG);d=ImageDraw.Draw(im)
    if k=='carriers':
        for y,title,col,sign in [(660,'Electrones libres',CYAN,'−'),(980,'Huecos',AMBER,'+')]:
            box(d,(125,y,895,y+260),col);mid(d,y+25,title,38,col,True)
            for j in range(5):
                x=220+j*145;d.ellipse((x-42,y+118,x+42,y+202),fill=col if sign=='−' else BG,outline=col,width=5);tx(d,x,y+129,sign,48,BG if sign=='−' else col,True)
            ar(d,(805,y+225),(205,y+225),col) if sign=='−' else ar(d,(205,y+225),(805,y+225),col)
        mid(d,570,'Campo eléctrico E hacia la derecha',33,CYAN,True);mid(d,1325,'Deriva: electrones y huecos opuestos',29,MUTED)
    elif k=='doping':
        for x,title,col,atom,carrier,ion in [(100,'TIPO n',CYAN,'P','e−','+'),(530,'TIPO p',AMBER,'B','h+','−')]:
            box(d,(x,650,x+400,1190),col);tx(d,x+200,675,title,42,col,True)
            d.ellipse((x+150,790,x+250,890),fill=GRID,outline=WHITE,width=4);tx(d,x+200,809,atom,43,WHITE,True)
            tx(d,x+200,900,'Ion fijo '+ion,32,MUTED,True)
            ar(d,(x+200,953),(x+200,1030),col);d.ellipse((x+154,1035,x+246,1127),fill=col if carrier=='e−' else BG,outline=col,width=4);tx(d,x+200,1053,carrier,37,BG if carrier=='e−' else col,True)
        mid(d,1280,'Representación de dopaje ionizado',30,MUTED)
    elif k=='wafer':
        # wafer circle with only fully contained squares
        cx,cy,R=510,920,270;d.ellipse((cx-R,cy-R,cx+R,cy+R),fill='#164859',outline=CYAN,width=5)
        for i in range(-4,4):
            for j in range(-4,4):
                coords=(cx+i*60,cy+j*60,cx+(i+1)*60,cy+(j+1)*60)
                if all((xx-cx)**2+(yy-cy)**2<(R-10)**2 for xx in (coords[0],coords[2]) for yy in (coords[1],coords[3])):d.rectangle(coords,outline=GRID,width=3,fill=SI if (i+j)%3==0 else PANEL)
        dim(d,(cx-R,1250),(cx+R,1250),'300 mm')
        mid(d,560,'OBLEA / DIES NO A ESCALA',34,CYAN,True);mid(d,1340,'Área ideal, sin pérdidas por borde',31,MUTED)
    elif k=='process':
        flow(d,[('DEPOSICIÓN','Películas delgadas'),('FOTORESIST Y LITOGRAFÍA','Exposición y revelado'),('GRABADO / IMPLANTE','Transferencia o modificación'),('REPETICIÓN','Nuevas capas y metrología')])
    elif k=='metal':
        x,y,w=140,720,740
        for j in range(3):slab(d,x,y+j*180,w,180,'#334b5d')
        for j,(yy,runs) in enumerate([(760,[(170,480),(570,850)]),(940,[(170,340),(450,850)]),(1120,[(170,690),(750,850)])]):
            for xa,xb in runs:slab(d,xa,yy,xb-xa,48,MET)
        for xx,yy in [(260,808),(600,808),(510,988),(800,988)]:slab(d,xx,yy,45,132,AMBER)
        slab(d,x,1260,w,80,SUB);slab(d,330,1230,100,30,SI);slab(d,660,1230,100,30,SI)
        mid(d,560,'CORTE BEOL SIMPLIFICADO',35,CYAN,True);mid(d,625,'Metal (azul)  ·  Vías (dorado)',32,WHITE,True);mid(d,1380,'Contactos a dispositivos no detallados',30,MUTED)
    elif k=='package':
        box(d,(135,650,885,1025));mid(d,675,'TEST DE DIES (EJEMPLO)',35,CYAN,True)
        for j in range(10):
            for i in range(10):
                x=300+i*42;y=733+j*25;d.rectangle((x,y,x+34,y+20),fill=AMBER if (i+j)%10==0 else CYAN)
        mid(d,1010,'90 válidos / 100 evaluados',32)
        ar(d,(510,1080),(510,1150));box(d,(220,1170,800,1380),CYAN);d.rectangle((420,1210,600,1290),fill=SI,outline=AMBER,width=4);mid(d,1315,'Encapsulado y prueba final',30)
    elif k=='expose':
        mid(d,560,'ESQUEMA DUV / TRANSMISIÓN',35,CYAN,True)
        slab(d,170,700,680,42,GRID)
        for x in (170,420,670):slab(d,x,700,180,42,AMBER)
        tx(d,510,645,'Máscara (aberturas)',30,WHITE,True)
        for x in (385,635):ar(d,(x,760),(x,860),AMBER)
        d.ellipse((250,860,770,970),fill='#526d92',outline=CYAN,width=4)
        for x in (385,635):ar(d,(x,975),(510+(x-510)//2,1140),AMBER)
        slab(d,210,1140,600,32,RES);slab(d,210,1172,600,55,SI);slab(d,210,1227,600,60,SUB)
        mid(d,1320,'Fotoresist sobre película y oblea',31,WHITE,True)
    elif k=='etch':
        mid(d,550,'RESIST POSITIVO / ESQUEMA',36,CYAN,True)
        for j,(name,resist,film) in enumerate([('1 · Exposición',True,False),('2 · Revelado',False,False),('3 · Grabado y retiro',False,True)]):
            y=700+j*235;tx(d,145,y-55,name,32,WHITE,True,'lt');slab(d,145,y+75,730,55,SUB)
            if film:
                for x in (145,440,735):slab(d,x,y+30,140,45,SI)
            else:slab(d,145,y+30,730,45,SI)
            if j==0:
                slab(d,145,y,730,30,RES)
                for x in (320,615):ar(d,(x,y-45),(x,y-5),AMBER)
            elif j==1:
                for x in (145,440,735):slab(d,x,y,140,30,RES)
        mid(d,1390,'Resist violeta · película turquesa · Si azul',28,MUTED)
    elif k in ('duv','euv'):
        if k=='duv':
            mid(d,540,'ArF 193 nm / inmersión',38,CYAN,True)
            box(d,(330,635,690,720),GRID);mid(d,654,'Máscara transmisiva',30)
            for x in (420,510,600):ar(d,(x,730),(x,815),AMBER)
            d.ellipse((310,830,710,970),fill='#526d92',outline=CYAN,width=4)
            for x in (420,510,600):ar(d,(x,980),(510+(x-510)//3,1120),AMBER)
            slab(d,310,1120,400,35,'#285dba');slab(d,310,1155,400,60,SUB);mid(d,1240,'Agua de inmersión sobre la oblea',31,WHITE,True)
        else:
            mid(d,540,'EUV 13,5 nm / vacío',38,CYAN,True)
            # reflected path (simplified); arrows change direction at each mirror
            pts=[(180,720),(415,670),(780,880),(410,1035),(660,1160)]
            for a,b in zip(pts,pts[1:]):ar(d,a,b,AMBER)
            for x,y,ang in [(415,670,-15),(780,880,55),(410,1035,-40)]:
                a=math.radians(ang);dx=100*math.cos(a);dy=100*math.sin(a);d.line((x-dx,y-dy,x+dx,y+dy),fill=CYAN,width=18)
            tx(d,180,640,'Fuente',31,CYAN,True);tx(d,430,600,'Máscara',31,WHITE,True);tx(d,815,940,'Espejos',31,WHITE,True)
            slab(d,520,1185,290,50,SUB);mid(d,1315,'Óptica reflectiva (ruta conceptual)',31,MUTED)
    elif k in ('rayleigh','highna'):
        rows=[('DUV · NA 1,35',47.1777777778,AMBER),('EUV · NA 0,33',13.5,CYAN),('High-NA · 0,55',8.1,'#6ac7f8')]
        mid(d,540,'CD CALCULADO CON k₁ = 0,33',35,CYAN,True)
        for i,(s,val,col) in enumerate(rows if k=='highna' else rows[:2]):
            y=650+i*215;tx(d,135,y,s,35,WHITE,True,'lt');box(d,(135,y+55,885,y+122));d.rounded_rectangle((135,y+55,135+int(750*val/47.1777777778),y+122),12,fill=col);tx(d,135,y+130,f'{val:.2f} nm',35,col,True,'lt')
        mid(d,1340,'Ejercicio con k₁ constante; no benchmark',29,MUTED);
        if k=='rayleigh':mid(d,1180,'Misma hipótesis de proceso; cambia λ y NA',29,WHITE,True)
    elif k=='mos':
        slab(d,155,875,710,290,SUB)
        slab(d,210,875,180,100,SI);slab(d,630,875,180,100,SI);slab(d,390,875,240,32,CYAN)
        slab(d,360,845,300,30,OX);slab(d,360,770,300,75,GATE)
        for x,label in [(300,'S'),(510,'G'),(720,'D')]:
            d.line((x,690,x,770 if label=='G' else 875),fill=WHITE,width=5);tx(d,x,630,label,44,WHITE,True)
        ar(d,(600,891),(420,891),AMBER);mid(d,1190,'I_D convencional: D → S',35,AMBER,True);mid(d,1260,'Electrones: S → D',34,CYAN,True);mid(d,1340,'S: fuente · G: gate · D: drenador',29,MUTED)
    elif k in ('planar','fin','gaa'):
        mid(d,555,'CORTE TRANSVERSAL AL CANAL',34,CYAN,True);cross(d,k,230,680,2.0)
        mid(d,1390,{'planar':'Una cara dominante de control','fin':'Tres caras de control','gaa':'Canal rodeado por la compuerta'}[k],32,MUTED);legend(d,1330)
    elif k=='compare':
        for x,k2,name in [(105,'planar','Planar'),(385,'fin','FinFET'),(665,'gaa','GAA')]:
            tx(d,x+125,630,name,34,CYAN,True);cross(d,k2,x,755,.88)
        legend(d,1120);mid(d,1230,'Cortes conceptuales, no a escala',33,WHITE,True);mid(d,1310,'Mayor control electrostático del canal',31,CYAN)
    elif k=='node':
        mid(d,545,'NODO ≠ DIMENSIÓN ÚNICA',39,CYAN,True)
        # top-view schematic of repeating gates over an active area
        slab(d,145,800,730,130,SI)
        for x in (255,475,695):slab(d,x,730,90,270,GATE)
        dim(d,(300,675),(520,675),'Pitch entre gates')
        dim(d,(475,1080),(565,1080),'L de gate')
        mid(d,1180,'Distancia repetitiva ≠ longitud de gate',31,WHITE,True)
        mid(d,1280,'Compará métricas concretas, no nombres',31,MUTED)
    else:raise ValueError(k)
    return im

def frame(ep,i):
    topic,rows=D[ep];a,b,c,e,k,_=rows[i-1]
    return compose(art(k),topic,dict(title=a,definition=b,formula=c or '',application=e),i,len(rows),ep)
def card(i):
    a,b,rows,end=CS[i-1];im,d=cs.page('CS031',a,b,i,len(CS),'MICROCHIPS')
    for j,(title,formula,desc) in enumerate(rows):
        y=260+j*260;cs.box(d,(60,y,1020,y+233),title);place_formula(im,formula,(90,y+62,990,y+138));assert cs.wrapped(d,(90,y+155),desc,900,26,cs.MUTED)<y+235
    assert cs.wrapped(d,(77,1070),end,935,32,cs.TEAL,True)<1260
    return im
