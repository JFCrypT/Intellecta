from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
BG='#071A28';C='#35E4DE';A='#FFC66D';W='#F5F8FA';M='#9CB8C6';E='#315568';PN='#102B3B';G='#9DEB75'
def f(n,b=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
def tx(s,x,y,n=37,col=W,b=False,w=960):
 font=f(n,b)
 while d.textlength(s,font=font)>w:n-=1;font=f(n,b)
 d.text((x,y),s,font=font,fill=col)
def card(y,h,title,lines):
 d.rounded_rectangle((60,y,1020,y+h),radius=18,fill=PN,outline=E,width=2);tx(title,86,y+20,42,C,True,900)
 for i,l in enumerate(lines):tx(l,86,y+79+i*53,38,W,False,900)
def start(n,title,sub):
 global im,d
 im=Image.new('RGB',(1080,1350),BG);d=ImageDraw.Draw(im)
 tx('INTELLECTA',60,35,26,M,True);tx('MATEMÁTICA DISCRETA · CS045',510,35,26,M)
 tx(title,60,100,60,W,True);tx(sub,60,185,38,C);d.line((60,245,1020,245),fill=E,width=3)
 tx('ARITMÉTICA MODULAR',60,1290,26,M,True);tx(f'{n}/5',955,1290,26,M)
def end(n):Path('CS045').mkdir(exist_ok=True);im.save(f'CS045/CS045_{n:02}.png',optimize=True)
start(1,'Estructuras algebraicas','Propiedades de una operación interna')
card(270,220,'Semigrupo → monoide',['Cierre + asociatividad; (a·b)·c = a·(b·c).','Monoide: además existe neutro e.'])
card(510,225,'Grupo → grupo abeliano',['Monoide + inverso para cada elemento.','Abeliano: además a·b = b·a.'])
card(755,230,'Anillo',['Grupo abeliano para suma; producto asociativo.','Distributividad del producto respecto de la suma.'])
card(1005,230,'Cuerpo',['Anillo conmutativo con 1 ≠ 0; todo no nulo invertible.','ℤₚ es cuerpo si p primo; ℤ₆ no: 2·3 ≡ 0 mod 6.']);end(1)
start(2,'Congruencias e inversos','a ≡ b (mod n) ⇔ n divide a−b; n≥2')
card(270,220,'Clases de residuos',['ℤₙ: representantes 0, …, n−1.','79 ≡ 3 (mod 4); 17 ≡ 3 (mod 7).'])
card(510,220,'Operar y reducir',['5+4 ≡ 2 (mod 7). Congruencia preserva + y ·.','Inverso aditivo de 4 en ℤ₇: 3; 4+3 ≡ 0.'])
card(750,235,'Inverso multiplicativo',['Existe si y solo si MCD(a,n)=1.','8·7=56 ≡ 1 mod 11; luego 8⁻¹ ≡ 7.','3·5 ≡ 1 mod 7; luego 3⁻¹ ≡ 5.'])
card(1005,230,'División: cuidado',['2·3 ≡ 0 (mod 6) aunque 2,3 no nulos.','No se cancela un factor sin revisar su MCD.']);end(2)
start(3,'Ecuaciones lineales','ax ≡ b (mod n), d=MCD(a,n)')
card(270,200,'Existencia',['Si d divide b: d clases módulo n.','Si d no divide b: no hay solución.'])
card(490,350,'Ejemplo: 8x ≡ 12 (mod 28)',['d=4; ecuación reducida: 2x ≡ 3 (mod 7).','Inverso 2⁻¹ ≡ 4 (mod 7).','x ≡ 12 ≡ 5 (mod 7).','x(k)=12+7k, k entero.','Soluciones módulo 28: 5,12,19,26.'])
card(860,210,'Caso pequeño',['4x ≡ 2 mod 6: x ≡ 2 o 5 mod 6.','8≡2 y 20≡2 mod 6; d=2.'])
card(1090,165,'Sin solución',['4x ≡ 1 mod 6; 5x ≡ 2 mod 10.']);end(3)
start(4,'Teorema chino del resto','Módulos coprimos dos a dos')
card(270,220,'Construcción',['N=∏ nᵢ; Nᵢ=N/nᵢ; Nᵢyᵢ ≡ 1 (mod nᵢ).','x = Σ aᵢNᵢyᵢ mod N. Única clase módulo N.'])
cols=['aᵢ','nᵢ','Nᵢ','yᵢ','aᵢNᵢyᵢ'];xs=[100,280,460,640,810]
for x,s in zip(xs,cols):tx(s,x,525,35,C,True,160)
for i,row in enumerate([[2,5,42,3,252],[0,2,105,1,0],[-1,7,30,4,-120],[2,3,70,1,140]]):
 y=585+i*61
 for x,s in zip(xs,row):tx(str(s),x,y,35,A if x==810 else W,False,160)
 d.line((75,y+48,1005,y+48),fill=E,width=1)
tx('252+0−120+140 = 272 ≡ 62 (mod 210)',70,850,40,G,True);tx('62 mod (5,2,7,3) = (2,0,6,2)',70,923,38,W);tx('x(k)=62+210k; ejemplo menor: 8 (mod 15)',70,985,37,W)
card(1050,205,'Módulos no coprimos',['Para dos: MCD(m,n) | (a−b). Si existe,','única clase mod mcm. Par ≠ impar: incompatible.']);end(4)
start(5,'Unidades y generadores','Grupo multiplicativo módulo n')
card(270,230,'Unidades',['ℤₙ* = {a ∈ ℤₙ : MCD(a,n)=1}.','Para primo p, ℤₚ* es cíclico de orden p−1.'])
card(530,300,'Ejemplo: p=11, g=2',['Potencias de 2 módulo 11:','1 → 2 → 4 → 8 → 5 → 10','→ 9 → 7 → 3 → 6 → 1','Orden de 2: 10. Recorre todos los no nulos.'])
card(855,380,'Criterio de generador',['Para cada primo q que divide p−1:','g^((p−1)/q) no es congruente con 1 mod p.','p=11: p−1=10=2·5.','2⁵ ≡ 10 y 2² ≡ 4 mod 11.','Por lo tanto, 2 genera ℤ₁₁*.']);end(5)
