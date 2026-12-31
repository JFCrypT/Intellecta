from PIL import Image,ImageDraw,ImageFont
import numpy as np
from pathlib import Path
O=Path('CS020');O.mkdir(exist_ok=True)
BG='#071A28';C='#35E4DE';A='#FFC66D';W='#F5F8FA';M='#9EB2C4';D='#294455';PANEL='#102B3B'
REG='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def F(n,b=False):return ImageFont.truetype(BOLD if b else REG,n)
def tx(d,s,x,y,size=37,c=W,b=False,anchor='la',maxw=958):
    f=F(size,b)
    while d.textlength(s,font=f)>maxw and size>18:size-=1;f=F(size,b)
    d.text((x,y),s,font=f,fill=c,anchor=anchor)
def para(d,s,x,y,size=29,c=M,maxw=920,leading=38):
    ls=[];l=''
    for word in s.split():
        z=(l+' '+word).strip()
        if d.textlength(z,font=F(size))>maxw and l:ls.append(l);l=word
        else:l=z
    if l:ls.append(l)
    for i,l in enumerate(ls):tx(d,l,x,y+i*leading,size,c,maxw=maxw)
    return y+len(ls)*leading
def card(d,y,h,title,col=C):
    d.rounded_rectangle((55,y,1025,y+h),radius=24,fill=PANEL,outline=D,width=2);tx(d,title,80,y+20,30,col,True,maxw=920)
def base(n,title,sub):
    im=Image.new('RGB',(1080,1350),BG);d=ImageDraw.Draw(im)
    tx(d,'INTELLECTA / '+('CONTROL' if n==5 else 'CÁLCULO NUMÉRICO'),60,30,25,C,True)
    tx(d,'CS020 · INTEGRACIÓN NUMÉRICA',60,70,28,M)
    d.line((60,116,1020,116),fill=D,width=2)
    tx(d,title,60,147,55,W,True);tx(d,sub,60,220,32,M)
    d.line((60,1275,1020,1275),fill=D,width=2)
    tx(d,'CONOCIMIENTO EN MOVIMIENTO',60,1292,23,M);tx(d,f'{n:02}/05',1020,1292,23,M,anchor='ra')
    return im,d
def graph(d,mode,y=405,x=85,w=890,h=250,b=2,ymax=4.3,f=lambda x:x*x):
    p=lambda x1,y1:(x+w*x1/b,y+h-h*y1/ymax)
    # Draw filled numerical cells, then true function and nodes.
    for a,z in zip(np.linspace(0,b,5)[:-1],np.linspace(0,b,5)[1:]):
        l=f(a);r=f(z) if mode!='left' else l
        if mode!='simpson':
            d.polygon([p(a,0),p(a,l),p(z,r),p(z,0)],fill='#18505B',outline=C,width=3)
    if mode=='simpson':
        xx=np.linspace(0,b,200);d.polygon([p(0,0)]+[p(x,f(x)) for x in xx]+[p(b,0)],fill='#18505B')
    d.line([p(0,0),p(b,0)],fill=M,width=2);d.line([p(0,0),p(0,ymax)],fill=M,width=2)
    xx=np.linspace(0,b,200);d.line([p(x,f(x)) for x in xx],fill=A,width=5)
    for x1 in np.linspace(0,b,5):
        xx,yy=p(x1,f(x1));d.ellipse((xx-6,yy-6,xx+6,yy+6),fill=W)
        tx(d,f'{x1:g}',xx,y+h+10,23,M,anchor='ma')
    
    for val in [1,2,3,4]:tx(d,str(val),x-12,p(0,val)[1]-11,22,M,anchor='ra')
    tx(d,'x',x+w+18,y+h+15,24,M)
for n,method,sub,mode in [(1,'Rectángulos','01 / Aproximar con alturas de muestras','left'),(2,'Trapecios','02 / Interpolación lineal','trap')]:
    im,d=base(n,method,sub)
    card(d,283,363,'f(x)=x²,  0≤x≤2 · n=4, h=0,5')
    graph(d,mode,y=350,x=120,w=845,h=250)
    if n==1:
        card(d,667,208,'REGLA SIMPLE IZQUIERDA')
        tx(d,'R = h f(x₀)',80,724,45,W);tx(d,'h = x₁−x₀; derecha usa f(x₁).',80,795,31,M)
        card(d,895,282,'COMPUESTA · PASO UNIFORME')
        tx(d,'R = h ∑ f(x_i),  i = 0…n−1',80,953,41,W)
        para(d,'Para derecha: i=1…n. Error global O(h) si la primera derivada es acotada.',80,1014,28,M)
        tx(d,'R_izq = 0,5(0+0,25+1+2,25) = 1,75',80,1096,30,A)
        tx(d,'R_der = 3,75',80,1137,32,A)
    else:
        card(d,667,208,'REGLA SIMPLE')
        tx(d,'T = (h/2)(f₀+f₁)',80,723,45,W);tx(d,'Une dos muestras. h = x₁−x₀.',80,795,31,M)
        card(d,895,282,'COMPUESTA · PASO UNIFORME')
        tx(d,'T = (h/2)[f₀ + 2∑ f_i + fₙ]',80,953,41,W)
        para(d,'Suma interior: i=1…n−1. Exacto para funciones lineales; error global O(h²).',80,1014,28,M)
        tx(d,'T = 0,25[0+2(0,25+1+2,25)+4] = 2,75',80,1104,30,A)
    tx(d,'Mismos nodos · integral exacta 8/3 ≈ 2,667',60,1203,30,C,True);im.save(O/f'CS020_{n:02}.png')
im,d=base(3,'Simpson 1/3','03 / Interpolación parabólica')
card(d,283,240,'REGLA SIMPLE: DOS INTERVALOS')
tx(d,'S = (h/3)(f₀ + 4f₁ + f₂)',80,340,47,W)
para(d,'Tres puntos equidistantes; h=(x₂−x₀)/2. El polinomio interpolante es cuadrático.',80,417,29,M)
card(d,545,290,'SIMPSON COMPUESTO')
tx(d,'S = (h/3)[f₀+4∑ f_i+2∑ f_j+fₙ]',80,606,43,W)
para(d,'i impares, j pares interiores (1…n−1). n par y h=(b−a)/n constante.',80,678,29,M)
tx(d,'Pesos: 1, 4, 2, 4, …, 2, 4, 1',80,776,33,C)
card(d,855,280,'PROPIEDADES Y EJEMPLO',A)
tx(d,'Exacto hasta grado 3 · error O(h⁴)',80,914,39,W)
para(d,'Si f tiene cuarta derivada continua. Aplicar por pares de intervalos uniformes.',80,976,27,M)
tx(d,'f=x², [0,2], n=4, h=0,5 → S = 8/3',80,1061,30,A)
tx(d,'S = (0,5/3)(0+4×0,25+2×1+4×2,25+4)',60,1174,29,C)
im.save(O/'CS020_03.png')
im,d=base(4,'Error de integración','04 / Cotas de error absoluto compuesto')
for y,h,t,form,desc in [(283,237,'RECTÁNGULOS IZQUIERDO / DERECHO','|E| ≤ (b−a)h M₁ / 2','M₁=max |f′|; derivada continua, primer orden.'),(540,237,'TRAPECIOS','|E| ≤ (b−a)h² M₂ / 12','M₂=max |f″|; segunda derivada continua, segundo orden.'),(797,237,'SIMPSON 1/3','|E| ≤ (b−a)h⁴ M₄ / 180','M₄=max |f⁽⁴⁾|; cuarta derivada continua, n par, cuarto orden.')]:
    card(d,y,h,t);tx(d,form,80,y+64,46,W);para(d,desc,80,y+135,29,M)
para(d,'Refinar h mejora la cota para funciones suaves. Con ruido o discontinuidades no se garantiza menor error.',60,1061,28,M,960)
tx(d,'Ejemplo x²: integral exacta = 8/3',60,1151,30,C,True)
tx(d,'Errores: R_izq 0,917; R_der 1,083; T 0,0833; S 0',60,1197,29,A)
im.save(O/'CS020_04.png')
im,d=base(5,'PID: término integral','05 / Integración digital · ejemplo ideal')
card(d,283,214,'RECTÁNGULO IZQUIERDO')
tx(d,'I[k] = I[k−1] + Tₛ e[k−1]',80,346,42,W)
tx(d,'Una multiplicación y una acumulación.',80,423,29,M)
card(d,516,253,'TRAPECIO')
tx(d,'I[k] = I[k−1]+(Tₛ/2)(e[k]+e[k−1])',80,577,39,W)
para(d,'Guardar e[k−1]. Una suma adicional si precalculamos Tₛ/2; sin muestras intermedias.',80,646,29,M)
card(d,789,332,'UNIDADES Y LIMITACIÓN',A)
tx(d,'u_I[k] = K_i I[k]',80,849,46,W)
para(d,'Si e está en rad: I en rad·s; K_i en V/(rad·s) si u está en V. Considerar antiwindup al saturar.',80,913,29,M)
para(d,'Simpson acumula por pares. Todos los métodos compuestos tienen costo O(n).',80,1021,28,M)
tx(d,'e(t)=1+t rad, de 0 a 1 s, Tₛ=0,25 s',60,1150,31,C)
tx(d,'Rectángulo: 1,375 rad·s  ·  Trapecio: 1,500 rad·s',60,1197,30,A,True)
im.save(O/'CS020_05.png')
