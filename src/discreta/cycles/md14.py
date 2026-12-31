from src.sequence import *
from fractions import Fraction
def cobweb(s,r=2.8,x=.2):
    def p(u,v):return np.array([-3.15+6.18*u,-2.65+5.55*v,0])
    f=lambda x:r*x*(1-x)
    s.add(Line(p(0,0),p(1.03,0),color=EDGE),Line(p(0,0),p(0,1.05),color=EDGE),label('xₙ',3,-2.98,23,MUTED),label('xₙ₊₁',-3.2,3.18,23,MUTED))
    c=VMobject(color=CYAN,stroke_width=4).set_points_as_corners([p(t,f(t))for t in np.linspace(0,1,140)])
    s.play(Create(c),Create(Line(p(0,0),p(1,1),color=MUTED,stroke_width=2)),run_time=.7)
    s.add(label(f'r={r:g}',1.9,3.12,26,CYAN))
    for i in range(13):
        y=f(x);a=p(x,0 if i==0 else x);b=p(x,y);d=p(y,y)
        s.play(Create(Line(a,b,color=AMBER,stroke_width=3)),Create(Line(b,d,color=AMBER,stroke_width=3)),run_time=.25)
        x=y
    s.add(label(f'x₁₃≈{x:.4f}',0,-3.28,26,AMBER));s.wait(.4)
def debt(s):
    p=Fraction(1000);vals=[p];pay=Fraction(150);rate=Fraction(102,100)
    while p>0:
        p=max(Fraction(0),p*rate-pay);vals.append(p)
    discrete(s,vals,0,1100,'Última cuota parcial · saldo cero')
def threshold(s):
    vals=[96*1.12**(n-1)for n in range(1,24)]
    s.add(Line([-3.5,-2.55,0],[3.5,-2.55,0],color=EDGE),Line([-3.5,-2.55,0],[-3.5,2.9,0],color=EDGE))
    p=lambda n,v:np.array([-3.3+6.6*(n-1)/22,-2.5+5.2*v/1200,0])
    s.play(Create(DashedLine(p(1,1000),p(23,1000),color=AMBER)),FadeIn(label('1000',-3.4,2.08,21,AMBER)),run_time=.4)
    for n,v in enumerate(vals,1):
        s.play(FadeIn(Dot(p(n,v),radius=.075,color=AMBER if n>=22 else CYAN)),run_time=.09)
    s.add(label('Año 1',-3,-2.95,22,MUTED),label('Año 22',2.75,-2.95,22,AMBER))
    s.play(FadeIn(label('a₂₁≈926 · a₂₂≈1037',0,-3.45,25,AMBER)),run_time=.4);s.wait(.4)
def bubble(s,begin=0,limit=4):
    vals=[5,2,4,1,3];xs=np.linspace(-2.8,2.8,len(vals));base=-1.9;total=swaps=0;fixed=set()
    for i in range(begin):
        for j in range(len(vals)-1,i,-1):
            total+=1
            if vals[j]<vals[j-1]:vals[j],vals[j-1]=vals[j-1],vals[j];swaps+=1
        fixed.add(vals[i])
    pos={v:ValueTracker(xs[i])for i,v in enumerate(vals)};active=set();lift={v:ValueTracker(0)for v in vals}
    def draw():
        g=VGroup()
        for v in sorted(pos):
            x=pos[v].get_value();h=.68*v;y=base+lift[v].get_value();col=AMBER if v in active or v in fixed else CYAN
            r=Rectangle(width=.85,height=h,color=col,fill_color=col,fill_opacity=.4,stroke_width=2).move_to([x,y+h/2,0]);g.add(VGroup(r,label(v,x,y+h+.22,29,WHITE)))
        return g
    g=always_redraw(draw);s.add(g);counter=label(f'Comparaciones: {total} · cambios: {swaps}',0,2.8,27,AMBER);s.add(counter)
    note=label('Ámbar = posición fijada',0,-3.25,26,MUTED);s.add(note)
    for i in range(begin,limit):
        for j in range(len(vals)-1,i,-1):
            total+=1;u,v=vals[j-1],vals[j];active.update([u,v])
            s.play(Transform(counter,label(f'Comparaciones: {total} · cambios: {swaps}',0,2.8,27,AMBER)),Transform(note,label(f'{v} '+('<'if v<u else'≥')+f' {u} · '+('intercambiar'if v<u else'conservar'),0,-3.25,28,AMBER if v<u else MUTED)),run_time=.24)
            if v<u:
                # Offset one bar vertically during the crossing rather than implying a new value.
                s.play(lift[v].animate.set_value(.48),run_time=.16)
                s.play(pos[u].animate.set_value(xs[j]),pos[v].animate.set_value(xs[j-1]),run_time=.43,rate_func=linear)
                s.play(lift[v].animate.set_value(0),run_time=.16);vals[j],vals[j-1]=u,v;swaps+=1
                s.play(Transform(counter,label(f'Comparaciones: {total} · cambios: {swaps}',0,2.8,27,AMBER)),run_time=.23)
            else:s.wait(.28)
            active.clear()
        fixed.add(vals[i]);s.play(Transform(note,label(f'Posición {i+1} fijada: {vals[i]}',0,-3.25,27,AMBER)),run_time=.40)
    if limit==4:
        fixed.add(vals[-1]);assert vals==sorted(vals);s.play(Transform(note,label(f'Ordenado · {total} comparaciones · {swaps} cambios',0,-3.25,27,AMBER)),run_time=.35)
    s.wait(.5)
def cover(ep):
    return VGroup(label({'EP139':'HOMOGÉNEA + PARTICULAR','EP140':'CRECIMIENTO O LÍMITE','EP141':'5  2  4  1  3  →  1  2  3  4  5'}[ep],0,1.3,44,CYAN),label(EPISODES[ep]['question'],0,-2.5,31,AMBER))
EPISODES={
'EP139':{'title':'Orden superior y recurrencias no homogéneas','hook':'¿Cómo se resuelve una sucesión cuando aparece una fuerza externa?','question':'¿Cómo se combinan modos y término no homogéneo?','rehook':'La resonancia obliga a modificar la solución particular.','scenes':[
('Orden superior','Ejemplo homogéneo de orden 3.','aₙ=6aₙ₋₁−11aₙ₋₂+6aₙ₋₃','Característica (r−1)(r−2)(r−3)=0.\nForma A+B·2ⁿ+C·3ⁿ; tres datos iniciales.',lambda s:steps(s,['r³−6r²+11r−6=0','r₁=1; r₂=2; r₃=3','aₙ=A+B·2ⁿ+C·3ⁿ','a₀,a₁,a₂ → A,B,C'])),
('Homogénea más particular','Ejemplo: aₙ=2aₙ₋₁+1; a₀=0.','aₙ=2ⁿ−1','aₕ=A·2ⁿ; aₚ=−1; A=1.\nLa suma satisface la recurrencia.',lambda s:discrete(s,[2**n-1 for n in range(6)],0,32,'0,1,3,7,15,31')),
('Excitación exponencial','aₙ+2aₙ₋₁=5·3ⁿ; a₀=−1.','aₙ=3ⁿ⁺¹−4(−2)ⁿ','Particular 3ⁿ⁺¹; homogénea A(−2)ⁿ.\nPrimeros valores −1,17,11,113,179.',lambda s:discrete(s,[3**(n+1)-4*(-2)**n for n in range(5)],-5,185)),
('Segundo orden forzado','aₙ=4aₙ₋₁−aₙ₋₂+2n; a₀=−1,a₁=1.','r=2±√3; particular: −n−1','A=√3/2, B=−√3/2.\nSuma de los dos modos y particular.',lambda s:discrete(s,[-1,1,9,41,163],-5,170,'aₙ=(√3/2)[(2+√3)ⁿ−(2−√3)ⁿ]−n−1')),
('Resonancia','Si la particular propuesta ya es homogénea.','aₙ=2aₙ₋₁+2ⁿ; a₀=1 → (n+1)2ⁿ','Multiplicar la prueba por n para raíz simple.\nPor nᵐ si la raíz tiene multiplicidad m.',lambda s:discrete(s,[(n+1)*2**n for n in range(6)],0,200))]},
'EP140':{'title':'Modelos dinámicos discretos','hook':'¿Crecer un 12% cada año significa crecer para siempre?','question':'¿Qué cambia cuando hay límites o pagos?','rehook':'El mismo tipo de recurrencia puede explotar, estabilizarse o extinguirse.','scenes':[
('Crecimiento exponencial','96 cuentas en año 1, aumento anual 12%.','aₙ=96·1,12ⁿ⁻¹','Primer año entero por encima de 1000: 22.\nNo se supone saturación.',threshold),
('Crecimiento logístico','Capacidad M; población normalizada x=a/M.','xₙ₊₁=r xₙ(1−xₙ); r=bM','Modelo discreto no lineal.\nPara 0≤r≤4 conserva [0,1].',lambda s:cobweb(s,2.8,.2)),
('Punto fijo','Con r=2,8 y x₀=0,2.','x*=1−1/r≈0,642857','f′(x*)=2−r=−0,8: estable localmente.\nEl zigzag converge en este ejemplo.',lambda s:cobweb(s,2.8,.2)),
('La deuda como recurrencia','C=1000; I=2% mensual; P=150.','Bₙ₊₁=(1+I)Bₙ−P','Se añade el interés antes de descontar la cuota.\nAl final se paga solo el saldo con interés.',debt),
('Solución cerrada','Antes de la última cuota ajustada.','Bₙ=(C−P/I)(1+I)ⁿ+P/I','I≠0; para extinguir deuda P>IC.\nCon I=0: Bₙ=C−nP hasta saldar.',lambda s:steps(s,['B₀=C','B₁=(1+I)C−P','Bₙ=A(1+I)ⁿ+P/I','A=C−P/I']))]},
'EP141':{'title':'Ordenamiento por burbuja','hook':'¿Cuánto cuesta ordenar una lista intercambiando vecinos?','question':'¿Cuántas comparaciones exige el algoritmo?','rehook':'El número de comparaciones no es el de intercambios.','scenes':[
('Comparación de vecinos','Variante de derecha a izquierda.','Si L[j]<L[j−1]: intercambiar','El menor valor de la zona no ordenada\navanza hacia el inicio.',lambda s:bubble(s,0,1)),
('Bucle interno y externo','Pases completos sin parada anticipada.','Para i=1,…,n−1; j=n,…,i+1','En cada pase queda fijado un nuevo mínimo.\nNo confundir índices con posiciones en Python.',lambda s:bubble(s,1,4)),
('Contar operaciones','El primer pase usa n−1 comparaciones.','T(n)=T(n−1)+n−1; T(1)=0','Para la versión de pases fijos, T no depende\ndel orden de la entrada.',lambda s:discrete(s,[0,1,3,6,10,15],0,16,'T(1)…T(6)',first_index=1)),
('Solución exacta','Suma de los primeros n−1 enteros.','T(n)=n(n−1)/2','n=10 → 45 comparaciones.\nCrecimiento Θ(n²), también O(n²).',lambda s:steps(s,['T(1)=0','T(2)=1; T(3)=3','T(4)=6; T(5)=10','T(10)=45'])),
('Intercambios y mejora','Un dato ya ordenado requiere cero swaps.','Parada anticipada: mejor caso Θ(n)','Sin parada anticipada mantiene Θ(n²).\nPeor caso Θ(n²) en ambas variantes.',lambda s:steps(s,['Ordenado: 0 intercambios','Inverso: n(n−1)/2 swaps','Pases fijos: comparaciones exactas','Parada temprana: detector de swaps']))]}}
CHEAT={'id':'CS050','title':'Recurrencias aplicadas y complejidad','plates':[
{'title':'Orden superior y no homogénea','frame':'EP139_01_C.png','rows':[('RLCC','rᵏ−c₁rᵏ⁻¹−…−cₖ=0, cₖ≠0. k datos iniciales.'),('Solución','aₙ=aₕ+aₚ. Hallar particular, resolver coeficientes con datos iniciales.'),('Ejemplo','aₙ=2aₙ₋₁+1, a₀=0 → 2ⁿ−1.'),('Resonancia','Si la forma de prueba es solución homogénea, multiplicar por nᵐ (multiplicidad m).')]},
{'title':'Modelos de crecimiento','frame':'EP140_02_C.png','rows':[('Exponencial','a₁=96; aₙ=96·1,12ⁿ⁻¹. Primer n entero con aₙ>1000: 22.'),('Logístico','aₙ₊₁=b aₙ(M−aₙ); x=a/M, r=bM.'),('Normalizado','xₙ₊₁=r xₙ(1−xₙ). M>0; [0,1] invariante para 0≤r≤4.'),('Estabilidad','x*=1−1/r; |2−r|<1 si 1<r<3.')]},
{'title':'Préstamos con cuotas','frame':'EP140_04_C.png','rows':[('Dinámica','Bₙ₊₁=(1+I)Bₙ−P; B₀=C. Interés y luego pago.'),('Cerrada','Bₙ=(C−P/I)(1+I)ⁿ+P/I para I≠0, antes del ajuste final.'),('Extinción','I>0, P>IC. Última cuota puede ser menor a P.'),('I=0','Bₙ=C−nP hasta saldar.')]},
{'title':'Ordenamiento por burbuja','frame':'EP141_02_C.png','rows':[('Pases','Comparar vecinos; intercambiar si fuera de orden. Derecha a izquierda fija mínimos.'),('Recurrencia','T(n)=T(n−1)+n−1, T(1)=0.'),('Exacta','T(n)=n(n−1)/2 comparaciones para pases completos, Θ(n²). n=10:45.'),('Mejora','Parada anticipada si no hay swaps: mejor caso Θ(n), peor Θ(n²).')]},
]}
