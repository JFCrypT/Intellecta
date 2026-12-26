"""Preproducción original, linealización (EP057–059, CS023)."""
from pathlib import Path
import os,sys,json,hashlib,math
import numpy as np
from scipy.integrate import solve_ivp
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from src.produccion.revision_didactica import compose,font,place_formula,BG,PANEL,GRID,WHITE,MUTED,CYAN,AMBER
from cheatsheets import style as cs
DATA={
'EP057':('LINEALIZACIÓN MEDIANTE TAYLOR',[
('¿Por qué linealizar?','Una relación no lineal no cumple superposición. Una recta puede aproximarla localmente.',r'f(x)=x^2','No se cambia el sistema físico: se aproxima su comportamiento cerca de un punto.','curve','¿Podemos estudiar una curva usando una recta? En un sistema no lineal no se cumple, en general, el principio de superposición.'),
('Punto de operación','Elegimos un valor nominal x₀ alrededor del cual queremos estudiar perturbaciones.',r'\Delta x=x-x_0','Ejemplo: x₀=2, f(x₀)=4. Una variación pequeña de x modifica la salida.','point','Elegimos como punto de operación equis igual a dos. La salida nominal vale cuatro.'),
('Taylor de primer orden','Retenemos el valor nominal y el término proporcional a la perturbación.',r'f(x)\approx f(x_0)+f^\prime(x_0)(x-x_0)','La derivada en el punto es la pendiente de la recta tangente.','tangent','La serie de Taylor nos permite reemplazar localmente la curva por su tangente. Conservamos el valor nominal y la derivada de primer orden.'),
('Ejemplo calculado','Para la parábola, la derivada vale 2x. En x₀=2 se obtiene pendiente 4.',r'f(2+\Delta x)\approx 4+4\Delta x','En x=2,1: valor exacto 4,41; lineal 4,40. Error absoluto 0,01.','example','Para equis al cuadrado, la pendiente en dos vale cuatro. Si equis vale dos coma uno, la aproximación da cuatro coma cuatro y la curva cuatro coma cuarenta y uno.'),
('Alcance de la aproximación','El término omitido es cuadrático en este ejemplo; al alejarse aumenta el error.',r'f(2+\Delta x)-(4+4\Delta x)=(\Delta x)^2','Con Δx=1 el error es 1. La validez es local y depende de la tolerancia.','error','Pero si nos alejamos un entero del punto nominal, el error vale uno. La aproximación depende de la distancia al punto y de la tolerancia que necesitamos.')
]),
'EP058':('LINEALIZACIÓN EN ESPACIO DE ESTADOS',[
('Modelo no lineal','La dinámica y la salida pueden depender no linealmente de estados y entradas.',r'\dot{x}=f(x,u),\quad y=h(x,u)','x: vector de estados; u: entrada; y: salida.','flow','En espacio de estados, la derivada del vector de estados depende de los estados y de la entrada. Esa dependencia puede ser no lineal.'),
('Equilibrio y perturbaciones','Con entrada constante u₀, un equilibrio x₀ satisface que su derivada sea cero.',r'f(x_0,u_0)=0','Usamos δx=x−x₀, δu=u−u₀ y δy=y−h(x₀,u₀).','eq','Primero encontramos un equilibrio para una entrada constante. Después expresamos las variables como perturbaciones respecto de sus valores nominales.'),
('Matrices jacobianas A y B','Derivamos cada componente de f respecto de cada estado y entrada, evaluando en el equilibrio.',r'A=\left.\frac{\partial f}{\partial x}\right|_0,\quad B=\left.\frac{\partial f}{\partial u}\right|_0','El subíndice 0 significa evaluación en (x₀,u₀).','jac','La matriz A agrupa las derivadas parciales respecto de los estados. La matriz B agrupa las derivadas respecto de las entradas. Ambas se evalúan en el equilibrio.'),
('Ejemplo de dos estados','Sistema ilustrativo normalizado: x₀=(1,0), u₀=1. Verificamos f(x₀,u₀)=0.',r'\dot{x}_1=x_2,\quad\dot{x}_2=-x_1^2-2x_2+u','Las derivadas parciales producen A y B con los valores mostrados.','matrix','En este sistema de dos estados, el equilibrio es uno, cero, con entrada uno. La derivada del término menos equis uno al cuadrado vale menos dos en el equilibrio.'),
('Modelo lineal local','La salida también se aproxima con derivadas parciales respecto de estados y entradas.',r'\delta\dot{x}=A\delta x+B\delta u','Si y=x₁, C=[1,0] y D=0. El modelo describe perturbaciones pequeñas.','output','Ya tenemos un modelo lineal en variables de perturbación. Para una salida igual al primer estado, C es uno, cero y D vale cero. Su validez se limita al entorno del equilibrio.')
]),
'EP059':('LINEALIZACIÓN DEL PÉNDULO INVERTIDO',[
('Péndulo vertical superior','Modelo ideal de masa puntual m, brazo sin masa de largo l, pivote fijo y torque τ.',r'\theta=0\;\mathrm{en\ la\ vertical\ superior}','θ se mide desde la vertical hacia arriba; no es el modelo completo de carro.','pend','¿Por qué una aproximación lineal puede servir para estudiar un péndulo invertido? Consideremos el modelo ideal de pivote fijo y ángulo medido desde arriba.'),
('Modelo no lineal','Sin rozamiento, la gravedad tiende a alejar el péndulo de la vertical superior.',r'\ddot{\theta}=\frac{g}{l}\sin\theta+\frac{\tau}{ml^2}','Equilibrio θ₀=0, velocidad cero y torque cero.','sin','La ecuación contiene el seno del ángulo. Con torque nulo y ángulo cero, la posición vertical superior es un equilibrio, pero la gravedad tiende a alejarlo de allí.'),
('Aproximar el seno','Para ángulos pequeños en radianes, sin θ≈θ. Retenemos el término de primer orden.',r'\ddot{\theta}\approx\frac{g}{l}\theta+\frac{\tau}{ml^2}','Alrededor de θ=0 las pendientes coinciden; el error crece al aumentar el ángulo.','sincurve','Cerca de cero, el seno del ángulo en radianes se aproxima por el ángulo mismo. Así obtenemos una ecuación diferencial lineal para pequeñas perturbaciones.'),
('Comparación de trayectorias','Simulación sin torque, g=9,81 m/s², l=1 m y velocidad inicial cero.',r'\theta_{\rm lin}(t)=\theta_i\cosh(\sqrt{g/l}\,t)','Entre 0 y 0,6 s: comparar 5° y 30° iniciales. No hay controlador.','sim','Comparamos la evolución de ambos modelos con velocidades iniciales nulas. Para cinco grados iniciales las curvas son cercanas; con treinta grados comienzan a separarse.'),
('Estabilidad local','En lazo abierto, el modelo superior tiene un autovalor real positivo y otro negativo.',r'\lambda_{1,2}=\pm\sqrt{g/l}','El equilibrio es inestable. Un modelo local no prueba estabilidad global ni captura todo el movimiento.','eig','El modelo lineal tiene un autovalor positivo: la posición superior es inestable en lazo abierto. La linealización ayuda a estudiar y diseñar control local, pero no garantiza estabilidad global.')
])}
def txt(d,xy,s,n=34,c=WHITE,b=False,a=None):d.text(xy,s,font=font(n,b),fill=c,anchor=a)
def mid(d,y,s,n=35,c=WHITE,b=False):txt(d,(510,y),s,n,c,b,'mt')
def box(d,b):d.rounded_rectangle(b,22,fill=PANEL,outline=GRID,width=3)
def eq(im,s,b):place_formula(im,s,b)
def arrow(d,a,b,c=CYAN):
 d.line((a,b),fill=c,width=6);ang=math.atan2(b[1]-a[1],b[0]-a[0]);d.polygon([b,(b[0]-18*math.cos(ang-.5),b[1]-18*math.sin(ang-.5)),(b[0]-18*math.cos(ang+.5),b[1]-18*math.sin(ang+.5))],fill=c)
def graph(d,x,ys,labels,limits,unit,u=1,rect=(160,680,875,1170)):
 x0,y0,x1,y1=rect;lo,hi=limits
 tx=lambda a:x0+(x1-x0)*(a-x[0])/(x[-1]-x[0]);ty=lambda b:y1-(y1-y0)*(b-lo)/(hi-lo)
 for v in np.linspace(lo,hi,5):
  d.line((x0,ty(v),x1,ty(v)),fill=GRID,width=2);txt(d,(x0-12,ty(v)),f'{v:.3g}',25,MUTED,False,'rm')
 for v in np.linspace(x[0],x[-1],5):
  d.line((tx(v),y0,tx(v),y1),fill=GRID,width=2);txt(d,(tx(v),y1+18),f'{v:.2g}',24,MUTED,False,'mt')
 k=max(2,min(len(x),round(len(x)*u)));cols=(AMBER,CYAN,'#85de91','#72bbff')
 for j,v in enumerate(ys):
  d.line([(tx(a),ty(b)) for a,b in zip(x[:k],v[:k])],fill=cols[j],width=7)
 for j,l in enumerate(labels):mid(d,y1+68+j*38,l,28,cols[j],True)
 mid(d,y0-52,unit,30,MUTED)
def matrix(d,x,y,vals,cell=122):
 for i,row in enumerate(vals):
  for j,v in enumerate(row):
   b=(x+j*cell,y+i*cell,x+(j+1)*cell-5,y+(i+1)*cell-5);box(d,b);txt(d,((b[0]+b[2])/2,(b[1]+b[3])/2),str(v),40,WHITE,True,'mm')
def trajectory(angle):
 t=np.linspace(0,.6,151);a=np.deg2rad(angle)
 z=solve_ivp(lambda t,x:(x[1],9.81*np.sin(x[0])),(0,.6),(a,0),t_eval=t,rtol=1e-11,atol=1e-13).y[0]
 return t,np.rad2deg(z),np.rad2deg(a*np.cosh(np.sqrt(9.81)*t))
def art(key,u=1):
 im=Image.new('RGB',(1080,1920),BG);d=ImageDraw.Draw(im)
 if key in ('curve','point','tangent','example','error'):
  x=np.linspace(1,3,201)
  if key=='error':
   graph(d,x,[(x-2)**2],['Error absoluto'],(0,1.1),'Error vs x',u)
  else:
   graph(d,x,[x*x]+([4+4*(x-2)] if key in ('tangent','example') else []),['f(x)=x²']+(['Tangente en x₀=2'] if key in ('tangent','example') else []),(0,10),'Salida f(x) vs entrada x',u)
   if key!='curve':
    for a,b,l in [(2,4,'P₀ (2;4)')]+([(2.1,4.41,'x=2,1')] if key=='example' else []):
     X=160+715*(a-1)/2;Y=1170-490*b/10;d.ellipse((X-10,Y-10,X+10,Y+10),fill=WHITE);txt(d,(X-20,Y-45) if a==2 else (X+22,Y+25),l,27,WHITE,True,'ra' if a==2 else 'la')
 elif key in ('flow','eq','jac','output'):
  if key=='flow':
   for i,(t,v) in enumerate([('Entrada u','Excitación'),('Dinámica f(x,u)','Derivada del estado'),('Salida h(x,u)','Variable medida')]):
    y=575+i*253;box(d,(130,y,890,y+185));mid(d,y+32,t,43,CYAN,True);mid(d,y+105,v,32,MUTED)
    if i<2:arrow(d,(510,y+188),(510,y+245))
  elif key=='eq':
   for i,(s,t) in enumerate([(r'f(x_0,u_0)=0','Equilibrio'),(r'x=x_0+\delta x,\quad u=u_0+\delta u','Perturbaciones'),(r'y=y_0+\delta y,\quad y_0=h(x_0,u_0)','Salida nominal')]):
    y=570+i*250;box(d,(100,y,920,y+200));mid(d,y+25,t,32,AMBER,True);eq(im,s,(125,y+85,895,y+178))
  elif key=='jac':
   for i,(s,t) in enumerate([(r'A_{ij}=\left.\frac{\partial f_i}{\partial x_j}\right|_0','Estados: n × n'),(r'B_{ij}=\left.\frac{\partial f_i}{\partial u_j}\right|_0','Entradas: n × m')]):
    y=600+i*340;box(d,(100,y,920,y+290));mid(d,y+40,t,36,AMBER,True);eq(im,s,(145,y+105,875,y+260))
  else:
   box(d,(105,610,915,860));eq(im,r'\delta y=C\delta x+D\delta u',(145,656,875,820));box(d,(105,925,915,1255));mid(d,960,'C y D: jacobianos de h',36,AMBER,True);eq(im,r'C=\left.\frac{\partial h}{\partial x}\right|_0,\quad D=\left.\frac{\partial h}{\partial u}\right|_0',(140,1030,880,1190))
  # highlight sequence without masking content
  if u<1:
   bounds={'flow':[(130,575,890,760),(130,828,890,1013),(130,1081,890,1266)],'eq':[(100,570,920,770),(100,820,920,1020),(100,1070,920,1270)],'jac':[(100,600,920,890),(100,940,920,1230)],'output':[(105,610,915,860),(105,925,915,1255)]}[key];d.rounded_rectangle(bounds[min(len(bounds)-1,int(u*len(bounds)))],22,outline=AMBER,width=5)
 elif key=='matrix':
  mid(d,555,'Evaluadas en (1, 0; 1)',35,AMBER,True);txt(d,(240,700),'A =',41,CYAN,True);matrix(d,350,650,[[0,1],[-2,-2]]);txt(d,(240,1050),'B =',41,CYAN,True);matrix(d,350,1005,[[0],[1]])
  if u<1:d.rounded_rectangle((347,648,595,902) if u<.5 else (347,1003,475,1255),12,outline=AMBER,width=6)
 elif key in ('pend','sin'):
  p=(510,1110);ang=.3*u;end=(510+390*math.sin(ang),1110-390*math.cos(ang));d.line((510,590,510,1120),fill=GRID,width=4);d.line((p,end),fill=CYAN,width=10);d.ellipse((end[0]-44,end[1]-44,end[0]+44,end[1]+44),fill=AMBER);d.ellipse((490,1090,530,1130),fill=WHITE);d.line((310,1132,710,1132),fill=MUTED,width=6)
  arrow(d,(end[0]+70,end[1]),(end[0]+70,end[1]+180),AMBER);txt(d,(end[0]+97,end[1]+80),'mg',34,AMBER,True);d.arc((370,970,650,1250),270,270+math.degrees(ang),fill=WHITE,width=5);txt(d,(540,925),'θ',45,WHITE,True);mid(d,1230,'Pivote fijo    |    θ=0 arriba',34,CYAN,True);mid(d,1300,'Torque positivo aumenta θ',30,MUTED)
 elif key=='sincurve':
  x=np.linspace(-1.2,1.2,241);graph(d,x,[np.sin(x),x],['sin θ','θ (lineal)'],(-1.3,1.3),'Ángulo θ [rad]',u)
 elif key=='sim':
  # two initial conditions, fixed common axes for comparison
  t,a,b=trajectory(5);_,c,e=trajectory(30);graph(d,t,[a,b,c,e],['5° no lineal','5° lineal','30° no lineal','30° lineal'],(0,110),'Ángulo [°] vs tiempo [s]',u,rect=(160,650,875,1080))
 elif key=='eig':
  d.line((155,950,875,950),fill=MUTED,width=4);d.line((515,650,515,1200),fill=MUTED,width=4)
  for x,l,c in [(270,'−3,13',CYAN),(760,'+3,13',AMBER)]:
   d.line((x-16,934,x+16,966),fill=c,width=7);d.line((x-16,966,x+16,934),fill=c,width=7);txt(d,(x,990),l,32,c,True,'mt')
  mid(d,590,'Plano complejo λ [s⁻¹], l=1 m',34,WHITE,True);mid(d,1240,'Un polo en el semiplano derecho',33,AMBER,True)
  if u<1:arrow(d,(515,830),(515+245*u,830),AMBER)
 return im
def frame(ep,i,u=1):
 topic,rows=DATA[ep];a,b,c,d,k,_=rows[i-1];return compose(art(k,u),topic,dict(title=a,definition=b,formula=c,application=d),i,len(rows),ep,u)
def checks():
 dx=np.array([-.5,-.1,.1,.5,1]);assert np.allclose((2+dx)**2-(4+4*dx),dx*dx)
 f=lambda x,u:np.array([x[1],-x[0]**2-2*x[1]+u]);x=np.array([1.,0.]);assert np.allclose(f(x,1),0)
 eps=1e-5;A=np.column_stack([(f(x+eps*v,1)-f(x-eps*v,1))/(2*eps) for v in np.eye(2)]);B=(f(x,1+eps)-f(x,1-eps))/(2*eps)
 assert np.allclose(A,[[0,1],[-2,-2]]) and np.allclose(B,[0,1])
 rows=[]
 for i in (5,30):
  t,a,b=trajectory(i);assert np.isclose(a[0],i) and np.isclose(b[0],i);rows.append({'initial_deg':i,'nonlinear_deg_at_0_6':float(a[-1]),'linear_deg_at_0_6':float(b[-1]),'max_error_deg':float(max(abs(a-b)))})
 assert rows[0]['max_error_deg']<rows[1]['max_error_deg']
 return {'Taylor':'PASS exact residual dx^2','Jacobian_finite_diff':'PASS','pendulum':rows,'eigenvalues':[-math.sqrt(9.81),math.sqrt(9.81)]}
CS=[
('Taylor de primer orden','01 / Función escalar',[('PUNTO NOMINAL',r'\Delta x=x-x_0','Elegir x₀ según el régimen de operación.'),('APROXIMACIÓN LOCAL',r'f(x)\approx f(x_0)+f^\prime(x_0)\Delta x','Si f es C² cerca de x₀: término omitido O(Δx²).'),('EJEMPLO',r'f(x)=x^2,\quad f(2+\Delta x)\approx4+4\Delta x','x=2,1 → exacta 4,41; aproximada 4,40; error 0,01.')],'La aproximación no es una identidad global.'),
('Espacio de estados','02 / Equilibrio y jacobianos',[('ECUACIONES',r'\dot x=f(x,u),\quad y=h(x,u)','Equilibrio: f(x₀,u₀)=0 para entrada constante.'),('JACOBIANOS DE DINÁMICA',r'A=\left.\frac{\partial f}{\partial x}\right|_0,\quad B=\left.\frac{\partial f}{\partial u}\right|_0','Evaluar en (x₀,u₀); A n×n, B n×m.'),('JACOBIANOS DE SALIDA',r'C=\left.\frac{\partial h}{\partial x}\right|_0,\quad D=\left.\frac{\partial h}{\partial u}\right|_0','δẋ=Aδx+Bδu; δy=Cδx+Dδu.')],'Restar los valores nominales antes de aplicar el modelo.'),
('Ejemplo de dos estados','03 / Derivadas parciales',[('MODELO',r'\dot x_1=x_2,\quad\dot x_2=-x_1^2-2x_2+u','Equilibrio x₀=(1,0), u₀=1; salida y=x₁.'),('MATRICES EVALUADAS',r'A_{11}=0,\ A_{12}=1,\ A_{21}=-2,\ A_{22}=-2','B=(0,1)ᵀ, C=(1,0), D=0.'),('DINÁMICA DE PERTURBACIÓN',r'\delta\dot x_2=-2\delta x_1-2\delta x_2+\delta u','δẋ₁=δx₂; se ha omitido −(δx₁)².')],'Autovalores −1±j: equilibrio local asintóticamente estable (entrada fija).'),
('Estabilidad y límites','04 / Método indirecto de Lyapunov',[('ESTABILIDAD ASINTÓTICA',r'\Re(\lambda_i(A))<0\quad\forall i','Sistema autónomo C¹ cerca del equilibrio: estabilidad local asintótica.'),('INESTABILIDAD',r'\exists i:\ \Re(\lambda_i(A))>0','El equilibrio es inestable. Si ninguna parte real es positiva y alguna es cero, el criterio no concluye.'),('PÉNDULO SUPERIOR IDEAL',r'\ddot\theta\approx(g/l)\theta,\quad\lambda=\pm\sqrt{g/l}','Torque nulo, θ=0 arriba: equilibrio inestable.')],'Verificar rango de perturbación y error; no inferir estabilidad global.')
]
def main(out):
 out.mkdir(parents=True,exist_ok=True); records=[]
 for ep,(topic,rows) in DATA.items():
  for i,row in enumerate(rows,1):
   p=out/f'{ep}_v1.0_{i:02}.png';frame(ep,i,1).save(p,optimize=True)
   records.append({'id':ep,'scene':i,'title':row[0],'file':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size})
 for i,(title,sub,panels,end) in enumerate(CS,1):
  im,d=cs.page('CS023',title,sub,i,len(CS),'TEORÍA DE CONTROL')
  for j,(t,f,b) in enumerate(panels):
   y=260+j*260;cs.box(d,(60,y,1020,y+235),t);eq(im,f,(90,y+62,990,y+139))
   assert cs.wrapped(d,(90,y+157),b,900,26,cs.MUTED)<y+238
  assert cs.wrapped(d,(77,1070),end,935,32,cs.TEAL,True)<1260
  p=cs.export(im,'CS023',i,out);records.append({'id':'CS023','title':title,'file':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size})
 (out/'manifest.json').write_text(json.dumps({'version':'v1.0','state':'pendiente_aprobacion','frames':records,'numerical_QA':checks()},ensure_ascii=False,indent=2)+'\n')
 print('PASS',len(records),checks())
if __name__=='__main__':main(Path(sys.argv[1]))
