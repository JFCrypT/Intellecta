from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np,io
import matplotlib
matplotlib.use('Agg')
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
OUT=Path(__file__).resolve().parent
BG='#071A28';PANEL='#102B3D';LINE='#234455';CY='#35E4DE';AM='#FFC66D';WH='#F5FAFF';MUT='#A8BCCB';RED='#FB8794'
fonts='/usr/share/fonts/truetype/dejavu/'
def f(n,b=False):return ImageFont.truetype(fonts+('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'),n)
def txt(x,y,t,n=29,c=WH,b=False,anch=None):D.text((x,y),t,font=f(n,b),fill=c,anchor=anch)
def matxt(x,y,s,sz=30,c=WH,maxwidth=940):
 q=io.BytesIO();math_to_image('$'+s+'$',q,prop=FontProperties(size=sz),dpi=120,format='png',color=c);q.seek(0);p=Image.open(q).convert('RGBA')
 a=np.array(p);rgb=np.array(tuple(bytes.fromhex(c[1:])));j=int(np.argmin(rgb));alpha=np.clip((255-a[:,:,j].astype(float))/(255-rgb[j]),0,1);a[:,:,:3]=rgb;a[:,:,3]=(255*alpha).astype('uint8');p=Image.fromarray(a)
 if p.width>maxwidth:p=p.resize((maxwidth,int(p.height*maxwidth/p.width)),Image.Resampling.LANCZOS)
 IM.alpha_composite(p,(x,y))
def rect(box,fill=PANEL,outline=LINE,r=24):D.rounded_rectangle(box,r,fill=fill,outline=outline,width=2)
def line(a,b,c=LINE,w=3):D.line((a,b),fill=c,width=w)
def arrow(a,b,c=CY,w=5,head=16):
 a=np.array(a);b=np.array(b);v=b-a;n=np.linalg.norm(v);u=v/n;per=np.array([-u[1],u[0]]);line(tuple(a),tuple(b),c,w);D.polygon([tuple(b),tuple(b-u*head+per*head*.42),tuple(b-u*head-per*head*.42)],fill=c)
def header(n,t,s):
 global IM,D
 IM=Image.new('RGBA',(1080,1350),BG);D=ImageDraw.Draw(IM)
 txt(55,43,'INTELLECTA  /  MATEMÁTICA DISCRETA',24,CY,True);txt(1025,43,f'CS053  •  {n}/4',24,MUT,False,'ra');txt(55,103,t,44,WH,True);txt(55,170,s,26,MUT);line((55,220),(1025,220),LINE,2)
def footer(t):line((55,1286),(1025,1286),LINE,2);txt(55,1300,t,20,MUT)
def save(n):IM.convert('RGB').save(OUT/f'CS053_v3.0_{n:02}.png')
def rows(vals,x,y,n=25,c=WH,step=40):
 for i,t in enumerate(vals):txt(x,y+i*step,t,n,c)
def sect(t,y):txt(65,y,t,25,CY,True)
def block(x,y,w,h,t,c):
 rect((x-w/2,y-h/2,x+w/2,y+h/2),BG,c,10);txt(x,y,t,25,c,True,'mm')
def word(s,x,y,c,side=52,colors=None):
 for j,ch in enumerate(s or 'ε'):
  xx=x+(j-(len(s or 'ε')-1)/2)*(side+7);block(xx,y,side,side,ch,colors[j] if colors else c)
header(1,'Alfabeto, cadena, lenguaje','Dos símbolos generan infinitas palabras')
rect((55,245,1025,620));txt(80,264,'Σ = {a,b} · ÁRBOL DE PALABRAS',24,CY,True)
levels=[['ε'],['a','b'],['aa','ab','ba','bb'],['aaa','aab','aba','abb','baa','bab','bba','bbb']]
pos=[]
for k,ws in enumerate(levels):
 coords=[(round(x),322+k*72) for x in np.linspace(240,840,len(ws))] if k else [(540,322)];pos.append(coords)
 if k:
  for i,(x,y) in enumerate(coords):line(pos[k-1][i//2],(x,y),LINE,3)
for k,ws in enumerate(levels):
 for (x,y),w in zip(pos[k],ws):block(x,y,72 if k==3 else 96,52,w,CY if k%2==0 else AM)
txt(85,573,'2ᵏ cadenas en nivel k · Σ⁰={ε}',24,WH,True)
sect('DEFINICIONES',645);rows(['Σ finito no vacío; una cadena es una secuencia finita.','ε: longitud 0; {ε}: cardinal 1; ∅: cardinal 0.','Un espacio es un símbolo si pertenece a Σ.'],65,686,25,WH,39)
matxt(65,823,r'|\Sigma^k|=|\Sigma|^k,\quad\Sigma^*=\bigcup_{k\geq0}\Sigma^k,\quad\Sigma^+=\Sigma^*\setminus\{\epsilon\}',22,CY)
matxt(65,914,r'L\subseteq\Sigma^*,\quad |uv|=|u|+|v|,\quad u\epsilon=\epsilon u=u',26)
sect('CONCATENACIÓN',1003);word('abbaa',540,1074,CY,58,[CY,CY,AM,AM,AM]);txt(540,1122,'ab + baa → abbaa; vu=baaab',26,WH,True,'mm');rows(['Asociativa, no conmutativa en general.','Ejemplo de clase: pisa + papeles = pisapapeles (11).'],65,1183,24,WH,40)
footer('Lenguaje finito o infinito; Σ* es infinito para Σ finito no vacío.');save(1)
header(2,'Operaciones y expresiones','Unión, concatenación y clausura de Kleene')
rect((55,245,1025,540));txt(80,267,'CONCATENAR L={a,ab} Y M={b}',24,CY,True)
word('a',300,360,CY);word('b',525,360,AM);arrow((585,360),(680,360),WH);word('ab',835,360,CY,52,[CY,AM])
word('ab',300,465,CY);word('b',525,465,AM);arrow((585,465),(680,465),WH);word('abb',835,465,CY,52,[CY,CY,AM])
matxt(65,570,r'L\cup M,\quad LM=\{uv:u\in L,v\in M\}=\{ab,abb\}',25,CY)
matxt(65,650,r'L(\epsilon)=\{\epsilon\},\quad L(\emptyset)=\emptyset,\quad L(a+b)=\{a,b\}',24)
matxt(65,730,r'L^0=\{\epsilon\},\quad L^*=\bigcup_{k\geq0}L^k,\quad L^+=\bigcup_{k\geq1}L^k',26,AM)
rows(['L⁺ puede contener ε si ε∈L. (ab)*={ε,ab,abab,…}.','Ejemplo clase: (10)*={ε,10,1010,…} ≠ (1+0)*.'],65,848,25,WH,39)
sect('PRIORIDAD: ESTRELLA → CONCATENACIÓN → UNIÓN',951)
matxt(65,992,r'10^*=\{1,10,100,\ldots\},\quad a+bc=\{a,bc\}',26)
matxt(65,1068,r'(a+b)c=\{ac,bc\},\quad a^*b^*=\{a^ib^j:i,j\geq0\}',25,CY)
rows(['+ (a|b) indica unión formal. (a+b)*ab termina en ab.','La estrella puede repetir cero veces.'],65,1167,24,WH,40)
footer('La concatenación no es producto cartesiano: genera nuevas cadenas.');save(2)
header(3,'Lema de bombeo','Una condición necesaria para regularidad')
sect('SI L ES REGULAR',251);matxt(65,295,r'\exists p\geq1,\quad\forall w\in L,\ |w|\geq p,\quad\exists x,y,z:\ w=xyz',25,CY)
matxt(65,385,r'|xy|\leq p,\quad |y|>0,\quad\forall i\geq0:\ xy^iz\in L',27)
rect((55,482,1025,874));txt(80,503,'ILUSTRACIÓN p=4 · w=aaaabbbb',25,CY,True)
word('aaaabbbb',540,605,CY,73,[CY]*4+[AM]*4)
rect((220,554,535,656),None,RED,10) if False else None
txt(380,682,'x,y solo en primeras p letras',23,MUT,True,'mm')
arrow((540,706),(540,743),WH)
word('aaabbbb',540,790,CY,73,[CY]*3+[AM]*4);txt(540,843,'i=0 · sobran b',24,RED,True,'mm')
sect('CONTRADICCIÓN GENERAL',910);matxt(65,951,r'L=\{a^nb^n:n\geq0\},\quad w=a^pb^p,\quad |w|=2p\geq p',25)
matxt(65,1035,r'y=a^k,\ k\geq1\quad\Rightarrow\quad xz=a^{p-k}b^p\notin L',27,AM)
rows(['Cualquier división válida tiene y dentro de las a.','Al bombear i=0 quedan menos a que b.'],65,1141,25,WH,41)
footer('La figura ilustra un caso; el argumento vale para cualquier p y división.');save(3)
header(4,'Regularidad y sus límites','La memoria finita no puede contar sin cota')
rect((55,245,1025,578));txt(80,266,'EL MISMO PATRÓN, CON Y SIN COTA',25,CY,True)
matxt(80,322,r'\{0^n1^n:1\leq n\leq100\}',27,CY);txt(80,399,'FINITO → REGULAR',26,CY,True)
matxt(80,459,r'\{0^n1^n:n\geq1\}',27,AM);txt(80,531,'SIN COTA → NO REGULAR',25,RED,True)
sect('REGULAR',610);rows(['Reconocible por autómata finito, equivalente a una','expresión regular formal. Todo lenguaje finito es regular.','Unión, concatenación y Kleene conservan regularidad.'],65,651,25,WH,40)
sect('NO REGULAR',804);rows(['aⁿbⁿ exige igualdad de cantidades sin límite; también','los palíndromos sobre un alfabeto de ≥2 símbolos, sin cota.','No basta comprobar ejemplos finitos.'],65,845,25,WH,40)
sect('ADVERTENCIA',997);rows(['El lema de bombeo es necesario, no suficiente. Mostrar','una descomposición que bombea no demuestra regularidad.','Motores de regex incorporan extensiones (p. ej.,','referencias hacia atrás) que pueden no ser regulares.'],65,1038,25,WH,41)
footer('La distinción regular/no regular es de teoría de lenguajes, no de sintaxis.');save(4)
thumb=Image.new('RGB',(540,675),BG)
for i,p in enumerate(sorted(OUT.glob('CS053_v3.0*.png'))):thumb.paste(Image.open(p).resize((270,337)),((i%2)*270,(i//2)*337))
thumb.save(OUT/'CS053_contact.jpg',quality=94)
