from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
from model import *
BG='#071A28';CY='#36E4DD';A='#FFC66D';WH='#F1FAFF';MU='#9CBBCB';R='#FF7A90';G='#88E8AD'
OUT=Path(__file__).parent.parent/'cs049';OUT.mkdir(exist_ok=True)
FNT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(s,b=False):return ImageFont.truetype(B if b else FNT,s)
def tx(d,x,y,s,size=30,c=WH,b=False):
 if x==62 and d.textlength(s,font=ft(size,b))>956:raise ValueError(s)
 d.text((x,y),s,font=ft(size,b),fill=c)
def page(n,title,sub):
 im=Image.new('RGB',(1080,1350),BG);d=ImageDraw.Draw(im);tx(d,62,52,'INTELLECTA  /  MATEMÁTICA DISCRETA',24,MU,True);d.line((62,108,1018,108),fill=CY,width=4)
 tx(d,62,142,title,54,CY,True);tx(d,62,218,sub,29,WH);d.line((62,1267,1018,1267),fill=CY,width=2);tx(d,62,1290,'CS049  •  SUCESIONES Y RECURRENCIAS',23,MU,True);tx(d,945,1290,f'{n}/6',23,MU,True);return im,d
def save(im,n):im.save(OUT/f'CS049_{n:02}.png')
def rows(d,lines,y=310):
 for s,size,c,b in lines:tx(d,62,y,s,size,c,b);y+=size+25
def chart(d,vals,y=580,height=310):
 fs=list(map(float,vals));lo=min(0,min(fs));hi=max(0,max(fs));s=height/(hi-lo);base=y+hi*s
 d.line((90,base,990,base),fill=MU,width=3)
 for i,v in enumerate(fs):
  x=115+i*850/(len(fs)-1);yy=base-v*s;co=CY if v>=0 else R
  d.line((x,base,x,yy),fill=co,width=6);d.ellipse((x-10,yy-10,x+10,yy+10),fill=co)
  d.text((x,yy-18 if v>=0 else yy+18),fmt(vals[i]),font=ft(25,True),fill=co,anchor='ms'if v>=0 else 'mt')
  d.text((x,y+height+75),str(i),font=ft(25),fill=MU,anchor='mm')
im,d=page(1,'Sucesiones','Índice discreto, fórmula explícita y recurrencia')
rows(d,[('a: ℕ₀ → ℝ ; aₙ = a(n)',42,CY,True),('Cada n entero no negativo selecciona un término.',29,WH,False),('a₀=7; aₙ=aₙ₋₁+2, n≥1',40,A,True),('Forma explícita: aₙ = 7+2n',37,WH,True)])
chart(d,ARITH,y=680,height=310)
rows(d,[('Una sucesión no es una curva continua.',34,CY,True),('Los puntos muestran exclusivamente índices enteros.',29,MU,False)],1105)
save(im,1)
im,d=page(2,'Condiciones iniciales','La misma recurrencia puede generar diferentes listas')
rows(d,[('aₙ = aₙ₋₁ + aₙ₋₂, n≥2',44,CY,True),('a₀=1, a₁=1 → 1, 1, 2, 3, 5, 8, …',33,A,True),('a₀=1, a₁=0 → 1, 0, 1, 1, 2, 3, …',33,G,True),('a₀=1, a₁=−1 → 1, −1, 0, −1, −1, −2, …',30,WH,True),('La recurrencia de Fibonacci clásica usa F₀=0, F₁=1.',28,MU,False),('Orden = mayor retardo efectivo.',37,CY,True),('aₙ=aₙ₋₁·aₙ₋₃ → orden 3; no lineal.',30,WH,False),('RLCC: aₙ=c₁aₙ₋₁+…+cₖaₙ₋ₖ+g(n)',37,A,True),('Coeficientes c constantes; cₖ≠0.',30,WH,False),('Homogénea si g(n)=0; no homogénea si no.',30,WH,False),('Orden k: k términos iniciales consecutivos.',33,CY,True)])
save(im,2)
im,d=page(3,'Primer orden','Recurrencia lineal homogénea')
rows(d,[('aₙ=caₙ₋₁, n≥1 → aₙ=a₀cⁿ',44,CY,True),('Si c=0: aₙ=0 para n≥1; a₀ se conserva.',28,MU,False),('10aₙ+4aₙ₋₁=0; a₀=3',37,WH,True),('aₙ=3(−2/5)ⁿ; a₄=48/625=0,0768',35,A,True)])
chart(d,ALT[:6],y=640,height=330)
rows(d,[('Si a₀≠0: |c|<1 → 0; |c|>1 → magnitud sin cota.',28,CY,True),('c=1 constante; c=−1 alterna; c<0 alterna signo.',28,WH,False),('Capital: Cₙ=C₀(1+p)ⁿ sin aportes ni costos.',30,MU,False)],1075)
save(im,3)
im,d=page(4,'Segundo orden','Método de la ecuación característica')
rows(d,[('aₙ=p aₙ₋₁+q aₙ₋₂, q≠0, n≥2',40,CY,True),('Sustituir aₙ=rⁿ → r²−pr−q=0.',39,WH,True),('Raíces reales distintas:',34,A,True),('aₙ = A r₁ⁿ+B r₂ⁿ',43,WH,True),('Raíz doble r≠0:',34,A,True),('aₙ = (A+Bn)rⁿ',43,WH,True),('Raíces complejas conjugadas:',34,A,True),('r = ρ(cos θ ± i sin θ)',41,WH,True),('aₙ=ρⁿ[A cos(nθ)+B sin(nθ)]',40,CY,True),('A y B se determinan con dos datos iniciales.',30,MU,False),('Verificar la ecuación y los dos datos.',34,G,True)])
save(im,4)
im,d=page(5,'Raíces reales','Ejemplos verificados: distinta y doble')
rows(d,[('aₙ=3aₙ₋₁−2aₙ₋₂; a₀=1, a₁=0',34,CY,True),('r²−3r+2=0 → raíces 1 y 2',34,WH,False),('A+B=1; A+2B=0 → A=2, B=−1',32,WH,False),('aₙ=2−2ⁿ',44,A,True),('1, 0, −2, −6, −14, −30, …',34,MU,False),('2aₙ₊₂−4aₙ₊₁+2aₙ=0; a₀=11, a₁=7',32,CY,True),('(r−1)²=0 → raíz doble r=1',34,WH,False),('A=11; A+B=7 → B=−4',34,WH,False),('aₙ=11−4n',44,A,True),('11, 7, 3, −1, −5, −9, …',35,MU,False),('Verificar sustituyendo en la recurrencia.',30,G,True)])
save(im,5)
im,d=page(6,'Raíces complejas','Ejemplo 4aₙ+aₙ₋₂=0; a₀=−1, a₁=1')
rows(d,[('r²=−1/4 → r=±i/2',45,CY,True),('ρ=1/2; θ=π/2',36,WH,True),('aₙ=(1/2)ⁿ[−cos(nπ/2)+2sin(nπ/2)]',37,A,True)])
chart(d,COMPLEX[:6],y=560,height=335)
rows(d,[('−1, 1, 1/4, −1/4, −1/16, 1/16, …',34,WH,True),('aₙ=−aₙ₋₂/4: alterna cada dos posiciones.',29,CY,True),('El módulo del modo complejo es 1/2.',29,MU,False),('La evolución se amortigua con n.',30,WH,False)],995)
save(im,6)
