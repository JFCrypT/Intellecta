from fractions import Fraction
from src.sequence import *
def fib(s):
    a=[1,1]
    for _ in range(6):a.append(a[-1]+a[-2])
    discrete(s,a,0,22,'Cada término suma los dos anteriores.')
def first(s,c,a0=1,n=7):
    discrete(s,[a0*c**i for i in range(n)],note=f'Factor multiplicativo c = {float(c):g}')
def compare(s):
    x=np.linspace(-3.1,3.1,7);ys=[2.2,.25,-1.7]
    for y,c,name,col in zip(ys,[2,.5,-.4],['c=2 · crece','c=0,5 · converge a 0','c=−0,4 · alterna'],[AMBER,CYAN,ROSE]):
        s.add(label(name,0,y+.55,26,col),Line([-3.3,y,0],[3.3,y,0],color=EDGE))
        fac=max(abs(c**i)for i in range(7))
        for i,xx in enumerate(x):
            yy=y+.62*c**i/fac;s.play(GrowFromCenter(Dot([xx,yy,0],radius=.07,color=col)),Create(Line([xx,y,0],[xx,yy,0],color=col,stroke_width=3)),run_time=.10)
    s.add(label('Cada fila tiene su propia escala vertical.',0,-3.25,24,MUTED));s.wait(.4)
def cover(ep):
    q={'EP136':'1, 1, 2, 3, 5, 8…','EP137':'aₙ = cⁿ a₀','EP138':'r₁, r₂ → aₙ'}[ep];return VGroup(label(q,0,1.2,50,CYAN),label(EPISODES[ep]['question'],0,-2.5,31,AMBER))
EPISODES={
'EP136':{'title':'Sucesiones y recurrencias','hook':'¿Cómo puede una sola regla generar infinitos términos?','question':'¿Qué información determina una sucesión?','rehook':'Dos sucesiones pueden tener la misma regla, pero distintos valores iniciales.','scenes':[
('Índice discreto','Cada entero n selecciona un término.','a: ℕ₀→ℝ; aₙ=a(n)','Una sucesión es una función de índice entero.\nLos puntos no forman una curva continua.',lambda s:discrete(s,[7+2*n for n in range(6)],0,18,'aₙ = 7 + 2n')),
('Explícita y recursiva','Aritmética 7,9,11,13,…','a₀=7; aₙ=aₙ₋₁+2','Equivale a aₙ=7+2n.\nHay que indicar el valor inicial.',lambda s:steps(s,['7','7+2 = 9','9+2 = 11','11+2 = 13'])),
('Fibonacci','Usamos la indexación a₀=a₁=1.','aₙ=aₙ₋₁+aₙ₋₂','El orden es dos: interviene el retardo 2.\nLos dos datos iniciales fijan la evolución.',fib),
('Clasificación','Lineal con coeficientes constantes.','aₙ=c₁aₙ₋₁+…+cₖaₙ₋ₖ+g(n)','Si g(n)=0 es homogénea. Si no, no homogénea.\nProductos de términos son no lineales.',lambda s:steps(s,['aₙ=2aₙ₋₁ · orden 1','aₙ=aₙ₋₃ · orden 3','aₙ=2aₙ₋₁+1 · no homogénea','aₙ=aₙ₋₁·aₙ₋₂ · no lineal'])),
('Condiciones iniciales','La misma regla con otro a₀.','aₙ=2aₙ₋₁; a₀=1 o 3','La solución depende del estado inicial.\nUna RLCC de orden k necesita k datos.',lambda s:discrete(s,[3*2**i for i in range(6)],0,96,'Con a₀=3: 3,6,12,24,48,96'))]},
'EP137':{'title':'Recurrencias lineales de primer orden','hook':'¿Por qué algunas sucesiones explotan y otras se apagan?','question':'¿Qué revela el coeficiente de una recurrencia?','rehook':'Un coeficiente negativo hace alternar el signo de cada término.','scenes':[
('Modelo homogéneo','Multiplicamos el término anterior por c.','aₙ=c aₙ₋₁; aₙ=a₀cⁿ','La fórmula explícita se obtiene iterando.\nPara n=0 se conserva el valor inicial.',lambda s:first(s,2)),
('Decaimiento','Ejemplo de cátedra: a₀=1, c=1/2.','aₙ=2⁻ⁿ','Con |c|<1 la magnitud disminuye.\nSi c>0 el signo no cambia.',lambda s:first(s,.5)),
('Ejemplo con signo alternante','10aₙ+4aₙ₋₁=0; a₀=3.','aₙ=3(−2/5)ⁿ','a₄=48/625=0,0768.\nEl signo alterna y la magnitud decae.',lambda s:first(s,-.4,3,6)),
('Estabilidad discreta','Comparemos tres factores no nulos.','|c|<1 converge; |c|>1 diverge en magnitud','Con a₀≠0; |c|=1 es caso límite.\nc=1 constante; c=−1 oscila.',compare),
('Interés compuesto','Capital inicial 1000; tasa por período 2%.','Cₙ=1000(1,02)ⁿ','Sin aportes, retiros ni comisiones.\nCada período se capitaliza el interés.',lambda s:discrete(s,[1000*1.02**i for i in range(6)],0,1150,'C₅ ≈ 1104,08'))]},
'EP138':{'title':'Recurrencias de segundo orden','hook':'¿Qué tienen en común una sucesión y una espiral amortiguada?','question':'¿Cómo determinan las raíces la solución?','rehook':'Si la raíz se repite aparece n; si es compleja aparece la oscilación.','scenes':[
('Ecuación característica','aₙ=paₙ₋₁+qaₙ₋₂.','r²−pr−q=0','Se sustituye aₙ=rⁿ.\nLas soluciones reales se combinan linealmente.',lambda s:steps(s,['aₙ=rⁿ','rⁿ=prⁿ⁻¹+qrⁿ⁻²','r²−pr−q=0','Resolver raíces y datos iniciales'])),
('Dos raíces distintas','aₙ=3aₙ₋₁−2aₙ₋₂; a₀=1, a₁=0.','(r−1)(r−2)=0; aₙ=2−2ⁿ','Solución A+B·2ⁿ. Las condiciones\n dan A=2, B=−1.',lambda s:discrete(s,[2-2**n for n in range(6)],-30,2,'1,0,−2,−6,−14,−30')),
('Raíz doble','2aₙ₊₂−4aₙ₊₁+2aₙ=0.','(r−1)²=0; aₙ=11−4n','a₀=11, a₁=7. Raíz doble no nula: \n(A+Bn)rⁿ.',lambda s:discrete(s,[11-4*n for n in range(6)],-10,12,'11,7,3,−1,−5,−9')),
('Raíces complejas','4aₙ+aₙ₋₂=0; a₀=−1, a₁=1.','r=±i/2','aₙ=(1/2)ⁿ[−cos(nπ/2)+2sin(nπ/2)].\nEl módulo 1/2 amortigua la oscilación.',complex_mode),
('Comprobación real','La parte real del modo complejo satisface la RLCC.','aₙ=−aₙ₋₂/4','−1,1,1/4,−1/4,−1/16,…\nLas muestras son puntos, no tiempo continuo.',lambda s:discrete(s,[-1,1,.25,-.25,-.0625,.0625,.015625,-.015625],-1.2,1.2,'Módulo decreciente; período angular 4'))]}}
CHEAT={'id':'CS049','title':'Sucesiones y recurrencias homogéneas','plates':[
{'title':'Sucesiones','frame':'EP136_03_C.png','rows':[('Definición','a:ℕ₀→ℝ; términos aₙ. Explícita aₙ=f(n) o recursiva.'),('Aritmética','a₀=7, d=2: aₙ=7+2n.'),('Fibonacci','a₀=a₁=1; aₙ=aₙ₋₁+aₙ₋₂.'),('Orden','Mayor retardo con coeficiente no nulo; no cantidad de términos.')]},
{'title':'Primer orden','frame':'EP137_03_C.png','rows':[('RLCC','aₙ=caₙ₋₁; aₙ=a₀cⁿ, n≥0.'),('Ejemplo','10aₙ+4aₙ₋₁=0, a₀=3 → aₙ=3(−2/5)ⁿ; a₄=48/625.'),('Magnitud','|c|<1 → 0; |c|>1 → crece si a₀≠0. Si c<0 alterna.'),('Capital','Cₙ=C₀(1+i)ⁿ, sin aportes, gastos o retiros.')]},
{'title':'Segundo orden','frame':'EP138_02_C.png','rows':[('Característica','aₙ=paₙ₋₁+qaₙ₋₂ → r²−pr−q=0; q≠0.'),('Distintas','A r₁ⁿ+B r₂ⁿ. Dos datos iniciales determinan A y B.'),('Doble','(A+Bn)rⁿ, r≠0. Ejemplo 11−4n.'),('Complejas','r=ρe^(±iθ), aₙ=ρⁿ(A cos nθ+B sin nθ).')]},
{'title':'Soluciones comprobadas','frame':'EP138_04_C.png','rows':[('Distintas','aₙ=3aₙ₋₁−2aₙ₋₂; a₀=1, a₁=0 → 2−2ⁿ.'),('Doble','2aₙ₊₂−4aₙ₊₁+2aₙ=0; a₀=11, a₁=7 → 11−4n.'),('Complejas','4aₙ+aₙ₋₂=0; a₀=−1, a₁=1 → (1/2)ⁿ[−cos(nπ/2)+2sin(nπ/2)].'),('Método','Verificar raíces, condiciones iniciales y sustitución.')]},
]}
