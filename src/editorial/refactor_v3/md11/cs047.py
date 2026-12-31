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
def header(n,t,sub):
 global IM,D
 IM=Image.new('RGBA',(1080,1350),BG);D=ImageDraw.Draw(IM)
 logo=Image.open(OUT.parent/'source/output/MD11/frames/CS047_01.png').convert('RGBA').crop((55,69,107,127));a=np.array(logo);bg=a[0,0,:3];diff=np.max(np.abs(a[:,:,:3].astype(int)-bg),axis=2);a[:,:,3]=np.where(diff>24,255,0).astype('uint8');logo=Image.fromarray(a).resize((36,40),Image.Resampling.LANCZOS);IM.alpha_composite(logo,(55,36))
 txt(104,42,'INTELLECTA  /  RSA MATEMÁTICO',24,CY,True);txt(1025,42,f'CS047  •  {n}/4',24,MUT,False,'ra');txt(55,100,t,44,WH,True);txt(55,169,sub,27,MUT);line((55,220),(1025,220),LINE,2)
def footer(t):line((55,1286),(1025,1286),LINE,2);txt(55,1300,t,21,MUT)
def save(n):IM.convert('RGB').save(OUT/f'CS047_v3.0_{n:02}.png')
def rows(lines,x,y,n=26,c=WH,step=43):
 for i,t in enumerate(lines):txt(x,y+i*step,t,n,c)
from math import gcd
P,Q,N,E,DV,PHI=13,19,247,17,89,216;MSG='CRIPTO';ASCII=list(map(ord,MSG));C=[pow(a,E,N)for a in ASCII];FIX=[v for v in range(N)if pow(v,E,N)==v]
def grid(x,y,sz,kind):
 for v in range(N):
  r,c=divmod(v,Q);cl=CY if kind=='phi' and gcd(v,N)==1 else RED if kind=='phi' else AM if v in FIX else LINE
  D.rectangle((x+c*sz,y+r*sz,x+(c+1)*sz-2,y+(r+1)*sz-2),fill=cl)
def block(x,y,w,h,t,sub,col=CY):
 rect((x-w/2,y-h/2,x+w/2,y+h/2),BG,col,15);txt(x,y-12,t,26,col,True,'mm');txt(x,y+21,sub,22,WH,False,'mm')
def table(x,y,w,h,headers,vals,selected=()):
 nc=len(headers);nr=len(vals);dx=w/nc;dy=h/(nr+1)
 for r in range(nr+1):
  for c in range(nc):
   xx=x+(c+.5)*dx;yy=y+(r+.5)*dy
   if r==0:txt(xx,yy,headers[c],21,MUT,True,'mm')
   else:
    col=AM if r-1 in selected else WH;rect((xx-dx/2+3,yy-dy/2+3,xx+dx/2-3,yy+dy/2-3),BG,AM if r-1 in selected else LINE,8);txt(xx,yy,str(vals[r-1][c]),24,col,False,'mm')
header(1,'Generar claves RSA','Dos primos, un módulo y un inverso')
rect((55,247,1025,665));txt(79,266,'247 RESIDUOS (13 × 19)',24,CY,True);grid(80,320,25,'phi')
txt(80,650,'',20)
txt(594,322,'p = 13 · q = 19',26,WH,True)
matxt(594,374,r'n=pq=247',30,CY,maxwidth=405)
txt(594,447,'216 coprimos',28,CY,True)
txt(594,492,'31 no coprimos',27,RED,True)
txt(594,544,'Cada celda: 19r+c',22,MUT)
txt(594,582,'r=0…12, c=0…18',22,MUT)
txt(65,694,'FUNCIÓN DE EULER',24,CY,True)
matxt(65,730,r'\varphi(n)=(p-1)(q-1)=12\cdot18=216',27)
matxt(65,800,r'\varphi(n)=n\prod_{p\mid n}\left(1-\frac{1}{p}\right)',23,CY)
txt(65,895,'La primera fórmula vale para dos primos distintos.',25,WH)
txt(65,930,'EXPONENTES Y CLAVES',24,CY,True)
matxt(65,965,r'1<e<\varphi(n),\quad\mathrm{MCD}(e,\varphi(n))=1',24)
matxt(65,1030,r'e=17,\quad d=89,\quad 17\cdot89=7\cdot216+1',26,AM)
matxt(65,1105,r'k_{\rm pub}=(17,247),\quad k_{\rm priv}=(89,247)',24,CY)
txt(65,1174,'También privada (d,p,q)=(89,13,19); p,q,d secretos.',25,WH)
txt(65,1221,'Inverso: ed≡1 mod φ(n); también puede usarse λ(n).',24,MUT)
footer('Parámetros de juguete: no aportan seguridad real.');save(1)
header(2,'Cifrado y descifrado','Exponenciación modular · ejemplo CRIPTO')
rect((55,247,1025,669));txt(75,268,'CUADRADOS SUCESIVOS · MOD 247',23,CY,True)
table(78,306,442,310,['potencia','residuo'],[('67'+str(i).translate(str.maketrans('0123456789','⁰¹²³⁴⁵⁶⁷⁸⁹')),pow(67,i,N))for i in[1,2,4,8,16]],(0,4))
table(543,306,460,310,['potencia','residuo'],[('97'+str(i).translate(str.maketrans('0123456789','⁰¹²³⁴⁵⁶⁷⁸⁹')),pow(97,i,N))for i in[1,2,4,8,16,32,64]],(0,3,4,6))
txt(85,628,'17=16+1',23,AM,True);txt(552,628,'89=64+16+8+1',23,AM,True)
matxt(65,707,r'0\leq m,c<n,\quad c=m^e\ \mathrm{mod}\ n,\quad m=c^d\ \mathrm{mod}\ n',24)
matxt(65,781,r'67^{17}\equiv42\cdot67\equiv97\ (\mathrm{mod}\ 247)',25,CY)
matxt(65,845,r'97^{89}\equiv74\cdot100\cdot237\cdot97\equiv67\ (\mathrm{mod}\ 247)',22,AM)
txt(65,910,'EL EJEMPLO COMPLETO',23,CY,True)
for j,(ch,a,c) in enumerate(zip(MSG,ASCII,C)):
 x=115+j*171;txt(x,954,ch,26,WH,True,'mm');txt(x,997,str(a),27,CY,True,'mm');arrow((x,1017),(x,1050),WH,3,11);txt(x,1070,str(c),27,AM,True,'mm')
matxt(65,1120,r'ed\equiv1\ (\mathrm{mod}\ \varphi(n))\ \Rightarrow\ (m^e)^d\equiv m\ (\mathrm{mod}\ n)',22)
txt(65,1209,'Euler para unidades; Fermat y CRT para todos los residuos.',24,MUT)
footer('ASCII carácter a carácter es didáctico: nunca un esquema seguro.');save(2)
header(3,'Puntos fijos','Cifrar puede dejar un residuo igual; sigue siendo válido')
rect((55,247,1025,654));grid(80,302,26,'fix');txt(605,582,'15 de 247',26,AM,True)
txt(605,282,'mᵉ ≡ m (mod n)',27,AM,True)
txt(605,333,'Casos siempre válidos:',22,MUT);txt(605,369,'0, 1, n−1 (e impar)',25,WH,True)
txt(605,425,'Otros doce en n=247.',24,WH)
txt(605,482,'232 cambian.',25,CY,True);txt(605,537,'Cada celda: 19r+c',22,MUT)
txt(65,681,'CONTEO POR PRIMOS Y CRT',24,CY,True)
matxt(65,722,r'(1+\mathrm{MCD}(e-1,p-1))(1+\mathrm{MCD}(e-1,q-1))',24)
matxt(65,790,r'(1+\mathrm{MCD}(16,12))(1+\mathrm{MCD}(16,18))=5\cdot3=15',23,CY)
txt(65,865,'RESIDUOS MÓDULO 13 Y 19',24,CY,True)
rows(['mod 13: 0, 1, 5, 8, 12.   mod 19: 0, 1, 18.','Cada pareja tiene un único representante por CRT.'],65,906,26,step=40)
txt(65,1028,'LISTA EXACTA DE PUNTOS FIJOS',24,AM,True)
rows(['0, 1, 18, 38, 39, 57, 77, 96,','151, 170, 190, 208, 209, 229, 246.'],65,1070,27,AM,step=41)
txt(65,1180,'Son entradas válidas, no imposibilidades de cifrado.',26,WH)
txt(65,1220,'RSA elemental es determinista; no invalida RSA moderno.',24,MUT)
footer('p,q primos distintos; el conteo usa raíces no nulas en el grupo.');save(3)
header(4,'RSA en la práctica','La primitiva matemática no es un esquema seguro')
rect((55,247,1025,760));txt(80,269,'RSAES-OAEP · CODIFICACIÓN ALEATORIZADA',24,CY,True)
block(264,372,330,85,'Mensaje M','entrada de datos',CY);block(810,372,330,85,'Semilla aleatoria','generada por el esquema',AM)
block(540,495,360,92,'EME-OAEP','codificación',CY);arrow((264,418),(440,450),CY);arrow((810,418),(644,450),AM)
block(540,610,360,78,'Representante m','entero',CY);arrow((540,542),(540,570),CY)
block(540,712,360,74,'RSAEP → c','exponenciación',AM);arrow((540,650),(540,673),CY)
txt(65,793,'RSAES-OAEP  ·  RFC 8017',25,CY,True)
rows(['Codificación aleatorizada más RSAEP. No cifrar','carácter a carácter; n=247 no admite esta codificación.'],65,835,26,step=41)
txt(65,950,'RSASSA-PSS',25,AM,True);txt(65,991,'Es un esquema distinto: firma digital, no cifrado.',27,WH)
txt(65,1065,'PRECAUCIÓN',24,RED,True)
rows(['Factorizar n permite recuperar d. No se afirma','equivalencia general entre invertir RSA y factorizar.','Los primos diminutos son solo didácticos.'],65,1104,26,step=38)
footer('Usá bibliotecas, parámetros validados y esquemas estandarizados.');save(4)
contact=Image.new('RGB',(1080,1350),BG)
for i in range(4):contact.paste(Image.open(OUT/f'CS047_v3.0_{i+1:02}.png').resize((540,675),Image.Resampling.LANCZOS),((i%2)*540,(i//2)*675))
contact.save(OUT/'CS047_contact.jpg',quality=95)
