from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
from models import *
BG='#071A28';C='#35E4DE';A='#FFC66D';W='#F5F8FA';M='#9CB8C6';E='#315568';PN='#102B3B';G='#9DEB75'
def f(n,b=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
def tx(s,x,y,n=37,col=W,b=False,w=960):
 font=f(n,b)
 while d.textlength(s,font=font)>w:n-=1;font=f(n,b)
 d.text((x,y),s,font=font,fill=col)
def card(y,h,title,lines):
 d.rounded_rectangle((60,y,1020,y+h),radius=18,fill=PN,outline=E,width=2);tx(title,86,y+20,42,C,True,900)
 for i,l in enumerate(lines):tx(l,86,y+80+i*52,37,W,False,900)
def start(n,title,sub):
 global im,d
 im=Image.new('RGB',(1080,1350),BG);d=ImageDraw.Draw(im);tx('INTELLECTA',60,35,26,M,True);tx('CRIPT. SIMÉTRICA · CS048',550,35,26,M)
 tx(title,60,100,59,W,True);tx(sub,60,185,38,C);d.line((60,245,1020,245),fill=E,width=3)
 tx('MATEMÁTICA DISCRETA',60,1290,26,M,True);tx(f'{n}/4',955,1290,26,M)
def end(n):Path('CS048').mkdir(exist_ok=True);im.save(f'CS048/CS048_{n:02}.png',optimize=True)
start(1,'Bloque frente a flujo','Dos formas de construir cifradores')
card(270,225,'AES: bloque fijo',['128 bits por bloque; claves de 128/192/256 bits.','Cada clave induce una permutación.'])
card(515,225,'Flujo de claves',['cᵢ=mᵢ⊕kᵢ. ChaCha20: ejemplo moderno.','No equivale a un cifrador de bloque de 1 bit.'])
card(760,225,'Modos',['CTR: kᵢ=Eₖ(contadorᵢ); no repetir contador con K.','ECB: bloques iguales revelan patrones.'])
card(1005,230,'Integridad y confidencialidad',['AEAD: AES-GCM y ChaCha20-Poly1305.','No confundir cifrado y autenticación.']);end(1)
start(2,'Vernam y One-Time Pad','XOR: c=m⊕k; m=c⊕k')
card(270,235,'Ejemplo exacto: 16 bits',['BECA: 1011 1110 1100 1010','FE12: 1111 1110 0001 0010','40D8: 0100 0000 1101 1000'])
card(525,225,'OTP: condiciones',['Clave uniforme, independiente del mensaje, secreta;','misma longitud y se usa una sola vez.'])
card(770,230,'Secreto perfecto',['P(C=c|M=m)=2⁻ᵗ, para mensajes de t bits.','P(M=m|C=c)=P(M=m) si P(C=c)>0.'])
card(1020,220,'Reutilización',['c₁⊕c₂=m₁⊕m₂; relación entre mensajes.','OTP no garantiza integridad ni autenticidad.']);end(2)
start(3,'LFSR y período','Desplazamiento lineal sobre GF(2)')
card(270,225,'Modelo',['(a,b,c,d) → (a⊕d,a,b,c); salida d.','Semilla 0110; C(D)=1+D+D⁴ primitivo.'])
d.rounded_rectangle((60,515,1020,915),radius=18,fill=PN,outline=E,width=2)
tx('Registro realimentado',85,535,42,C,True)
xs=[235,435,635,835];yy=725
for i,x in enumerate(xs):
 d.rounded_rectangle((x-60,yy-50,x+60,yy+50),radius=8,outline=C,width=4,fill=BG);tx(str(SEED[i]),x-14,yy-30,48,W)
 tx('D'+str(3-i),x-25,yy+67,30,M)
for i in range(3):
 x=xs[i]+60;z=xs[i+1]-60;d.line((x,yy,z,yy),fill=A,width=4);d.polygon([(z,yy),(z-14,yy-7),(z-14,yy+7)],fill=A)
d.line((235,yy-50,235,635,535,635),fill=A,width=4);d.line((835,yy-50,835,635,535,635),fill=A,width=4)
d.ellipse((513,613,557,657),fill=PN,outline=A,width=3);tx('⊕',519,613,30,A)
d.line((535,613,535,600,110,600,110,yy,175,yy),fill=A,width=4);d.polygon([(175,yy),(161,yy-7),(161,yy+7)],fill=A)
d.line((895,yy,972,yy),fill=A,width=4);d.polygon([(972,yy),(958,yy-7),(958,yy+7)],fill=A);tx('sale d',852,822,28,A)
tx('nuevo bit D₃⊕D₀; se desplaza hacia D₀',85,860,33,W)
card(935,300,'Período y límites',['T=15=2⁴−1, semilla nula es estado fijo.','Primitivo implica irreducible, no al revés.','Período máximo no implica seguridad.']);end(3)
start(4,'Propiedades m-secuencia','Postulados de Golomb')
card(270,220,'Balance',['011001000111101','8 unos y 7 ceros; |N₁−N₀|=1.'])
card(510,215,'Rachas cíclicas',['Longitud 1: 4; longitud 2: 2.','Longitud 3: una de ceros; 4: una de unos.'])
d.rounded_rectangle((60,745,1020,1085),radius=18,fill=PN,outline=E,width=2);tx('Autocorrelación periódica',85,763,40,C,True)
x0,x1=150,950;y0=1010;y15=843;d.line((x0,y0,x1,y0),fill=M,width=3)
for i,z in enumerate(AC):
 x=x0+(x1-x0)*i/14;y=y0-(y0-y15)*z/15
 d.line((x,y0,x,y),fill=A if i==0 else C,width=5);d.ellipse((x-5,y-5,x+5,y+5),fill=A if i==0 else C)
tx('15',100,830,28,M);tx('−1',95,1020,28,M);tx('τ=0',135,1040,27,M);tx('14',925,1040,27,M)
tx('Coincidencias − diferencias: C(0)=15; C(τ)=−1.',82,1105,34,W)
tx('1≤τ≤14 · no normalizada; no garantiza seguridad.',82,1160,34,A);end(4)
