from src.arith import *
from math import gcd
P,Q,N,E,D,PHI=13,19,247,17,89,216
M='CRIPTO';C=[pow(ord(a),E,N)for a in M]
FIX=[v for v in range(N)if pow(v,E,N)==v]
def rsa_grid(s,kind='phi'):
    # Exact bijection: x=19r+c, r=0..12,c=0..18.
    dx=.338;g=VGroup();pts=[]
    for v in range(N):
        r,c=divmod(v,19);x=(c-9)*dx;y=(6-r)*dx+.45
        box=Square(side_length=dx-.027,fill_color=GRID,fill_opacity=.45,stroke_width=.35,stroke_color=EDGE).move_to([x,y,0]);g.add(box)
    s.play(FadeIn(g),run_time=.5)
    if kind=='phi':
        bad=[v for v in range(N)if gcd(v,N)!=1]
        s.play(LaggedStart(*[g[v].animate.set_fill(ROSE,opacity=.85)for v in bad],lag_ratio=.035),run_time=1.1)
        good=[v for v in range(N)if gcd(v,N)==1]
        s.play(*[g[v].animate.set_fill(CYAN,opacity=.60)for v in good],run_time=.85)
        s.play(FadeIn(label('216 unidades · 31 no coprimos',0,-2.65,30,AMBER)),run_time=.4)
    else:
        s.play(LaggedStart(*[g[v].animate.set_fill(AMBER,opacity=.95)for v in FIX],lag_ratio=.1),run_time=1.4)
        for v in (0,1,246):s.play(Indicate(g[v],color=WHITE,scale_factor=1.25),run_time=.32)
        s.play(FadeIn(label('15 puntos fijos de 247 residuos',0,-2.8,29,AMBER)),run_time=.35)
    s.wait(.35)
def keys(s):
    p=pill('p=13',-2.0,2.55,w=2.2,c=CYAN,size=35);q=pill('q=19',2.0,2.55,w=2.2,c=CYAN,size=35);prod=pill('n=247',0,1.02,w=3.4,c=WHITE,size=36);phi=pill('φ(n)=216',0,-.25,w=3.4,c=CYAN,size=35);pub=pill('kpub=(17,247)',-1.95,-2.05,w=3.4,c=CYAN,size=28);priv=pill('kpriv=(89,247)',1.95,-2.05,w=3.4,c=AMBER,size=28)
    s.play(FadeIn(p),FadeIn(q),run_time=.45)
    s.play(GrowArrow(Arrow(p.get_bottom(),prod.get_top(),color=EDGE,buff=.04)),GrowArrow(Arrow(q.get_bottom(),prod.get_top(),color=EDGE,buff=.04)),FadeIn(prod),run_time=.65)
    s.play(GrowArrow(Arrow(prod.get_bottom(),phi.get_top(),color=EDGE,buff=.04)),FadeIn(phi),run_time=.5)
    s.play(GrowArrow(Arrow(phi.get_bottom(),pub.get_top(),color=CYAN,buff=.05)),GrowArrow(Arrow(phi.get_bottom(),priv.get_top(),color=AMBER,buff=.05)),FadeIn(pub),FadeIn(priv),run_time=.65)
    s.play(FadeIn(label('p, q, d privados · n, e públicos',0,-3.25,26,AMBER)),run_time=.35);s.wait(.35)
def exponent(s,base,ex):
    powers=[];k=1
    while k<=ex:powers.append((k,pow(base,k,N)));k*=2
    n=len(powers);dy=.68;y=2.75;rows=VGroup()
    selected=[v for k,v in powers if ex&k]
    for i,(k,r) in enumerate(powers):
        a=pill(f'{base}^{k}',-2.00,y-i*dy,w=2.55,h=.58,c=CYAN if ex&k else EDGE,size=25)
        b=pill(str(r),.55,y-i*dy,w=1.65,h=.58,c=AMBER if ex&k else MUTED,size=27)
        arrow=Arrow(a.get_right(),b.get_left(),buff=.035,color=AMBER if ex&k else EDGE,tip_length=.12)
        s.play(FadeIn(a),GrowArrow(arrow),FadeIn(b),run_time=.36);rows.add(VGroup(a,arrow,b))
    s.play(FadeIn(label('Potencias por cuadrados sucesivos (mod 247)',0,3.48,25,MUTED)),run_time=.25)
    for i,(k,r) in enumerate(powers):
        if ex&k:s.play(Indicate(rows[i][2],color=AMBER,scale_factor=1.1),run_time=.22)
    res=pow(base,ex,N);s.play(FadeIn(label(' · '.join(map(str,selected))+f' ≡ {res} (mod 247)',0,-3.15,29,AMBER)),run_time=.4);s.wait(.4)
def message(s,decrypt=False):
    a=C if decrypt else list(map(ord,M));b=list(map(ord,M))if decrypt else C
    letters=list(M);coords=np.linspace(-3.05,3.05,6);top=VGroup();bottom=VGroup()
    for i,x in enumerate(coords):
        top.add(pill(str(a[i]),x,1.8,w=1.03,h=.8,c=CYAN,size=26));bottom.add(pill(str(b[i]),x,-.6,w=1.03,h=.8,c=AMBER,size=26))
    if not decrypt:
        s.add(VGroup(*[label(ch,x,2.85,29,WHITE)for ch,x in zip(letters,coords)]))
    s.play(LaggedStart(*[FadeIn(t)for t in top],lag_ratio=.11),run_time=.7)
    for i,x in enumerate(coords):
        s.play(GrowArrow(Arrow([x,1.2,0],[x,.0,0],buff=.05,color=EDGE,tip_length=.12)),FadeIn(bottom[i]),run_time=.38)
    if decrypt:s.play(FadeIn(VGroup(*[label(ch,x,-1.75,30,WHITE)for ch,x in zip(letters,coords)])),run_time=.45)
    s.play(FadeIn(label('CRIPTO → criptograma' if not decrypt else 'Criptograma → CRIPTO',0,-3.05,30,AMBER)),run_time=.35);s.wait(.4)
def flow(s):
    a=pill('Mensaje M',0,2.7,w=4.2,h=.75,c=CYAN,size=30);seed=pill('Semilla aleatoria',-2,1.1,w=3.5,c=AMBER,size=25);enc=pill('EME-OAEP',1.85,1.1,w=3.3,c=CYAN,size=28);rep=pill('Representante m',0,-.55,w=4.3,c=CYAN,size=29);out=pill('RSAEP → c',0,-2.2,w=4.3,c=AMBER,size=31)
    s.play(FadeIn(a),FadeIn(seed),run_time=.5);s.play(GrowArrow(Arrow(a.get_bottom(),enc.get_top(),buff=.04,color=EDGE)),GrowArrow(Arrow(seed.get_right(),enc.get_left(),buff=.04,color=AMBER)),FadeIn(enc),run_time=.65)
    s.play(GrowArrow(Arrow(enc.get_bottom(),rep.get_top(),buff=.04,color=EDGE)),FadeIn(rep),run_time=.48);s.play(GrowArrow(Arrow(rep.get_bottom(),out.get_top(),buff=.04,color=EDGE)),FadeIn(out),run_time=.5);s.wait(.5)
def cover(ep):
    return VGroup(label('13 × 19 = 247',0,1.8,52,CYAN),label({'EP130':'¿Cómo nacen las claves?','EP131':'67 → 97 → 67','EP132':'m → m: ¿por qué?'}[ep],0,.2,40,AMBER),label(EPISODES[ep]['question'],0,-3.4,27,MUTED))
EPISODES={
'EP130':{'title':'Euler y generación de claves RSA','hook':'¿Cómo pueden dos primos crear dos claves distintas que se complementan?','question':'¿Cómo generamos la clave pública y la privada en RSA?','rehook':'El secreto surge de invertir un exponente en una aritmética modular.','scenes':[
('Dos primos distintos','Ejemplo didáctico p=13 y q=19.','n=pq=247','El módulo n es público. Los factores\np y q deben permanecer privados.',keys),
('La función de Euler','φ(n) cuenta los residuos coprimos con n.','φ(247)=12·18=216','La fórmula (p−1)(q−1) vale para\nn=pq con primos distintos, no para todo compuesto.',lambda s:rsa_grid(s,'phi')),
('Elegir e','1<e<φ(n), y MCD(e,φ(n))=1.','MCD(17,216)=1','Un e coprimo es invertible módulo φ.\n65537 es común en parámetros reales.',lambda s:euclid_rect(s,216,17)),
('Encontrar el inverso d','Euclides extendido, no dividir literalmente.','17·89=7·216+1','Así d=89 verifica ed≡1 (mod216).\nTambién se puede usar λ(n).',lambda s:steps(s,['216=12·17+12','17=12+5; 12=2·5+2','5=2·2+1','1=89·17−7·216','d=89'])),
('Pública y privada','La clave de cifrado se comparte.','kpub=(e,n); kpriv=(d,n)','(17,247) pública; (89,247) privada.\nEjemplo deliberadamente inseguro.',keys)
]},
'EP131':{'title':'Cifrado y descifrado RSA','hook':'¿Cómo vuelve el número 97 a ser 67 sin revelar el exponente privado?','question':'¿Por qué la exponenciación modular recupera el mensaje?','rehook':'No hace falta calcular potencias gigantes: mirá los cuadrados.','scenes':[
('Un entero por mensaje','Ejemplo de texto sin padding, solo didáctico.','0≤m<n; c=mᵉ mod n','CRIPTO en ASCII: 67,82,73,80,84,79.\nTodos son menores que 247.',lambda s:message(s)),
('Exponenciación eficiente','Para C: m=67 y e=17=16+1.','67¹⁷ mod247=97','Cuadramos y reducimos tras cada paso.\n42·67≡97 mod247.',lambda s:exponent(s,67,17)),
('Cifrado de seis caracteres','El mismo e=17 y n=247.','c=(97,244,177,214,145,222)','Esta demostración determinista carácter\npor carácter NO es cifrado seguro.',lambda s:message(s)),
('Descifrar con d','97 elevado a 89=64+16+8+1.','97⁸⁹ mod247=67','Producto de residuos seleccionados.\nRecuperamos la letra C.',lambda s:exponent(s,97,89)),
('Recuperar todos los residuos','ed=1+7φ(n).','(mᵉ)ᵈ≡m (mod n)','Euler para unidades; para no unidades\nla demostración se completa por CRT.',lambda s:message(s,True))
]},
'EP132':{'title':'Puntos fijos y RSA moderno','hook':'¿Hay mensajes que quedan iguales después de aplicar RSA?','question':'¿Por qué un punto fijo no significa que RSA no pueda cifrarlo?','rehook':'Cero, uno y menos uno son solo el comienzo: hay otros doce en este ejemplo.','scenes':[
('Puntos fijos del RSA elemental','Operación de potencia modular sin codificación.','mᵉ≡m (mod n)','0,1,n−1 son puntos fijos si e es impar.\nSon entradas válidas, no errores.',lambda s:steps(s,['0¹⁷ mod247=0','1¹⁷ mod247=1','246¹⁷≡(−1)¹⁷≡246'])),
('Hay otros puntos fijos','Enumeramos todos los 247 residuos.','|{m : m¹⁷≡m}|=15','El tablero marca exactamente los 15.\nNo se limitan a 0,1 y 246.',lambda s:rsa_grid(s,'fix')),
('Contar mediante grupos y CRT','Para x≠0 módulo p: x¹⁶=1.','(1+MCD(16,12))·(1+MCD(16,18))=15','5 opciones módulo13 y 3 módulo19.\nCada par determina un único residuo.',lambda s:steps(s,['Módulo 13: 1+4=5','Módulo 19: 1+2=3','CRT: 5·3=15'])),
('El RSA elemental no es seguro','Determinista: mismo m produce mismo c.','RSAEP ≠ esquema de cifrado seguro','Factorizar n rompe este ejemplo.\nNo se prueba equivalencia general de dificultades.',lambda s:steps(s,['n=13·19=247','φ(n)=216; e=17 → d=89','Secreto recuperable con primos pequeños'])),
('Codificación moderna','RSAES-OAEP combina codificación y RSAEP.','EME-OAEP → RSAEP','La semilla aleatoria cambia representantes.\nUsar bibliotecas y estándares; PSS es firma.',flow)
]}}
CHEAT={'id':'CS047','title':'RSA matemático','plates':[
{'title':'Generar claves','frame':'EP130_02_C.png','rows':[('Módulo','p,q primos distintos; n=pq. Ej.13·19=247.'),('Euler','φ(n)=(p−1)(q−1)=216; para n general usar φ(n)=n∏(1−1/p).'),('Exponente','1<e<φ(n), MCD(e,φ)=1. e=17.'),('Inverso','ed≡1 modφ; d=89. Pública (e,n), privada (d,n), p,q secretos.')]},
{'title':'Cifrado / descifrado','frame':'EP131_02_C.png','rows':[('Primitivas','0≤m,c<n; c=mᵉ modn; m=cᵈ modn.'),('Cuadrados','67²≡43; 67⁴≡120; 67⁸≡74; 67¹⁶≡42 mod247.'),('Ejemplo','67¹⁷≡42·67≡97; 97⁸⁹≡67 mod247.'),('Correctitud','ed≡1 modφ; Euler para unidades y CRT para todos los residuos.')]},
{'title':'Puntos fijos','frame':'EP132_02_C.png','rows':[('Definición','mᵉ≡m modn. No son entradas prohibidas.'),('Casos','0,1,n−1 para e impar. Hay otros.'),('Conteo','p,q distintos: (1+MCD(e−1,p−1))(1+MCD(e−1,q−1)). Ej:15 de 247.'),('Seguridad','RSA elemental determinista; los puntos fijos no invalidan el esquema moderno.')]},
{'title':'RSA en la práctica','frame':'EP132_05_C.png','rows':[('RSAES-OAEP','Codificación aleatorizada más RSAEP; RFC 8017. No cifrar carácter a carácter.'),('RSASSA-PSS','Esquema distinto para firmas digitales.'),('Parámetros','Material didáctico con primos diminutos no proporciona seguridad.'),('Precaución','Factorizar n permite recuperar d; no afirmar equivalencia matemática general con invertir RSA.')]},
]}
