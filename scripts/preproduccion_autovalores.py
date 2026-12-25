"""Intellecta: ciclo de autovalores y rotación de cónicas, fotogramas v1.0."""
from pathlib import Path
import os,sys,json,hashlib,math
import numpy as np
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from src.produccion.revision_didactica import compose,font,place_formula,BG,PANEL,GRID,WHITE,MUTED,CYAN,AMBER
from cheatsheets import style as cs
OUT=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else ROOT/'build/AUTOVALORES_v1.0'
OUT.mkdir(parents=True,exist_ok=True)
RED='#FF8993';BLUE='#72bbff';GREEN='#85de91'
A=np.array([[3.,1.],[1.,3.]])
P=np.array([[1.,-1.],[1.,1.]])/np.sqrt(2)
D=np.diag([4.,2.])
DATA={
'EP054':('AUTOVALORES Y AUTOVECTORES',[
('¿Qué hace una matriz a un vector?','Una matriz cuadrada transforma vectores y conserva el origen.',r'\mathbf{y}=A\mathbf{x}','A transforma el círculo unidad en una elipse. En ciertas direcciones solo escala.','map'),
('Definición de autovector','Un autovector es un vector no nulo que, al aplicar A, queda multiplicado por un escalar.',r'A\mathbf{v}=\lambda\mathbf{v},\quad\mathbf{v}\neq 0','λ es el autovalor. Aquí λ₁=4 sobre (1,1) y λ₂=2 sobre (−1,1).','eigen'),
('No todo vector es propio','Un vector cualquiera puede cambiar tanto de longitud como de dirección.',r'A(1,0)^T=(3,1)^T','(1,0) no es autovector de A: el resultado no es múltiplo suyo.','ordinary'),
('El signo del autovalor','Si λ es real, su signo indica sentido; su módulo, factor de escala.',r'\lambda<0,\quad\lambda=0','Una λ negativa invierte el sentido; λ=0 manda el autovector al origen.','sign'),
('Escalar y normalizar','Multiplicar un autovector por una constante no nula da otro autovector del mismo autovalor.',r'A(c\mathbf{v})=\lambda(c\mathbf{v}),\quad c\neq 0','Podemos elegir vectores unitarios para representar direcciones propias.','norm'),
('¿Siempre existen direcciones reales?','Una rotación de 90° no conserva ninguna recta real que pasa por el origen.',r'\lambda^2+1=0\quad\Rightarrow\quad\lambda=\pm i','Sus autovalores son complejos; no tiene autovectores reales no nulos.','rotation')
]),
'EP055':('CÁLCULO DE AUTOVALORES Y AUTOVECTORES',[
('Ecuación característica','Para que exista un vector propio no nulo, A−λI debe ser singular.',r'\det(A-\lambda I)=0','Este determinante genera una ecuación polinómica en λ.','char'),
('Resolver los autovalores','Sustituimos la matriz del ejemplo y desarrollamos el determinante.',r'(3-\lambda)^2-1=0','λ²−6λ+8=(λ−4)(λ−2); por lo tanto λ₁=4 y λ₂=2.','roots'),
('Hallar el autovector de λ₁=4','Reemplazamos λ por 4 y resolvemos el sistema homogéneo.',r'(A-4I)\mathbf{v}_1=0','−v_x+v_y=0: una solución no nula es (1,1).','v4'),
('Hallar el autovector de λ₂=2','Repetimos el procedimiento con λ=2; el autoespacio es otra recta.',r'(A-2I)\mathbf{v}_2=0','v_x+v_y=0: elegimos (−1,1).','v2'),
('Diagonalización de una matriz','Si hay n autovectores linealmente independientes, forman las columnas de P.',r'D=P^{T}\cdot A\cdot P','P^T es la transpuesta de P. Si P es ortogonal, P⁻¹ = P^T.','diag'),
('¿Siempre se puede diagonalizar?','Un autovalor repetido no garantiza suficientes autovectores independientes.',r'\dim\ker(J-2I)=1','J tiene λ=2 dos veces, pero solo una dirección propia; no es diagonalizable.','defect'),
('Verificación con software','Calculamos los autovalores y autovectores y verificamos la igualdad matricial.',r'AV=VD','Python: valores y columnas de V. Octave: D diagonal y V con autovectores.','code')
]),
'EP056':('ROTACIÓN DE CÓNICAS CON AUTOVECTORES',[
('Una elipse con término cruzado','La forma cuadrática de una cónica puede tener un término xy.',r'3x^2+2xy+3y^2=8','La elipse está centrada en el origen pero sus ejes principales están inclinados.','ellipse_xy'),
('Representación matricial','El término cruzado se reparte entre las dos entradas fuera de la diagonal.',r'\mathbf{x}^TQ\mathbf{x}=8','Para ax²+bxy+cy², Q simétrica tiene entradas fuera de diagonal b/2.','form'),
('Rotar mediante autovectores','Las columnas unitarias de P son los dos autovectores ortogonales de Q.',r'\mathbf{x}=P\mathbf{z},\quad D=P^T\cdot Q\cdot P','P^T: transpuesta de P. P tiene columnas (1,1)/√2 y (−1,1)/√2.','axes'),
('Eliminar el producto xy','Sustituimos x=(u−v)/√2 e y=(u+v)/√2.',r'4u^2+2v^2=8','Desaparece el término cruzado. La misma elipse queda expresada en los ejes u,v.','replace'),
('Leer los semiejes','Dividimos por 8 para obtener la ecuación canónica de la elipse.',r'\frac{u^2}{2}+\frac{v^2}{4}=1','Semieje u=√2 y semieje v=2. Solo cambian las coordenadas, no el lugar geométrico.','ellipse_uv'),
('Ejemplo: hipérbola rotada','En 2xy=4, la forma cuadrática tiene autovalores de signos opuestos.',r'u^2-v^2=4','Misma rotación de 45°. En ejes principales aparecen las dos ramas y sus asíntotas.','hyperbola'),
('Ejemplo: parábola rotada','Un autovalor cero y el término lineal adecuado dan una parábola no degenerada.',r'(x+y)^2=2(y-x)\quad\Rightarrow\quad v=u^2/\sqrt{2}','El término lineal importa: autovalores solos no descartan casos degenerados.','parabola')
])}
def txt(d,xy,s,size=34,col=WHITE,b=False,anchor=None):d.text(xy,str(s),font=font(size,b),fill=col,anchor=anchor)
def mid(d,y,s,size=34,col=WHITE,b=False): txt(d,(510,y),s,size,col,b,'mt')
def box(d,b,col=GRID):d.rounded_rectangle(b,22,fill=PANEL,outline=col,width=3)
def arrow(d,a,b,c=CYAN,w=5):
    d.line([a,b],fill=c,width=w);t=math.atan2(b[1]-a[1],b[0]-a[0]);s=17
    d.polygon([b,(b[0]-s*math.cos(t-.55),b[1]-s*math.sin(t-.55)),(b[0]-s*math.cos(t+.55),b[1]-s*math.sin(t+.55))],fill=c)
def matrix(d,x,y,rows,cell=135,sz=37,color=CYAN):
    for i,row in enumerate(rows):
        for j,v in enumerate(row):
            b=(x+j*cell,y+i*cell,x+(j+1)*cell-5,y+(i+1)*cell-5)
            d.rounded_rectangle(b,10,fill=PANEL,outline=color,width=2)
            txt(d,((b[0]+b[2])/2,(b[1]+b[3])/2),v,sz,WHITE,True,'mm')
def eq(im,s,b):return place_formula(im,s,b)
def plane(d,rect,lim=4,xy=('x','y'),grid=True):
    x,y,x2,y2=rect;cx=(x+x2)/2;cy=(y+y2)/2;sc=min(x2-x,y2-y)/(2*lim)
    tr=lambda a,b:(round(cx+sc*a),round(cy-sc*b))
    if grid:
        for i in range(-int(lim),int(lim)+1):
            d.line([tr(i,-lim),tr(i,lim)],fill=GRID,width=2)
            d.line([tr(-lim,i),tr(lim,i)],fill=GRID,width=2)
    arrow(d,tr(-lim,0),tr(lim,0),MUTED,3);arrow(d,tr(0,-lim),tr(0,lim),MUTED,3)
    txt(d,(tr(lim,0)[0]-6,tr(lim,0)[1]+13),xy[0],29,MUTED,True,'rt')
    txt(d,(tr(0,lim)[0]+16,tr(0,lim)[1]+3),xy[1],29,MUTED,True)
    return tr
def path(d,tr,coords,color=CYAN,w=6):
    d.line([tr(float(a),float(b)) for a,b in coords],fill=color,width=w)
def vec(d,tr,v,col,name=None):
    a=tr(0,0);b=tr(*v);arrow(d,a,b,col,7)
    if name: txt(d,(b[0]+10,b[1]-25),name,29,col,True)
def arrowline(d,tr,w,col,label):
    sc=3.0;arrow(d,tr(*(-sc*np.array(w))),tr(*(sc*np.array(w))),col,4)
    x,y=tr(*(2.6*np.array(w)));txt(d,(x+5,y-35),label,29,col,True)
def art(key):
    im=Image.new('RGB',(1080,1920),BG);d=ImageDraw.Draw(im)
    if key=='map':
        mid(d,535,'Imagen del círculo unidad por A',38,AMBER,True)
        tr=plane(d,(120,625,900,1405),4.6);t=np.linspace(0,2*np.pi,500);pts=np.c_[np.cos(t),np.sin(t)]
        path(d,tr,pts,WHITE,5);path(d,tr,pts@A.T,CYAN,7)
        for v in [P[:,0],P[:,1]]:vec(d,tr,A@v,AMBER)
        mid(d,1422,'A = [[3,1],[1,3]]',31,AMBER,True);mid(d,1462,'Blanco: entrada · Turquesa: A·x',25,WHITE,True)
    elif key=='eigen':
        mid(d,535,'Dos direcciones propias de A',36,AMBER,True)
        tr=plane(d,(125,620,895,1390),6)
        w1=np.array([1,1]);w2=np.array([-1,1])
        vec(d,tr,4*w1,AMBER,'4v₁');vec(d,tr,2*w2,BLUE,'2v₂')
        vec(d,tr,w1,WHITE,'v₁');vec(d,tr,w2,CYAN,'v₂')
        mid(d,1420,'Los vectores no cambian de recta.',31,WHITE)
    elif key=='ordinary':
        mid(d,535,'Una dirección que sí cambia',38,AMBER,True)
        tr=plane(d,(140,620,880,1360),4)
        vec(d,tr,[1,0],WHITE,'w');vec(d,tr,[3,1],CYAN,'Aw')
        mid(d,1400,'No hay λ tal que Aw=λw.',35,AMBER,True)
    elif key=='sign':
        mid(d,535,'Ejemplo M=diag(−2, 0)',39,AMBER,True)
        tr=plane(d,(145,625,875,1355),3)
        vec(d,tr,[1,0],WHITE,'v₁');vec(d,tr,[-2,0],RED,'−2v₁')
        vec(d,tr,[0,1.5],BLUE,'v₂')
        d.ellipse((tr(0,0)[0]-10,tr(0,0)[1]-10,tr(0,0)[0]+10,tr(0,0)[1]+10),fill=AMBER)
        mid(d,1395,'Mv₂=(0,0) · autovalor cero',30,AMBER,True)
    elif key=='norm':
        mid(d,540,'Misma recta: distintos representantes',34,AMBER,True)
        tr=plane(d,(125,630,895,1400),4)
        d.line([tr(-3,-3),tr(3,3)],fill=GRID,width=7)
        for v,c,n in [([3,3],BLUE,'3v'),([1.8,1.8],CYAN,'1,8v'),(np.array([1,1])/np.sqrt(2),WHITE,'v/‖v‖')]:vec(d,tr,v,c,n)
        mid(d,1425,'λ=4 para todos ellos.',29,AMBER,True)
    elif key=='rotation':
        mid(d,540,'R: rotación de 90° antihoraria',38,AMBER,True)
        tr=plane(d,(140,620,880,1360),3)
        vec(d,tr,[2,1],WHITE,'v');vec(d,tr,[-1,2],CYAN,'Rv')
        mid(d,1400,'R = [[0, −1], [1, 0]]',33,WHITE,True)
    elif key=='char':
        mid(d,535,'A =',43,AMBER,True)
        matrix(d,372,620,[[3,1],[1,3]],140)
        arrow(d,(510,930),(510,990),AMBER)
        mid(d,1010,'A − λI',39,CYAN,True)
        matrix(d,321,1080,[['3−λ','1'],['1','3−λ']],190,36)
        mid(d,1470,'det = 0 → raíces',28,MUTED)
    elif key=='roots':
        mid(d,530,'p(λ) = λ² − 6λ + 8',39,AMBER,True)
        # p(λ) actual parabola; x-axis lambda and y-axis p(lambda)
        x0,y0,x2,y2=155,640,865,1300;cx=x0;cy=1100; sx=(x2-x0)/6;sy=55
        tr=lambda a,b:(round(cx+sx*a),round(cy-sy*b))
        for i in range(7):
            d.line([tr(i,-2),tr(i,8)],fill=GRID,width=2);txt(d,(tr(i,0)[0],cy+21),i,27,MUTED,False,'mt')
        arrow(d,tr(0,0),tr(6.3,0),MUTED,3);arrow(d,tr(0,-2),tr(0,8.4),MUTED,3)
        t=np.linspace(0,6,361);path(d,tr,np.c_[t,t*t-6*t+8],CYAN,7)
        for root in [2,4]:
            x,y=tr(root,0);d.ellipse((x-11,y-11,x+11,y+11),fill=AMBER);txt(d,(x,y-45),f'λ={root}',29,AMBER,True,'mt')
        txt(d,(900,cy+14),'λ',32,MUTED,True)
        mid(d,1380,'Raíces donde p(λ)=0',35,WHITE,True)
    elif key in ('v4','v2'):
        q=4 if key=='v4' else 2;mid(d,535,f'A − {q}I',40,AMBER,True)
        matrix(d,295,615,[[-1,1],[1,-1]] if q==4 else [[1,1],[1,1]],145)
        matrix(d,590,615,[['v_x'],['v_y']],120,32);txt(d,(740,735),'= 0',40,WHITE,True)
        tr=plane(d,(245,930,775,1460),2.8)
        v=[1,1] if q==4 else [-1,1]
        path(d,tr,[[-2.5*v[0],-2.5*v[1]],[2.5*v[0],2.5*v[1]]],GRID,4)
        vec(d,tr,v,CYAN,'v₁' if q==4 else 'v₂')
    elif key=='diag':
        mid(d,535,'Producto de tres matrices',39,AMBER,True)
        txt(d,(221,625),'P^T',35,CYAN,True,'mt')
        txt(d,(510,625),'A',35,AMBER,True,'mt')
        txt(d,(799,625),'P',35,CYAN,True,'mt')
        txt(d,(221,675),'Transpuesta',28,WHITE,False,'mt')
        txt(d,(510,675),'Original',28,WHITE,False,'mt')
        txt(d,(799,675),'Autovectores',28,WHITE,False,'mt')
        matrix(d,129,750,[[1,1],[-1,1]],92,34)
        matrix(d,418,750,[[3,1],[1,3]],92,34,AMBER)
        matrix(d,707,750,[[1,-1],[1,1]],92,34)
        txt(d,(221,720),'1/√2 ×',26,MUTED,True,'mt')
        txt(d,(799,720),'1/√2 ×',26,MUTED,True,'mt')
        txt(d,(365,839),'·',58,WHITE,True,'mm')
        txt(d,(654,839),'·',58,WHITE,True,'mm')
        arrow(d,(510,965),(510,1030),CYAN)
        mid(d,1040,'D: matriz diagonal',37,CYAN,True)
        matrix(d,370,1125,[[4,0],[0,2]],140)
        mid(d,1430,'P^T · A · P = D',32,WHITE,True)
    elif key=='defect':
        mid(d,540,'Matriz J',38,AMBER,True)
        matrix(d,372,620,[[2,1],[0,2]],140)
        mid(d,930,'p(λ)=(2−λ)²: multiplicidad 2',36,WHITE,True)
        box(d,(115,1035,905,1280));eq(im,r'(J-2I)\mathbf{v}=0\Rightarrow v_y=0',(145,1070,875,1230))
        mid(d,1350,'Solo la recta v=(a,0), a≠0',35,RED,True)
    elif key=='code':
        box(d,(95,565,925,945))
        txt(d,(128,590),'PYTHON · numpy',32,AMBER,True)
        for i,l in enumerate(['import numpy as np','A = np.array([[3.,1.],[1.,3.]])','w,V = np.linalg.eigh(A)','np.allclose(A@V,V@np.diag(w))']):
            txt(d,(123,665+i*59),l,29,WHITE)
        box(d,(95,985,925,1300))
        txt(d,(128,1010),'GNU OCTAVE',32,AMBER,True)
        for i,l in enumerate(['A = [3 1; 1 3];','[V,D] = eig(A);','norm(A*V - V*D)']):
            txt(d,(123,1080+i*59),l,32,WHITE)
        mid(d,1370,'NumPy: 2,4 · Octave: orden no fijo',34,CYAN,True)
    elif key=='ellipse_xy':
        mid(d,535,'Elipse en los ejes originales',37,AMBER,True)
        tr=plane(d,(120,625,900,1405),3)
        t=np.linspace(0,2*np.pi,500);z=np.c_[np.sqrt(2)*np.cos(t),2*np.sin(t)]
        path(d,tr,z@P.T,CYAN,8)
        mid(d,1430,'3x² + 2xy + 3y² = 8',35,WHITE,True)
    elif key=='form':
        mid(d,535,'Forma cuadrática simétrica',38,AMBER,True)
        matrix(d,115,693,[['x','y']],130,38);matrix(d,405,630,[[3,1],[1,3]],135,38);matrix(d,730,630,[['x'],['y']],120,38)
        mid(d,1020,'= 3x² + xy + yx + 3y²',34,WHITE,True)
        box(d,(135,1120,885,1335));mid(d,1155,'xy + yx = 2xy',40,CYAN,True);mid(d,1225,'b=2 → Q₁₂=Q₂₁=1',32,MUTED)
    elif key=='axes':
        mid(d,535,'Autovectores = ejes principales',37,AMBER,True)
        tr=plane(d,(130,610,890,1370),3.4);t=np.linspace(0,2*np.pi,500);z=np.c_[np.sqrt(2)*np.cos(t),2*np.sin(t)]
        path(d,tr,z@P.T,CYAN,7)
        arrowline(d,tr,P[:,0],AMBER,'u');arrowline(d,tr,P[:,1],BLUE,'v')
        mid(d,1400,'θ = 45° · rotación antihoraria de ejes',30,WHITE,True);mid(d,1442,'Verificación: cot(2θ) = (a−c)/b = 0',26,AMBER,True)
    elif key=='replace':
        box(d,(95,550,925,800));eq(im,r'\mathbf{x}=\frac{1}{\sqrt{2}}\left(u-v,\;u+v\right)^T',(120,585,900,765))
        arrow(d,(510,820),(510,900),AMBER)
        box(d,(95,930,925,1180));eq(im,r'\frac{3(u-v)^2+2(u-v)(u+v)+3(u+v)^2}{2}',(115,960,905,1150))
        mid(d,1230,'Los términos uv se cancelan.',36,CYAN,True)
        mid(d,1310,'Resultado = 4u² + 2v²',42,WHITE,True)
    elif key=='ellipse_uv':
        mid(d,535,'La misma elipse en los ejes u,v',36,AMBER,True)
        tr=plane(d,(120,620,900,1400),3,('u','v'));t=np.linspace(0,2*np.pi,500);z=np.c_[np.sqrt(2)*np.cos(t),2*np.sin(t)]
        path(d,tr,z,CYAN,7);vec(d,tr,[np.sqrt(2),0],AMBER,'√2');vec(d,tr,[0,2],BLUE,'2')
        mid(d,1430,'Semieje menor √2 · mayor 2',31,WHITE,True)
    elif key=='hyperbola':
        mid(d,535,'2xy=4 → u²−v²=4',38,AMBER,True)
        for rect,rot,title in [((105,660,490,1045),True,'Ejes x,y'),((530,660,915,1045),False,'Ejes u,v')]:
            tr=plane(d,rect,5.0,('x','y') if rot else ('u','v'))
            for sign in [1,-1]:
                v=np.linspace(-3,3,250);z=np.c_[sign*np.sqrt(4+v*v),v];coords=z@P.T if rot else z;path(d,tr,coords,CYAN,5)
            if rot:
                path(d,tr,[[-5,0],[5,0]],AMBER,3);path(d,tr,[[0,-5],[0,5]],AMBER,3)
            else:
                path(d,tr,[[-5,-5],[5,5]],AMBER,3);path(d,tr,[[-5,5],[5,-5]],AMBER,3)
            txt(d,((rect[0]+rect[2])/2,rect[3]+50),title,28,WHITE,True,'mt')
        mid(d,1210,'Q = [[0,1],[1,0]]',34,WHITE,True)
        mid(d,1285,'λ₁=1  ·  λ₂=−1',37,CYAN,True)
        mid(d,1360,'Ámbar: asíntotas',28,MUTED)
    elif key=='parabola':
        mid(d,545,'Parábola: (x+y)² = 2(y−x)',34,AMBER,True)
        for rect,rot,title in [((105,665,490,1050),True,'Ejes x,y'),((530,665,915,1050),False,'Ejes u,v')]:
            tr=plane(d,rect,5.0,('x','y') if rot else ('u','v'))
            t=np.linspace(-2.25,2.25,400);z=np.c_[t,t*t/np.sqrt(2)]
            path(d,tr,z@P.T if rot else z,CYAN,5)
            txt(d,((rect[0]+rect[2])/2,rect[3]+50),title,28,WHITE,True,'mt')
        mid(d,1220,'Q = [[1,1],[1,1]]',34,WHITE,True)
        mid(d,1290,'λ₁=2  ·  λ₂=0',37,CYAN,True)
        mid(d,1360,'El término lineal completa la clasificación.',28,MUTED)
    return im
def numeric_qa():
    vals,V=np.linalg.eigh(A)
    assert np.allclose(vals,[2,4])
    assert np.allclose(A@V,V@np.diag(vals))
    assert np.allclose(P.T@P,np.eye(2)) and np.isclose(np.linalg.det(P),1)
    assert np.allclose(P.T@A@P,D)
    assert np.array_equal(A@np.array([1,0]),[3,1])
    J=np.array([[2.,1.],[0.,2.]]);assert np.linalg.matrix_rank(J-2*np.eye(2))==1
    R=np.array([[0,-1],[1,0]]);assert np.allclose(np.sort_complex(np.linalg.eigvals(R)),[-1j,1j])
    # conic coordinates: check actual equation at original and canonical curves
    t=np.linspace(0,2*np.pi,2001);z=np.c_[np.sqrt(2)*np.cos(t),2*np.sin(t)];x=z@P.T
    e1=np.max(abs(3*x[:,0]**2+2*x[:,0]*x[:,1]+3*x[:,1]**2-8))
    v=np.linspace(-3,3,2001);e2=0.
    for sign in [1,-1]:
        z=np.c_[sign*np.sqrt(4+v*v),v];x=z@P.T;e2=max(e2,np.max(abs(2*x[:,0]*x[:,1]-4)))
    u=np.linspace(-2.25,2.25,2001);z=np.c_[u,u*u/np.sqrt(2)];x=z@P.T
    e3=np.max(abs((x[:,0]+x[:,1])**2-2*(x[:,1]-x[:,0])))
    assert max(e1,e2,e3)<1e-12
    for Q,W in [(np.array([[0,1],[1,0]]),np.diag([1,-1])),(np.ones((2,2)),np.diag([2,0]))]:assert np.allclose(P.T@Q@P,W)
    return {'eigenvalues':vals.tolist(),'eig_residual':float(np.max(abs(A@V-V@np.diag(vals)))),'P_orthogonality_error':float(np.max(abs(P.T@P-np.eye(2)))),'conic_points':{'ellipse':2001,'hyperbola':4002,'parabola':2001},'max_residuals':{'ellipse':float(e1),'hyperbola':float(e2),'parabola':float(e3)},'octave':'Syntax checked against official manual; not run in this environment.','status':'PASS'}
def frames():
    rec=[]
    for ep,(title,scenes) in DATA.items():
        for i,(head,definition,formula,application,key) in enumerate(scenes,1):
            im,report=compose(art(key),title,dict(title=head,definition=definition,formula=formula,application=application),i,len(scenes),ep,1,True)
            version='v1.1' if (ep,i) in {('EP055',5),('EP056',3)} else 'v1.0'
            p=OUT/f'{ep}_{version}_{i:02}.png';im.save(p,optimize=True)
            rec.append({'id':ep,'file':p.name,'title':head,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size,'layout':report})
    return rec
def panel_cs(im,d,y,title,formula,body):
    cs.box(d,(60,y,1020,y+235),title)
    eq(im,formula,(90,y+62,990,y+139))
    end=cs.wrapped(d,(90,y+155),body,900,28,cs.MUTED)
    assert end<=y+238,(title,end)
def cheats():
    pages=[
 ('Autovalores y autovectores','01 · Definiciones',[
 ('AUTOVECTOR Y AUTOVALOR',r'A\mathbf{v}=\lambda\mathbf{v},\quad\mathbf{v}\ne0','A cuadrada. λ real o complejo; v no nulo.'),
 ('ECUACIÓN CARACTERÍSTICA',r'p(\lambda)=\det(A-\lambda I)=0','Raíces: autovalores. Si A es real, los complejos aparecen por pares conjugados.'),
 ('AUTOESPACIO',r'\ker(A-\lambda I)','Las soluciones no nulas son autovectores; multiplicar por c≠0 conserva λ.')],
 'λ=0 es válido si A es singular; el vector cero nunca es autovector.'),
 ('Calcular y diagonalizar','02 · Ejercicio matricial 2×2',[
 ('A = [[3,1],[1,3]]',r'(3-\lambda)^2-1=(\lambda-4)(\lambda-2)','Raíces λ₁=4, λ₂=2. Resolver (A−λI)v=0 en cada una.'),
 ('AUTOVECTORES',r'\mathbf{v}_1=(1,1)^T,\quad\mathbf{v}_2=(-1,1)^T','Normalizar dividiendo por √2. Son ortogonales.'),
 ('DIAGONALIZACIÓN',r'D=P^{-1}\cdot A\cdot P','P tiene autovectores independientes por columnas; D tiene sus λ en el mismo orden.')],
 'A simétrica real: P ortogonal, P⁻¹ = P^T. La T indica transpuesta. Si faltan autovectores, no diagonaliza.'),
 ('Rotación de cónicas','03 · Del término cruzado a la forma canónica',[
 ('MATRIZ DE LA FORMA',r'q=ax^2+bxy+cy^2=\mathbf{x}^TQ\mathbf{x}','Q=[[a,b/2],[b/2,c]]. El término cruzado se reparte.'),
 ('ROTACIÓN DE EJES',r'\mathbf{x}=P\mathbf{z},\quad D=P^T\cdot Q\cdot P','P ortogonal con det +1; P^T es la transpuesta de P. z=(u,v)^T.'),
 ('EJEMPLO ELIPSE',r'3x^2+2xy+3y^2=8\Rightarrow4u^2+2v^2=8','P=(1/√2)[[1,−1],[1,1]]; θ=45°; cot(2θ)=(a−c)/b si b≠0.')],
 'Si hay términos lineales se rotan también. Puede ser necesaria una traslación.'),
 ('Cónicas en ejes principales','04 · Clasificación y ejemplos',[
 ('ELIPSE CENTRADA',r'\frac{u^2}{2}+\frac{v^2}{4}=1','Semiejes √2 y 2. Ambos coeficientes cuadráticos positivos, segundo miembro positivo.'),
 ('HIPÉRBOLA',r'2xy=4\Rightarrow u^2-v^2=4','Misma rotación 45°. Dos λ de signos opuestos y segundo miembro no nulo.'),
 ('PARÁBOLA',r'(x+y)^2=2(y-x)\Rightarrow v=u^2/\sqrt{2}','λ₁=2, λ₂=0; término lineal no nulo en dirección del autovalor cero.')],
 'Los autovalores orientan la clasificación; considerar términos lineales y casos degenerados.') ]
    r=[]
    for i,(title,sub,panels,end) in enumerate(pages,1):
        im,d=cs.page('CS022',title,sub,i,len(pages)+1,'ÁLGEBRA LINEAL')
        for j,pan in enumerate(panels):panel_cs(im,d,260+j*260,*pan)
        yy=cs.wrapped(d,(77,1070),end,935,30,cs.TEAL,True);assert yy<1260
        p=cs.export(im,'CS022',i,OUT);r.append({'id':'CS022','file':p.name,'title':title,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size})
    im,d=cs.page('CS022','Cónicas: antes y después','05 · Las mismas curvas en dos sistemas de ejes',5,5,'ÁLGEBRA LINEAL')
    txt(d,(325,265),'Ejes originales x,y',29,AMBER,True,'mt');txt(d,(755,265),'Ejes principales u,v',29,CYAN,True,'mt')
    for j,(label,coords,lim) in enumerate([
      ('Elipse',np.c_[np.sqrt(2)*np.cos(np.linspace(0,2*np.pi,400)),2*np.sin(np.linspace(0,2*np.pi,400))],3),
      ('Hipérbola',None,5),
      ('Parábola',np.c_[np.linspace(-2.25,2.25,300),np.linspace(-2.25,2.25,300)**2/np.sqrt(2)],5)]):
        y=325+j*290
        cs.box(d,(60,y-8,1020,y+265))
        txt(d,(79,y+12),label,26,WHITE,True)
        for rot,x0 in [(True,175),(False,605)]:
            tr=plane(d,(x0,y+8,x0+300,y+247),lim,('x','y') if rot else ('u','v'))
            if coords is not None: path(d,tr,coords@P.T if rot else coords,CYAN,4)
            else:
                v=np.linspace(-3,3,200)
                for sign in [1,-1]:
                    z=np.c_[sign*np.sqrt(4+v*v),v];path(d,tr,z@P.T if rot else z,CYAN,4)
    p=cs.export(im,'CS022',5,OUT);r.append({'id':'CS022','file':p.name,'title':'Cónicas: antes y después','sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size})
    return r
if __name__=='__main__':
    qa=numeric_qa();f=frames()+cheats()
    (OUT/'manifest.json').write_text(json.dumps({'version':'v1.1','state':'pendiente_aprobacion','supersedes':'v1.0','revision':'Separar explícitamente los factores P^T · A · P y P^T · Q · P; definir T como transpuesta.','frames':f,'numerical_QA':qa},indent=2,ensure_ascii=False)+'\n')
    print(len(f),'frames and plates; QA',qa)
