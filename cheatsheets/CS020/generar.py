from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from style import *
def panel_formula(d,y,title,formula,body):
    box(d,(60,y,1020,y+240),title)
    size=41
    while d.textlength(formula,font=font(size,True))>910:size-=1
    text(d,(90,y+80),formula,size,FG,True)
    wrapped(d,(90,y+143),body,880,28,MUTED)
def ejemplo(d,y,cabecera,resultado):
    text(d,(86,y),cabecera,29,TEAL,True)
    tam=33
    while d.textlength(resultado,font=font(tam,True))>914 and tam>27:tam-=1
    assert d.textlength(resultado,font=font(tam,True))<=914, resultado
    text(d,(86,y+40),resultado,tam,FG,True)
def curve(d,y,typ):
    import numpy as np
    x=np.linspace(0,2,101); yv=x*x;X=lambda x:110+420*x;Y=lambda z:y+290-64*z
    box(d,(60,y,1020,y+350))
    text(d,(130,y+20),'f(x) = x²',25,GOLD,True);d.line((110,y+290,960,y+290),fill=MUTED,width=3);d.line((110,y+30,110,y+290),fill=MUTED,width=3)
    for a in [0,.5,1,1.5]:
        b=a+.5
        poly=[(X(a),Y(0)),(X(a),Y(a*a)),(X(b),Y(a*a if typ=='r' else b*b)),(X(b),Y(0))]
        d.polygon(poly,fill='#1c626d',outline=TEAL,width=2)
    for j in range(1,5):text(d,(103,Y(j)),str(j),19,MUTED,False,'rm')
    d.line([(X(t),Y(v)) for t,v in zip(x,yv)],fill=GOLD,width=4)
    for a in [0,.5,1,1.5,2]:
        d.ellipse((X(a)-6,Y(a*a)-6,X(a)+6,Y(a*a)+6),fill=FG)
        text(d,(X(a),y+310),f'{a:g}',23,FG,False,'mt')
def generate(out):
    im,d=page('CS020','Método de rectángulos','01 · Integración numérica',1,5,'CÁLCULO NUMÉRICO')
    curve(d,262,'r')
    panel_formula(d,636,'REGLA SIMPLE IZQUIERDA','R = h f(x₀)','h = x₁ − x₀; usa la altura izquierda. La derecha usa f(x₁).')
    panel_formula(d,896,'COMPUESTA (paso uniforme)','R = h Σ f(xᵢ),  i = 0…n−1','Para derecha: i = 1…n. Error global O(h), si la derivada primera es acotada.')
    ejemplo(d,1160,'Ejemplo: f=x², [0,2], n=4, h=0,5',
            'Rizq=0,5(0+0,25+1+2,25)=1,75; Rder=3,75')
    export(im,'CS020',1,out)
    im,d=page('CS020','Método de trapecios','02 · Interpolación lineal',2,5,'CÁLCULO NUMÉRICO')
    curve(d,262,'t')
    panel_formula(d,636,'REGLA SIMPLE','T = h/2 (f₀ + f₁)','Une dos muestras consecutivas. h = x₁ − x₀.')
    panel_formula(d,896,'COMPUESTA (paso uniforme)','T = h/2 [f₀ + 2Σ fᵢ + fₙ]','La suma interior va de i=1 a n−1. Exacto para funciones lineales; error global O(h²).')
    ejemplo(d,1160,'Mismos puntos que en rectángulos',
            'T=0,25[0+2(0,25+1+2,25)+4]=2,75')
    export(im,'CS020',2,out)
    im,d=page('CS020','Simpson 1/3','03 · Interpolación parabólica',3,5,'CÁLCULO NUMÉRICO')
    panel_formula(d,262,'REGLA SIMPLE: DOS INTERVALOS','S = h/3 (f₀ + 4f₁ + f₂)','Tres puntos equidistantes; h=(x₂−x₀)/2. El polinomio interpolante es cuadrático.')
    panel_formula(d,522,'SIMPSON COMPUESTO','S = h/3 [f₀ + 4Σ fᵢ + 2Σ fⱼ + fₙ]','i impares, j pares interiores (1…n−1). n par; h=(b−a)/n.')
    panel_formula(d,782,'PROPIEDADES','Exacto hasta grado 3','Si f tiene cuarta derivada continua, error global O(h⁴). Aplicar por pares de intervalos uniformes.')
    wrapped(d,(86,1040),'Pesos:  1   4   2   4   …   2   4   1',920,33,TEAL,True)
    ejemplo(d,1112,'Ejemplo: f=x², [0,2], n=4, h=0,5',
            'S=0,5/3(0+4·0,25+2·1+4·2,25+4)=8/3')
    export(im,'CS020',3,out)
    im,d=page('CS020','Error de integración numérica','04 · Cotas del error absoluto compuesto',4,5,'CÁLCULO NUMÉRICO')
    panel_formula(d,262,'RECTÁNGULOS IZQUIERDO / DERECHO','|E| ≤ (b−a)h M₁/2','M₁ = máx |f′|. Requiere derivada continua; primer orden.')
    panel_formula(d,522,'TRAPECIOS','|E| ≤ (b−a)h² M₂/12','M₂ = máx |f″|. Requiere segunda derivada continua; segundo orden.')
    panel_formula(d,782,'SIMPSON 1/3','|E| ≤ (b−a)h⁴ M₄/180','M₄ = máx |f⁽⁴⁾|. Cuarta derivada continua y n par; cuarto orden.')
    wrapped(d,(86,1042),'Refinar h mejora la cota para funciones suaves. Con ruido o discontinuidades no se garantiza menor error.',915,28,MUTED)
    ejemplo(d,1140,'Ejemplo anterior: integral exacta = 8/3',
            'Error: R izq. 0,917; R der. 1,083; T 0,0833; S 0')
    export(im,'CS020',4,out)
    im,d=page('CS020','PID digital: término integral','05 · Ejemplo: término integral PID',5,5,'CONTROL')
    panel_formula(d,262,'RECTÁNGULO IZQUIERDO','I[k] = I[k−1] + Ts e[k−1]','Una multiplicación y una acumulación por muestra.')
    panel_formula(d,522,'TRAPECIO','I[k] = I[k−1] + Ts/2 (e[k]+e[k−1])','Guardar e[k−1]; una suma adicional si precalculamos Ts/2. Sin muestrear puntos intermedios.')
    panel_formula(d,782,'UNIDADES Y LIMITACIÓN','uI[k] = Ki I[k]','Si e está en rad: I en rad·s. Ki en V/(rad·s) si u está en V. Considerar antiwindup al saturar.')
    wrapped(d,(86,1042),'Simpson acumula por pares de intervalos. Todos estos métodos compuestos tienen costo O(n).',915,28,MUTED)
    ejemplo(d,1140,'e(t)=1+t rad, de 0 a 1 s, Ts=0,25 s',
            'Rectángulo: 1,375 rad·s; trapecio: 1,500 rad·s')
    export(im,'CS020',5,out)
if __name__=='__main__':generate(sys.argv[1])
