from PIL import Image,ImageDraw,ImageFont
from model import *
from pathlib import Path
BG='#071A28';CY='#36E4DD';A='#FFC66D';WH='#F1FAFF';MU='#9CBBCB';R='#FF7A90';G='#88E8AD'
OUT=Path(__file__).parent.parent/'cs046';OUT.mkdir(exist_ok=True)
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(s,b=False):return ImageFont.truetype(B if b else F,s)
def tx(d,x,y,s,size=30,c=WH,b=False):
 if x==62 and d.textlength(s,font=ft(size,b))>956:raise ValueError(s)
 d.text((x,y),s,font=ft(size,b),fill=c)
def page(n,title,sub):
 im=Image.new('RGB',(1080,1350),BG);d=ImageDraw.Draw(im);tx(d,62,52,'INTELLECTA  /  MATEMÁTICA DISCRETA',24,MU,True);d.line((62,108,1018,108),fill=CY,width=4)
 tx(d,62,142,title,54,CY,True);tx(d,62,218,sub,29,WH);d.line((62,1267,1018,1267),fill=CY,width=2);tx(d,62,1290,'CS046  •  CIFRADORES CLÁSICOS',23,MU,True);tx(d,945,1290,f'{n}/6',23,MU,True);return im,d
def save(im,n):im.save(OUT/f'CS046_{n:02}.png')
def cell(d,p,s,w,h,c=CY,sz=33):
 x,y=p;d.rounded_rectangle((x-w/2,y-h/2,x+w/2,y+h/2),radius=7,outline=c,width=3,fill='#142C39');d.text((x,y),s,font=ft(sz,True),fill=c,anchor='mm')
im,d=page(1,'Cifrar y descifrar','Alfabeto, mensaje, criptograma y espacio de claves')
for y,t,c in [(365,'Texto plano m ∈ M',CY),(600,'Criptograma c ∈ C',A),(835,'Texto recuperado m',CY)]:cell(d,(540,y),t,720,114,c,37)
for y,t,c in [(483,'Eₖ(m) = c',CY),(718,'Dₖ(c) = m',A)]:
 d.line((540,y-55,540,y+50),fill=c,width=5);d.polygon([(540,y+64),(528,y+42),(552,y+42)],fill=c);tx(d,585,y-22,t,31,c,True)
tx(d,62,952,'Dₖ(Eₖ(m)) = m',45,CY,True)
tx(d,62,1025,'En César y Vigenère, la clave fija una permutación.',28)
tx(d,62,1090,'Kerckhoffs: la seguridad no depende de ocultar',29)
tx(d,62,1134,'el diseño del algoritmo; depende de la clave.',29)
tx(d,62,1190,'Reversible no significa criptográficamente seguro.',27,MU)
save(im,1)
im,d=page(2,'César','Alfabeto español de 27 símbolos, incluida Ñ')
for i,char in enumerate(AL):
 r=i//14;j=i%14;x=98+j*68;y=333+r*115
 cell(d,(x,y),char,62,62,CY if char!='Ñ'else A,30);d.text((x,y+47),str(i),font=ft(22),fill=MU,anchor='mm')
tx(d,62,568,'cᵢ = (mᵢ+k) mod 27',42,CY,True);tx(d,62,631,'mᵢ = (cᵢ−k) mod 27',42,A,True)
tx(d,62,716,'Ejemplo de clase: CALCO, k=16',34,WH,True)
for i,(m,c)in enumerate(zip('CALCO','RPARE')):
 x=190+i*175;cell(d,(x,812),m,114,76,CY);cell(d,(x,927),c,114,76,A)
 d.line((x,855,x,881),fill=MU,width=4);d.polygon([(x,889),(x-7,875),(x+7,875)],fill=MU)
tx(d,62,1001,'CALCO → RPARE → CALCO',38,A,True)
tx(d,62,1070,'HOLA, k=3 → KRÑD; Z+3 → C.',32)
tx(d,62,1130,'27 desplazamientos distintos, incluido k=0.',31)
tx(d,62,1183,'Sustitución fija, no apta para proteger datos.',27,MU)
save(im,2)
im,d=page(3,'Vigenère','La palabra clave se repite cíclicamente')
cols=[(285+i*151)for i in range(5)]
for y,s,lab,c in [(360,'CALCO','Mensaje',CY),(482,'DOSDO','Clave',MU),(604,'FODFD','Resultado',A)]:
 tx(d,62,y-17,lab,27,c,True)
 for i,ch in enumerate(s):cell(d,(cols[i],y),ch,112,80,c)
tx(d,62,733,'cᵢ = (mᵢ+kᵢ) mod 27',43,CY,True);tx(d,62,799,'mᵢ = (cᵢ−kᵢ) mod 27',43,A,True)
tx(d,62,881,'kᵢ = clave[i mod t], con t = longitud de clave.',29)
tx(d,62,946,'CALCO + DOSDO → FODFD (clase).',32,WH,True)
tx(d,62,1010,'HOLA + SOLS → ZDVS.',32)
tx(d,62,1080,'Si t=3, posiciones 1,4,7 usan el mismo desplazamiento.',25)
tx(d,62,1140,'Clave periódica ≠ OTP; deja regularidades.',30,MU)
save(im,3)
im,d=page(4,'Cuadrado de Polybius','Tabla 5×5; fila primero, columna después')
w=108;cx=535;cy=625
for j in range(5):d.text((cx+(j-2)*w,cy-3*w),str(j+1),font=ft(37,True),fill=A,anchor='mm')
for i,row in enumerate(PGRID):
 d.text((cx-3*w,cy+(i-2)*w),str(i+1),font=ft(37,True),fill=A,anchor='mm')
 for j,c in enumerate(row):cell(d,(cx+(j-2)*w,cy+(i-2)*w),'I/J'if c=='I'else c,103,103,A if c in 'HOLA'else CY,35)
tx(d,62,922,'HOLA → 23 34 31 11',42,A,True)
tx(d,62,988,'23 → H, 34 → O, 31 → L, 11 → A.',33)
tx(d,62,1053,'24 = I/J; sin contexto hay ambigüedad.',32)
tx(d,62,1122,'Variante A–Z, sin Ñ, con I y J fusionadas.',30)
tx(d,62,1180,'No confundir esta tabla con el alfabeto de 27.',27,MU)
save(im,4)
im,d=page(5,'Polybius: ejemplo','El mensaje y código exactos de la clase')
for i,w in enumerate('SE ACERCA EL ENEMIGO'.split()):
 y=335+i*177;tx(d,62,y,w,40,CY,True)
 for j,ch in enumerate(w):cell(d,(102+j*117,y+104),PENC[ch],99,73,A,30)
tx(d,62,1065,'4315 111315421311 1531 15331532242234',29,A,True)
tx(d,62,1136,'24: I/J · la tabla no recupera cuál de las dos era.',27)
tx(d,62,1190,'Tabla pública: codificación, no protección moderna.',26,MU)
save(im,5)
im,d=page(6,'Límites y objetivos','Reversibilidad es necesaria, pero no basta')
for i,(t,desc,col) in enumerate([('César','27 desplazamientos posibles',CY),('Vigenère','período de clave: regularidades',A),('Polybius','tabla pública: sin secreto',G)]):
 y=322+i*127;cell(d,(540,y),t,700,70,col,35);tx(d,190,y+44,desc,26,MU)
tx(d,62,744,'OTP: clave uniforme, independiente, tan larga',31,CY,True);tx(d,62,791,'como el mensaje y usada una sola vez.',31,CY,True)
tx(d,62,873,'Simétrico: secreto compartido.',31);tx(d,62,929,'Asimétrico: claves pública y privada asociadas.',29)
tx(d,62,1000,'Confidencialidad no equivale a integridad',32,A,True);tx(d,62,1047,'o autenticidad.',32,A,True)
tx(d,62,1115,'Un hash solo no autentica el origen de un mensaje.',26,MU)
tx(d,62,1172,'En sistemas reales: primitivas y protocolos validados.',26,MU)
save(im,6)
