from src.arith import *
def cover(ep):
    circ=Circle(radius=2.1,stroke_color=EDGE,stroke_width=3).move_to([0,.4,0]);nums=VGroup(*[label(k,2.1*np.cos(PI/2-TAU*k/7),.4+2.1*np.sin(PI/2-TAU*k/7),28,CYAN)for k in range(7)])
    return VGroup(circ,nums,label(EPISODES[ep]['question'],0,-3.3,28,AMBER))
def structure(s):
    steps(s,['Semigrupo: cierre + asociatividad','Monoide: + identidad neutra','Grupo: + inversos de cada elemento','Abeliano: + conmutatividad'],'Ejemplo: (ℤ,+) grupo abeliano')
def inv(s):
    residue_table(s,7,'mul',[(4,6),(6,4)])
def mult_solution(s):
    # six trial residues mapped to 4x mod6.
    s.add(label('x',-3.25,1.8,29,CYAN),label('4x mod 6',-2.55,.0,23,CYAN,1.7))
    for j,x in enumerate(range(6)):
        xx=-1.75+j*.95;u=pill(str(x),xx,1.8,w=.8,h=.6,c=CYAN);v=pill(str((4*x)%6),xx,0,w=.8,h=.6,c=AMBER if (4*x)%6==2 else MUTED)
        s.play(FadeIn(u),GrowArrow(Arrow(u.get_bottom(),v.get_top(),buff=.03,color=EDGE,stroke_width=2,tip_length=.12)),FadeIn(v),run_time=.35)
    s.play(FadeIn(label('4x≡2 (mod 6): x=2 ó x=5',0,-2.65,32,AMBER)),run_time=.5);s.wait(.35)
EPISODES={
'EP124':{'title':'Estructuras algebraicas y ℤₙ','hook':'¿Qué diferencia un conjunto de números de una estructura algebraica?','question':'¿Qué propiedades convierten una operación en grupo o anillo?','rehook':'En módulo 6, dos números no nulos pueden multiplicarse y dar cero.','scenes':[
('Operaciones con reglas','No basta tener un conjunto: necesitamos una operación.','⋆: S×S→S','Cierre: el resultado permanece en S.\nAsociatividad: cambiar paréntesis no altera el valor.',structure),
('Semigrupo, monoide y grupo','Agregamos propiedades de una en una.','Grupo = monoide + inversos','Ejemplo: ℕ positivos con suma no tiene neutro;\nℕ₀ sí; ℤ con suma es grupo abeliano.',structure),
('Suma en módulo 6','Reducimos siempre a un representante 0,…,5.','ℤ₆={0,1,2,3,4,5}','La suma módulo 6 tiene neutro 0.\nCada elemento posee inverso aditivo.',lambda s:clock(s,6,4,4,'4+4≡2 (mod 6)')),
('Producto y divisores de cero','ℤ₆ es anillo con unidad.','2·3≡0 (mod 6)','El producto de no nulos puede ser cero.\nPor eso no es un cuerpo.',lambda s:residue_table(s,6,'mul',[(3,4),(4,3)])),
('¿Cuándo es un cuerpo?','Si p es primo, ℤₚ es un cuerpo.','ℤₚ: inverso de a≠0','Cada elemento no nulo tiene inverso multiplicativo.\nLa suma y el producto son módulo p.',lambda s:residue_table(s,5,'mul',[(3,4),(4,3)]))
]},
'EP125':{'title':'Congruencias e inversos','hook':'¿Qué significa que 17 y 3 sean iguales en cierto sentido?','question':'¿Cómo se resuelven ecuaciones dentro de un módulo?','rehook':'No siempre podemos dividir: el MCD decide si existe inverso.','scenes':[
('Congruencia módulo n','17 y 3 dejan el mismo resto al dividir por 7.','a≡b (mod n) ⇔ n|(a−b)','n≥2. 17−3=14, múltiplo de 7.\nCongruencia no es igualdad en ℤ.',lambda s:clock(s,7,3,14,'17≡3 (mod 7)')),
('Sumar es avanzar en el reloj','Avanzamos 4 desde 5, módulo 7.','5+4≡2 (mod 7)','La reducción ocurre al completar el módulo.\nLa congruencia preserva suma y producto.',lambda s:clock(s,7,5,4)),
('Inverso multiplicativo','Buscar x tal que 3x≡1 (mod 7).','3⁻¹≡5 (mod 7)','3·5=15≡1. Existe inverso ssi\nMCD(a,n)=1.',inv),
('Ecuación con varias soluciones','4x≡2 (mod 6).','d=MCD(4,6)=2','Como d|2, hay exactamente dos\nsoluciones módulo 6.',mult_solution),
('Cuando no existe solución','4x≡1 (mod 6).','d∤1 ⇒ sin solución','Los restos posibles de 4x son 0,2,4.\nNunca aparece 1.',mult_solution)
]},
'EP126':{'title':'Teorema chino del resto','hook':'¿Podemos recuperar un número con solo conocer dos restos?','question':'¿Cómo se combinan congruencias con módulos coprimos?','rehook':'Dos relojes diferentes identifican un único instante dentro de 15.','scenes':[
('Dos condiciones','x≡2 (mod 3) y x≡3 (mod 5).','MCD(3,5)=1','Buscamos enteros que cumplan\nlas dos condiciones a la vez.',number_line_intersection),
('La coincidencia','Listas de residuos durante un período común.','x=8 (mod 15)','8 mod 3 = 2, 8 mod 5 = 3.\nSe repite cada 3·5=15.',number_line_intersection),
('Construcción mediante inversos','N=15, N₁=5 y N₂=3.','N₁⁻¹ mod3=2; N₂⁻¹ mod5=2','Multiplicamos cada residuo por su bloque\ny el inverso correspondiente.',lambda s:steps(s,['5·2≡1 (mod 3)','3·2≡1 (mod 5)','2·5·2 + 3·3·2'])),
('Combinación final','Sumamos las contribuciones.','x≡38≡8 (mod 15)','Cada bloque anula el otro módulo.\nObtenemos una clase de soluciones.',lambda s:steps(s,['2·5·2 = 20','3·3·2 = 18','20+18=38≡8 (mod 15)'])),
('La condición de coprimalidad','Si los módulos no son coprimos, revisar compatibilidad.','gcd(m,n) | (a−b)','Ejemplo incompatible: x≡0(mod2),\nx≡1(mod4). No siempre existe solución.',lambda s:steps(s,['x≡0 (mod 2): par','x≡1 (mod 4): impar','2 no divide a 1']))
]}}
# Correct negative-result slide visualization: use identical map but explicitly explain values; do not show 4x≡2 caption.
def no_solution(s):
    s.add(label('Residuos alcanzables por 4x módulo 6',0,2.6,30,CYAN))
    vals=[0,4,2,0,4,2]
    g=line_labels([str(v) for v in vals],.6,w=6.8,colors={i:CYAN for i in range(6)});s.play(LaggedStart(*[FadeIn(x)for x in g],lag_ratio=.12),run_time=1.3)
    s.play(FadeIn(pill('El resto 1 no aparece',0,-1.45,w=5.6,c=ROSE)),run_time=.5);s.wait(.4)
EPISODES['EP125']['scenes'][-1]=(*EPISODES['EP125']['scenes'][-1][:-1],no_solution)
CHEAT={'id':'CS045','title':'Aritmética modular','plates':[
{'title':'Estructuras algebraicas','frame':'EP124_04_C.png','rows':[('Semigrupo','Operación interna asociativa. Monoide: además neutro.'),('Grupo','Monoide con inverso para cada elemento; abeliano si conmutativo.'),('Anillo','Grupo abeliano aditivo, multiplicación asociativa y distributiva.'),('Cuerpo','Anillo conmutativo con 1≠0 y todos los no nulos invertibles. ℤₚ cuando p primo.')]},
{'title':'Congruencias','frame':'EP125_02_C.png','rows':[('Definición','a≡b mod n ssi n divide a−b; mismos restos.'),('Clases','ℤₙ con representantes 0,…,n−1; operar y reducir.'),('Inverso','a⁻¹ existe mod n ssi MCD(a,n)=1. Ejemplo 3⁻¹=5 mod7.'),('Divisores de cero','2·3≡0 mod6, pese a 2,3 no nulos; ℤ₆ no es cuerpo.')]},
{'title':'Ecuaciones lineales modulares','frame':'EP125_04_C.png','rows':[('Resolver','ax≡b mod n. Sea d=MCD(a,n).'),('Existencia','d divide b. Si existe, hay d soluciones distintas módulo n.'),('Ejemplo','4x≡2 mod6 → x=2,5. Verificar 8≡2 y 20≡2.'),('Imposible','4x≡1 mod6: d=2 no divide 1. No dividir sin chequear MCD.')]},
{'title':'Teorema chino del resto','frame':'EP126_02_C.png','rows':[('Hipótesis','Módulos nᵢ coprimos dos a dos; solución única módulo N=producto.'),('Construcción','Nᵢ=N/nᵢ, Mᵢ=Nᵢ⁻¹ mod nᵢ. x=Σ aᵢNᵢMᵢ mod N.'),('Ejemplo','x≡2 mod3, x≡3 mod5 → 38≡8 mod15.'),('No coprimos','Para dos módulos, compatibilidad ssi MCD(m,n) divide a−b; solución única módulo mcm.')]},
]}

def cyclic_units(s):
    n=11;r=2.45;c=np.array([0,.3,0]);p=lambda k:c+r*np.array([np.cos(PI/2-TAU*(k-1)/10),np.sin(PI/2-TAU*(k-1)/10),0])
    s.play(Create(Circle(radius=r,color=EDGE,stroke_width=2).move_to(c)),run_time=.6)
    s.add(VGroup(*[label(k,*p(k)[:2],size=29,c=WHITE,w=.55)for k in range(1,n)]))
    seq=[pow(2,k,n)for k in range(11)];marker=Dot(p(1),color=AMBER,radius=.11);s.add(marker)
    for k,(u,v) in enumerate(zip(seq,seq[1:]),1):
        s.play(marker.animate.move_to(p(v)),Create(Arrow(p(u),p(v),buff=.19,tip_length=.12,stroke_width=2,color=CYAN)),run_time=.28)
    s.play(FadeIn(label('2⁵≡10, 2²≡4; orden(2)=10 módulo 11',0,-3.35,25,AMBER)),run_time=.4);s.wait(.35)
EPISODES['EP124']['scenes'].append(('El grupo multiplicativo','En ℤ₁₁*, 2 genera los diez elementos no nulos.','ord(2)=10','Para p=11, 10=2·5; comprobar 2⁵ y 2²\nno congruentes con 1 demuestra que es generador.',cyclic_units))
CHEAT['plates'].append({'title':'Grupo multiplicativo y generadores','frame':'EP124_06_C.png','rows':[('Unidades','ℤₙ*={a∈ℤₙ: MCD(a,n)=1}; grupo multiplicativo.'),('Para primo p','ℤₚ* tiene p−1 elementos y es cíclico.'),('Criterio','g generador ssi g^((p−1)/q)≠1 mod p para cada primo q que divide p−1.'),('Ejemplo','p=11, g=2; 2⁵≡10 y 2²≡4. Orden10. Fundamento de intercambio modular, ya tratado.') ]})
