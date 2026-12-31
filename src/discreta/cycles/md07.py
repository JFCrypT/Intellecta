from src.arith import *
def prime_compare(s):
    for idx,n in enumerate([7,6]):
        boxes=VGroup(*[Square(side_length=.64,stroke_width=2,stroke_color=CYAN,fill_color=CYAN,fill_opacity=.3).move_to([(i-(n-1)/2)*.76,2.25-idx*2.55,0]) for i in range(n)])
        s.play(LaggedStart(*[FadeIn(o)for o in boxes],lag_ratio=.1),run_time=.65)
        for j in range(n//2):
            q=VGroup(boxes[j*2],boxes[j*2+1]);r=SurroundingRectangle(q,buff=.04,color=AMBER,stroke_width=2.5);s.play(Create(r),run_time=.28)
        if n%2:s.play(boxes[-1].animate.set_fill(ROSE,opacity=.8).set_stroke(ROSE),run_time=.35)
        s.play(FadeIn(label(f'{n}÷2: {n//2} grupos; resto {n%2}',0,1.38-idx*2.55,27,AMBER)),run_time=.4)
    s.play(FadeIn(label('7: probar también 3; 6 = 2·3',0,-3.35,27,CYAN)),run_time=.35);s.wait(.4)
def cover(ep):
    if ep=='EP118':return VGroup(label('84',0,1.0,84,CYAN),label('2² · 3 · 7',0,-.5,44,AMBER),label(EPISODES[ep]['question'],0,-3.35,27,MUTED))
    return VGroup(label('84   60',0,1.0,69,CYAN),label('MCD = ?',0,-.5,44,AMBER),label(EPISODES[ep]['question'],0,-3.35,27,MUTED))
EPISODES={
'EP118':{'title':'Divisibilidad, primos y factorización','hook':'¿Qué tienen en común los divisores de 84 y una red criptográfica?','question':'¿Cómo descomponemos un entero en sus bloques primos?','rehook':'Incluso una diferencia entre dos cuadrados puede revelar factores.','scenes':[
('Dividir sin resto','Ejemplo: 18 objetos en grupos de 6.','a|b ⇔ b=ak, k∈ℤ','6 divide a 18 porque 18=6·3.\nEl signo | significa divide a.',lambda s:divisors_array(s,18,6)),
('Los números primos','Un primo p>1 tiene dos divisores positivos.','p: {1,p}','7 es primo; 6 no. El 1 no es primo.\nNo confundir primo con impar.',prime_compare),
('Árbol de factorización','Descomposición en factores primos.','84=2²·3·7','Todo entero mayor que 1 admite\nfactorización prima única salvo orden.',factor_tree),
('Diferencia de cuadrados','Factorización de Fermat: 35=6²−1².','a²−b²=(a−b)(a+b)','Para impares, buscar diferencia de cuadrados.\nNo es un método eficiente universal.',prime_tiles),
('Divisibilidad y seguridad','Factorizar es fácil con ejemplos pequeños.','35=5·7','La dificultad depende del tamaño y estructura.\nNo usar números didácticos para criptografía.',lambda s:steps(s,['35 → 5 · 7','84 → 2² · 3 · 7','RSA real: primos mucho mayores']))
]},
'EP119':{'title':'Máximo divisor y mínimo múltiplo','hook':'¿Cuál es el mayor tamaño con el que agrupás dos cantidades sin sobrantes?','question':'¿Cómo se hallan MCD y MCM a partir de factores primos?','rehook':'Mirá cómo el mínimo de exponentes da MCD y el máximo da MCM.','scenes':[
('Divisores comunes','84 y 60; positivos y no nulos.','MCD(84,60)=12','12 divide a ambos. El mayor divisor común\npositivo es el MCD.',lambda s:divisors_array(s,60,12)),
('Factorizá los dos números','84=2²·3·7; 60=2²·3·5.','84=2²·3·7; 60=2²·3·5','Los primos faltantes tienen exponente cero.\nCompararemos exponente por exponente.',lambda s:steps(s,['84 = 2² · 3¹ · 5⁰ · 7¹','60 = 2² · 3¹ · 5¹ · 7⁰'])),
('MCD: exponentes mínimos','Intersección de factores con multiplicidad.','MCD=2²·3=12','Cada exponente es el menor de ambos.\nAsí divide a los dos números.',lambda s:exponent_table(s,'min')),
('MCM: exponentes máximos','Necesitamos cubrir todos los factores.','MCM=2²·3·5·7=420','Es el menor múltiplo común positivo.\nVerificá 420/84=5 y 420/60=7.',lambda s:exponent_table(s,'max')),
('Un control independiente','Producto de MCD y MCM.','MCD·MCM=|ab|','Para a,b positivos: 12·420=84·60=5040.\nEl valor absoluto permite enteros negativos.',lambda s:steps(s,['12 · 420 = 5040','84 · 60 = 5040','Los productos coinciden']))
]},
'EP120':{'title':'Algoritmo de Euclides','hook':'¿Cómo calcular el MCD sin buscar todos los divisores?','question':'¿Por qué el resto de una división conserva el MCD?','rehook':'Cortá un rectángulo en cuadrados y el algoritmo aparece.','scenes':[
('División entera','Dividimos a por b>0, con resto no negativo.','a=bq+r; 0≤r<b','Ejemplo: 84=60·1+24.\nEl resto es menor que el divisor.',lambda s:steps(s,['84 = 60·1 + 24','60 = 24·2 + 12'])),
('Cortamos el rectángulo','Visualizamos divisiones sucesivas con tamaños reales.','MCD(a,b)=MCD(b,r)','Retiramos cuadrados de lado b.\nEl rectángulo restante tiene lados b y r.',lambda s:euclid_rect(s,84,60)),
('Todos los restos','Reemplazamos (a,b) por (b,r).','84 → 60 → 24 → 12 → 0','84=60+24; 60=2·24+12;\n24=2·12+0.',lambda s:steps(s,['84 = 60·1 + 24','60 = 24·2 + 12','24 = 12·2 + 0'])),
('Último resto no nulo','Cuando el resto es cero, paramos.','MCD(84,60)=12','Por invariante de divisibilidad común,\nel último divisor no nulo es el MCD.',lambda s:steps(s,['MCD(84,60) = MCD(60,24)','= MCD(24,12)','= MCD(12,0) = 12'])),
('Por qué funciona','Si d|a y d|b, también d|(a−bq).','d|a,b ⇔ d|b,r','La equivalencia conserva divisores comunes.\nLos restos decrecientes garantizan terminación.',lambda s:steps(s,['a = bq+r','r = a−bq','Divisores comunes idénticos']))
]}}
CHEAT={'id':'CS043','title':'Aritmética entera','plates':[
{'title':'Divisibilidad y primos','frame':'EP118_03_C.png','rows':[('Divisibilidad','a|b ssi existe k entero con b=ak; a≠0 según convención de divisor.'),('Primo','Entero p>1 con únicos divisores positivos 1,p. 1 no es primo.'),('Factorización','n>1 se factoriza de manera única salvo orden. 84=2²·3·7.'),('Fermat','n=a²−b²=(a−b)(a+b), útil para ciertos impares y factores cercanos.')]},
{'title':'MCD y MCM','frame':'EP119_03_C.png','rows':[('MCD','Mayor divisor positivo común. Exponentes mínimos.'),('MCM','Menor múltiplo común positivo para a,b≠0. Exponentes máximos.'),('Ejemplo','84=2²·3·7; 60=2²·3·5. MCD=12; MCM=420.'),('Control','MCD(a,b)·MCM(a,b)=|ab|. Para b=0, MCD(a,0)=|a|.')]},
{'title':'Euclides','frame':'EP120_02_C.png','rows':[('División','a=bq+r, b>0 y 0≤r<b.'),('Invariante','MCD(a,b)=MCD(b,r).'),('Pasos','84=60+24, 60=2·24+12, 24=2·12+0.'),('Salida','Último divisor no nulo: 12. Los restos decrecen hasta cero.')]},
{'title':'Comprobar sin factorización','frame':'EP120_03_C.png','rows':[('Recursión','Mientras b≠0: (a,b)←(b,a mod b), usando enteros no negativos.'),('Resultado','Devolver a cuando b=0. Para negativos, usar valores absolutos.'),('MCD–MCM','Para a,b≠0: mcm=|ab|/mcd.'),('Aplicación','Euclides extendido permite calcular coeficientes de Bézout e inversos modulares.')]},
]}
