"""Ciclo original de computación cuántica: 15 escenas y 4 fichas, sin producción final."""
from pathlib import Path
import sys, json, hashlib, math
import numpy as np
from PIL import Image, ImageDraw
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from src.produccion.revision_didactica import compose,font,place_formula,BG,PANEL,GRID,WHITE,MUTED,CYAN,AMBER,content_pixel_change
from cheatsheets import style as cs
# titulo, definición, fórmula, aplicación, gráfico, voz
D={
'EP060':('BIT Y QUBIT',[
('¿Qué diferencia a un qubit de un bit clásico?','Un bit clásico toma valores 0 o 1. Un qubit puro se describe por un vector complejo.',r'|\psi\rangle=\alpha|0\rangle+\beta|1\rangle','No significa leer dos bits a la vez: una medición da un resultado clásico.','bit','¿Qué diferencia a un qubit de un bit clásico? Un bit clásico vale cero o uno. Un qubit puro, en cambio, se describe por un vector de amplitudes complejas.'),
('Base computacional','Los estados de la base Z son dos vectores ortonormales que permiten expresar un qubit.',r'|\psi\rangle=\alpha|0\rangle+\beta|1\rangle','α y β pueden ser complejos. El ket representa un vector columna.','base','Escribimos ket cero y ket uno como los vectores de la base computacional. Las amplitudes alfa y beta pueden ser números complejos.'),
('Superposición normalizada','Un estado puro tiene norma uno; las amplitudes no son probabilidades.',r'|\alpha|^2+|\beta|^2=1','Ejemplo: amplitudes √3/2 e i/2. La suma de módulos al cuadrado es uno.','amp','La norma del vector debe ser uno. Por ejemplo, raíz de tres sobre dos e i sobre dos son amplitudes válidas.'),
('Regla de Born','Al medir en la base Z, el módulo cuadrado de cada amplitud determina su probabilidad.',r'P(0)=|\alpha|^2,\quad P(1)=|\beta|^2','En el ejemplo, 75% y 25%. Cada preparación medida produce un solo bit.','born','Al medir en la base computacional, la probabilidad es el módulo al cuadrado. En el ejemplo obtenemos cero con setenta y cinco por ciento de probabilidad y uno con veinticinco.'),
('Misma probabilidad, distinta fase','Dos estados con igual probabilidad en Z pueden responder distinto a otra operación.',r'|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt{2}','H transforma |+⟩ en |0⟩ y |−⟩ en |1⟩. La fase relativa es observable por interferencia.','phase','Pero las probabilidades no describen por completo el estado. El signo relativo distingue más y menos: ambos dan mitad y mitad en Z, pero Hadamard permite diferenciarlos.')
]),
'EP061':('COMPUERTAS CUÁNTICAS',[
('Operaciones sobre estados','Una compuerta ideal aplica una matriz unitaria al vector de estado.',r'|\psi^\prime\rangle=U|\psi\rangle','La matriz preserva la norma y admite una inversa.','unit','Una compuerta ideal actúa mediante una matriz unitaria. Conserva la norma y permite invertir la transformación.'),
('Compuerta Pauli X','Intercambia las amplitudes de los estados cero y uno; es la versión cuántica de NOT.',r'X|0\rangle=|1\rangle,\quad X|1\rangle=|0\rangle','Aplicarla dos veces recupera el estado inicial: X²=I.','x','La compuerta equis intercambia cero y uno, o las dos amplitudes de cualquier qubit. Dos aplicaciones recuperan el estado inicial.'),
('Compuerta Hadamard H','Cambia entre las bases Z y X; crea superposición a partir de un estado de Z.',r'H|0\rangle=|+\rangle,\quad H|1\rangle=|-\rangle','La fase negativa en H|1⟩ es esencial. Dos H consecutivas equivalen a I.','h','Hadamard lleva cero al estado más, y uno al estado menos. Las amplitudes tienen el mismo módulo, pero distinto signo relativo.'),
('Compuerta controlada CNOT','Dos qubits: c controla y t es el objetivo. Cambia t si, y solo si, c=1.',r'|c,t\rangle\longmapsto|c,t\oplus c\rangle','La base ordenada es |00⟩, |01⟩, |10⟩, |11⟩; c es el bit izquierdo.','cx','C NOT aplica equis al objetivo cuando el control vale uno. Fijamos el orden: control a la izquierda, objetivo a la derecha.'),
('Matrices y orden temporal','En un circuito ideal las operaciones se aplican de izquierda a derecha.',r'|\psi_f\rangle=U_2U_1|\psi_0\rangle','En producto matricial, la primera compuerta es la que queda más a la derecha.','order','En el dibujo, leemos las compuertas de izquierda a derecha. En el producto de matrices, la primera operación queda a la derecha.')
]),
'EP062':('CIRCUITO DE BELL',[
('Dos qubits, cuatro amplitudes','El producto tensorial combina dos qubits. Usaremos el orden control, objetivo.',r'|00\rangle=|0\rangle\otimes|0\rangle','La base ordenada será |00⟩, |01⟩, |10⟩, |11⟩.','two','¿Cómo se forma un par entrelazado? Dos qubits se representan con cuatro amplitudes. Inicializamos los dos en cero.'),
('Primero Hadamard','Aplicamos H solo al primer qubit y dejamos el segundo sin cambios.',r'(H\otimes I)|00\rangle=(|00\rangle+|10\rangle)/\sqrt{2}','El estado sigue separable: |+⟩ en el control y |0⟩ en el objetivo.','bellh','Primero aplicamos Hadamard al control y dejamos el objetivo igual. Aparecen dos términos, pero todavía tenemos un producto de estados.'),
('Luego CNOT','CNOT invierte el objetivo en el término con control uno, creando un estado no separable.',r'|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt{2}','No puede escribirse como producto de dos estados puros de un qubit.','bellx','Ahora C NOT transforma el término uno cero en uno uno. El resultado es el estado de Bell fi más, un estado entrelazado.'),
('Medición conjunta','Las mediciones en Z producen resultados iguales, aunque cada bit local es aleatorio.',r'P(00)=P(11)=1/2','P(01)=P(10)=0. Correlación no permite transmitir información más rápido que la luz.','dist','Al medir en Z observamos cero cero o uno uno, con igual probabilidad. Cada medición local sigue siendo aleatoria. Esto no permite comunicación superlumínica.'),
('Simulación en Python','NumPy permite comprobar las amplitudes y probabilidades sin hardware cuántico.',r'|\psi\rangle=CNOT(H\otimes I)|00\rangle','El código realiza el producto matricial; no demuestra ventaja cuántica.','code','Podés reproducirlo en Python con NumPy. El producto tensorial construye Hadamard sobre el primer qubit, y luego multiplicamos por C NOT. Los módulos cuadrados dan las probabilidades.')
])}
def txt(d,xy,s,n=35,c=WHITE,b=False,a=None):d.text(xy,s,font=font(n,b),fill=c,anchor=a)
def mid(d,y,s,n=35,c=WHITE,b=False):txt(d,(510,y),s,n,c,b,'mt')
def box(d,b,c=GRID):d.rounded_rectangle(b,22,fill=PANEL,outline=c,width=3)
def eq(im,s,b):place_formula(im,s,b)
def arr(d,p,q,c=CYAN):
 d.line((p,q),fill=c,width=6); a=math.atan2(q[1]-p[1],q[0]-p[0]);d.polygon([q,(q[0]-18*math.cos(a-.5),q[1]-18*math.sin(a-.5)),(q[0]-18*math.cos(a+.5),q[1]-18*math.sin(a+.5))],fill=c)
def matrix(d,x,y,v,step=106):
 for i,row in enumerate(v):
  for j,a in enumerate(row):
   b=(x+j*step,y+i*step,x+(j+1)*step-5,y+(i+1)*step-5);box(d,b);txt(d,((b[0]+b[2])/2,(b[1]+b[3])/2),str(a),39,WHITE,True,'mm')
def cards(im,d,items,u):
 for i,(label,formula) in enumerate(items):
  y=575+i*245;box(d,(105,y,915,y+205),AMBER if u<1 and i==min(len(items)-1,int(u*len(items))) else GRID)
  mid(d,y+28,label,34,CYAN,True);eq(im,formula,(140,y+92,880,y+180))
def bars(d,vals,labels,u,top='Probabilidad de medición en Z'):
 mid(d,550,top,33,WHITE,True)
 n=len(vals);w=660/n; x0=180;y0=1160
 for i,(v,s) in enumerate(zip(vals,labels)):
  x=x0+i*w;h=round(430*v)
  d.rounded_rectangle((x+24,y0-430,x+w-24,y0),10,fill=PANEL,outline=GRID,width=2)
  if h:d.rounded_rectangle((x+24,y0-max(3,round(h*u)),x+w-24,y0),10,fill=CYAN if i%2==0 else AMBER)
  txt(d,(x+w/2,y0-h-45),f'{v:.0%}',36,WHITE,True,'mt');txt(d,(x+w/2,y0+32),s,37,WHITE,True,'mt')
 mid(d,1320,'Probabilidades teóricas, no conteos',29,MUTED)
def circuit(d,k,u):
 for y,q in [(755,'c'),(1060,'t')]:
  txt(d,(110,y),q,44,CYAN,True,'lm');d.line((170,y,900,y),fill=MUTED,width=5)
 for x,name in [(355,'H')]:
  if k in ('bellh','bellx'):
   box(d,(x-61,694,x+61,816),AMBER if u<.5 else GRID);txt(d,(x,755),name,50,WHITE,True,'mm')
 if k in ('cx','bellx'):
  x=680 if k=='bellx' else 510
  d.line((x,755,x,1060),fill=AMBER,width=7);d.ellipse((x-16,739,x+16,771),fill=AMBER);d.ellipse((x-49,1011,x+49,1109),outline=CYAN,width=7);d.line((x-46,1060,x+46,1060),fill=CYAN,width=5);d.line((x,1014,x,1106),fill=CYAN,width=5)
  if u<1:d.ellipse((x-15,755+(1060-755)*u-15,x+15,755+(1060-755)*u+15),fill=WHITE)
 mid(d,1260,'Control c arriba · objetivo t abajo',32,MUTED,True)
def art(k,u=1):
 im=Image.new('RGB',(1080,1920),BG);d=ImageDraw.Draw(im)
 if k=='bit':cards(im,d,[('BIT CLÁSICO',r'b\in\{0,1\}'),('QUBIT PURO',r'|\psi\rangle=\alpha|0\rangle+\beta|1\rangle'),('RESULTADO AL MEDIR',r'b\in\{0,1\}')],u)
 elif k=='base':
  for x,lab,v in [(250,'|0⟩',[[1],[0]]),(650,'|1⟩',[[0],[1]])]:
   txt(d,(x+53,630),lab,48,CYAN,True,'mt');matrix(d,x,720,v)
  mid(d,1080,'Vectores columna complejos',34,WHITE,True);mid(d,1200,'Componentes α y β',35,MUTED)
  if u<1:d.rounded_rectangle((230 if u<.5 else 630,700,375 if u<.5 else 775,945),12,outline=AMBER,width=5)
 elif k=='amp':cards(im,d,[('AMPLITUD 0',r'\alpha=\sqrt{3}/2'),('AMPLITUD 1',r'\beta=i/2'),('NORMA AL CUADRADO',r'3/4+1/4=1')],u)
 elif k=='born':bars(d,[.75,.25],['0','1'],u)
 elif k=='phase':cards(im,d,[('MISMAS PROBABILIDADES EN Z',r'P(0)=P(1)=1/2'),('INTERFERENCIA CON H',r'H|+\rangle=|0\rangle'),('SIGNO RELATIVO NEGATIVO',r'H|-\rangle=|1\rangle')],u)
 elif k=='unit':cards(im,d,[('ENTRADA',r'|\psi\rangle'),('UNITARIA',r'U^\dagger U=I'),('SALIDA NORMALIZADA',r'\langle\psi^\prime|\psi^\prime\rangle=1')],u)
 elif k in ('x','h'):
  mid(d,545,'X =' if k=='x' else 'H = (1/√2) ×',43,CYAN,True);matrix(d,390,665,[[0,1],[1,0]] if k=='x' else [[1,1],[1,-1]],122)
  eq(im,r'X^2=I' if k=='x' else r'H^2=I',(180,1030,840,1160));mid(d,1240,'Intercambio' if k=='x' else 'Signo relativo e interferencia',36,MUTED)
  if u<1:d.rounded_rectangle((387,662,637,912),15,outline=AMBER,width=5)
 elif k=='cx':
  mid(d,540,'Matriz CNOT',43,CYAN,True);matrix(d,330,650,[[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]],105)
  for j,l in enumerate(['00','01','10','11']):txt(d,(380+j*105,606),l,28,MUTED,True,'mm');txt(d,(294,700+j*105),l,28,MUTED,True,'mm')
  if u<1:d.rounded_rectangle((328,648+int(u*4)*105,747,752+int(u*4)*105),10,outline=AMBER,width=5)
  mid(d,1150,'Control c · objetivo t',33,MUTED,True)
  for j,(a,b) in enumerate([('00','00'),('01','01'),('10','11'),('11','10')]):
   txt(d,(155+j*235,1300),a+'→'+b,31,WHITE,True,'mm')
 elif k=='order':
  for j,(x,s) in enumerate([(350,'U₁'),(680,'U₂')]):box(d,(x-70,820,x+70,960),AMBER if u<1 and j==int(u*2) else GRID);txt(d,(x,890),s,45,WHITE,True,'mm')
  arr(d,(130,890),(270,890));arr(d,(420,890),(600,890));arr(d,(750,890),(910,890));mid(d,640,'Tiempo →',40,CYAN,True);mid(d,1130,'El producto se lee de derecha a izquierda',32,MUTED)
 elif k=='two':
  cards(im,d,[('ESTADO INICIAL',r'|0\rangle\otimes|0\rangle'),('ORDEN DE BASE',r'|00\rangle,|01\rangle,|10\rangle,|11\rangle'),('VECTOR INICIAL',r'(1,0,0,0)^T')],u)
 elif k in ('bellh','bellx'):circuit(d,k,u);mid(d,550,'Inicio |00⟩',38,WHITE,True)
 elif k=='dist':bars(d,[.5,0,0,.5],['00','01','10','11'],u)
 elif k=='code':
  box(d,(90,545,930,1290),CYAN);mid(d,585,'Python / NumPy',39,AMBER,True)
  lines=['import numpy as np','H = np.array([[1,1],[1,-1]])','H = H / np.sqrt(2)','CX = np.eye(4)[[0,1,3,2]]','z = np.array([1,0,0,0])','psi = CX @ np.kron(H,np.eye(2)) @ z','print(np.abs(psi)**2)','# [0.5  0.  0.  0.5]']
  for j,l in enumerate(lines):
   y=690+j*64;size=29
   while font(size).getlength(l)>795:size-=1
   if u<1 and j==min(len(lines)-1,int(u*len(lines))):d.rounded_rectangle((115,y-4,910,y+43),9,fill=GRID)
   txt(d,(125,y),l,size,CYAN if j==7 else WHITE)
 return im
def frame(ep,i,u=1):
 topic,rows=D[ep];a,b,c,d,k,_=rows[i-1]
 return compose(art(k,u),topic,dict(title=a,definition=b,formula=c,application=d),i,len(rows),ep,u)
CS=[
('Notación de Dirac','01 / Estado puro de un qubit',[('BASE Z',r'|0\rangle,\quad |1\rangle','Vectores columna (1,0)ᵀ y (0,1)ᵀ; ortonormales.'),('ESTADO PURO',r'|\psi\rangle=\alpha|0\rangle+\beta|1\rangle','α, β complejos. El bra ⟨ψ| es la traspuesta conjugada.'),('NORMALIZACIÓN',r'\langle\psi|\psi\rangle=|\alpha|^2+|\beta|^2=1','Ejemplo: α=√3/2, β=i/2. Suma de módulos cuadrados 1.')],'La fase relativa puede alterar la interferencia.'),
('Medición en base Z','02 / Regla de Born',[('PROBABILIDADES',r'P(0)=|\alpha|^2,\quad P(1)=|\beta|^2','P(0)+P(1)=1. Una medición por preparación.'),('EJEMPLO',r'|\psi\rangle=(\sqrt{3}|0\rangle+i|1\rangle)/2','P(0)=3/4; P(1)=1/4.'),('FASE RELATIVA',r'|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt{2}','Ambos 50/50 en Z; H los lleva a 0 y 1 respectivamente.')],'Las amplitudes no son probabilidades.'),
('Compuertas cuánticas','03 / Acciones y matrices',[('UNITARIA',r'U^\dagger U=I','Preserva norma. |ψ′⟩=U|ψ⟩.'),('X Y H',r'X|0\rangle=|1\rangle,\quad H|0\rangle=|+\rangle','X=[[0,1],[1,0]]; H=[[1,1],[1,−1]]/√2.'),('CNOT',r'|c,t\rangle\mapsto|c,t\oplus c\rangle','Base (00,01,10,11); control izquierdo. 00→00, 01→01, 10→11, 11→10.')],'X²=H²=CNOT²=I; compuertas ideales.'),
('Circuito de Bell','04 / Producto tensorial y mediciones',[('ESTADO DE ENTRADA',r'|00\rangle=|0\rangle\otimes|0\rangle','Base ordenada: 00, 01, 10, 11.'),('CREACIÓN DEL PAR',r'|\Phi^+\rangle=CNOT(H\otimes I)|00\rangle','H primero sobre el control; CNOT después.'),('RESULTADO',r'|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt{2}','P(00)=P(11)=1/2; P(01)=P(10)=0.')],'Medidas locales aleatorias: no comunicación superlumínica.')
]
def checks():
 X=np.array([[0,1],[1,0]],complex);H=np.array([[1,1],[1,-1]],complex)/np.sqrt(2);CX=np.eye(4)[[0,1,3,2]]
 assert all(np.allclose(g.conj().T@g,np.eye(len(g))) for g in (X,H,CX))
 state=np.array([np.sqrt(3)/2,1j/2]);assert np.allclose(np.abs(state)**2,[.75,.25])
 assert np.allclose(H@H,np.eye(2)) and np.allclose(H@np.array([1,-1])/np.sqrt(2),[0,1])
 assert all(np.array_equal(CX[:,i],np.eye(4)[:,(0,1,3,2)[i]]) for i in range(4))
 z=np.array([1,0,0,0]);psi=CX@np.kron(H,np.eye(2))@z;p=np.abs(psi)**2
 assert np.allclose(p,[.5,0,0,.5]);assert np.linalg.matrix_rank(psi.reshape(2,2))==2
 rho=np.outer(psi,psi.conj()).reshape(2,2,2,2)
 assert np.allclose(np.trace(rho,axis1=1,axis2=3),np.eye(2)/2)
 assert np.allclose(np.trace(rho,axis1=0,axis2=2),np.eye(2)/2)
 return {'unitarity':'X, H, CNOT PASS','normalization':float(np.vdot(state,state).real),'born':(np.abs(state)**2).tolist(),'bell_real':psi.real.tolist(),'bell_imag':psi.imag.tolist(),'probabilities':p.tolist(),'schmidt_rank':2,'reduced_density':'I/2 both'}
def main(out):
 out.mkdir(parents=True,exist_ok=True);records=[]
 for ep,(topic,rows) in D.items():
  for i,row in enumerate(rows,1):
   p=out/f'{ep}_v1.1_{i:02}.png';frame(ep,i,1).save(p,optimize=True)
   assert content_pixel_change(art(row[4],.4),art(row[4],1),ep),(ep,i)
   records.append({'id':ep,'scene':i,'title':row[0],'file':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size})
 for i,(title,sub,panels,end) in enumerate(CS,1):
  im,d=cs.page('CS024',title,sub,i,len(CS),'COMPUTACIÓN CUÁNTICA')
  for j,(t,f,b) in enumerate(panels):
   y=260+j*260;cs.box(d,(60,y,1020,y+235),t);eq(im,f,(90,y+62,990,y+139))
   assert cs.wrapped(d,(90,y+157),b,900,26,cs.MUTED)<y+238
  assert cs.wrapped(d,(77,1070),end,935,32,cs.TEAL,True)<1260
  p=cs.export(im,'CS024',i,out);records.append({'id':'CS024','title':title,'file':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size})
 (out/'manifest.json').write_text(json.dumps({'version':'v1.1','state':'pendiente_aprobacion','frames':records,'numerical_QA':checks()},ensure_ascii=False,indent=2)+'\n')
 print('PASS',len(records),checks())
if __name__=='__main__':main(Path(sys.argv[1]))
