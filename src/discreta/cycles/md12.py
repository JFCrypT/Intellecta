from src.arith import *
from itertools import groupby
SEED=(0,1,1,0)
def step(a):return (a[0]^a[-1],*a[:3])
ST=[];s=SEED
while s not in ST:ST.append(s);s=step(s)
SEQ=[a[-1]for a in ST]
def blockflow(s,mode='aes'):
    if mode=='aes':
        names=['128 bits','128 bits','128 bits'];top=[pill(x,c,2.25,w=2.05,h=.84,c=CYAN,size=30)for x,c in zip(names,[-2.3,0,2.3])]
        s.play(LaggedStart(*[FadeIn(x)for x in top],lag_ratio=.12),run_time=.55)
        core=pill('AESₖ',0,.35,w=3.7,h=.95,c=AMBER,size=42);s.play(FadeIn(core),run_time=.4)
        for i,t in enumerate(top):
            z=Dot(t.get_bottom(),color=CYAN,radius=.10);s.add(z);s.play(z.animate.move_to(core.get_top()),run_time=.35);s.remove(z)
        s.play(FadeIn(pill('128 bits por bloque',0,-1.85,w=5.5,h=.8,c=CYAN,size=30)),run_time=.4)
        s.play(FadeIn(label('Clave: 128, 192 o 256 bits',0,-3.15,26,AMBER)),run_time=.35);s.wait(.35)
    elif mode=='ecb':
        a=[pill(x,-2.35,y,w=2.1,h=.8,c=CYAN,size=30)for x,y in zip(['A','B','A'],[2.0,.35,-1.3])]
        c=[pill(x,2.35,y,w=2.1,h=.8,c=AMBER,size=30)for x,y in zip(['X','Y','X'],[2.0,.35,-1.3])]
        for i,(u,v)in enumerate(zip(a,c)):
            s.play(FadeIn(u),run_time=.25);ar=Arrow(u.get_right(),v.get_left(),buff=.06,color=EDGE,tip_length=.17);s.play(GrowArrow(ar),FadeIn(v),run_time=.45)
        s.play(Indicate(c[0],color=AMBER),Indicate(c[2],color=AMBER),FadeIn(label('Igual bloque + igual clave → igual salida',0,-3.25,27,AMBER)),run_time=.6);s.wait(.4)
    else:
        key=pill('Clave + nonce',-1.6,2.65,w=3.1,h=.8,c=CYAN,size=29);gen=pill('Generador',1.7,2.65,w=3.1,h=.8,c=CYAN,size=30)
        s.play(FadeIn(key),GrowArrow(Arrow(key.get_right(),gen.get_left(),buff=.05,color=EDGE)),FadeIn(gen),run_time=.7)
        xs=np.linspace(-3.1,3.1,8);m='10110010';k='11001100';c=''.join(str(int(x)^int(y))for x,y in zip(m,k))
        s.add(label('m',-3.75,.95,25,CYAN));s.add(label('k',-3.75,-.3,25,MUTED));s.add(label('c',-3.75,-1.55,25,AMBER))
        for i,x in enumerate(xs):
            u=pill(m[i],x,.95,w=.75,h=.55,c=CYAN,size=25);v=pill(k[i],x,-.3,w=.75,h=.55,c=MUTED,size=25);w=pill(c[i],x,-1.55,w=.75,h=.55,c=AMBER,size=25)
            s.play(FadeIn(u),FadeIn(v),FadeIn(w),run_time=.24)
        s.play(FadeIn(label('Ejemplo XOR ilustrativo · no ChaCha20 real',0,-3.25,25,AMBER)),run_time=.35);s.wait(.35)
def vernam(s,dec=False):
    a=0x40D8 if dec else 0xBECA;b=0xFE12;c=a^b
    rows=[f'{a:04X}',f'{b:04X}',f'{c:04X}'];binrows=[f'{a:016b}',f'{b:016b}',f'{c:016b}']
    for j,y in enumerate((2.3,.65,-1.0)):
        s.add(label(('c'if dec else'm')if j==0 else'k'if j==1 else('m'if dec else'c'),-3.72,y,26,(CYAN,MUTED,AMBER)[j]))
        s.add(label(rows[j],0,y+.58,30,(CYAN,MUTED,AMBER)[j]))
    for i,x in enumerate(np.linspace(-2.7,2.7,4)):
        for j,y in enumerate((2.3,.65,-1.0)):
            u=pill(binrows[j][4*i:4*i+4],x,y,w=1.68,h=.72,c=(CYAN,MUTED,AMBER)[j],size=28)
            s.play(FadeIn(u),run_time=.19)
        s.play(Indicate(u,color=AMBER),run_time=.20)
    s.play(FadeIn(label(f'{a:04X} ⊕ {b:04X} = {c:04X}',0,-3.25,29,AMBER)),run_time=.35);s.wait(.35)
def secrecy(s):
    data=[['m\\k','00','01','10','11']]+[[f'{a:02b}']+[f'{a^b:02b}'for b in range(4)]for a in range(4)]
    mat=grid_labels(data,(0,.45),1.35,.78);s.play(LaggedStart(*[FadeIn(o)for o in mat],lag_ratio=.055),run_time=1.2)
    for i in range(1,5):
        j=next(j for j in range(1,5)if data[i][j]=='10');s.play(Indicate(mat[i*5+j],color=AMBER),run_time=.34)
    s.play(FadeIn(label('Para cualquier m, P(c=10 | m)=1/4',0,-3.05,28,AMBER)),run_time=.4);s.wait(.4)
def reuse(s):
    rows=[('m₁','1011'),('m₂','0110'),('k','1100'),('c₁','0111'),('c₂','1010')];g=VGroup()
    for i,(a,b)in enumerate(rows):
        r=VGroup(label(a,-2.3,2.5-i*.82,28,CYAN),pill(b,0,2.5-i*.82,w=3.2,h=.67,c=AMBER if i>=3 else CYAN,size=30));g.add(r);s.play(FadeIn(r),run_time=.35)
    s.play(Indicate(g[3],color=AMBER),Indicate(g[4],color=AMBER),FadeIn(label('c₁⊕c₂ = m₁⊕m₂ = 1101',0,-3.0,30,AMBER)),run_time=.5);s.wait(.4)
def register(s):
    xs=[-2.25,-.75,.75,2.25];state=SEED;reg=VGroup(*[pill(str(b),x,.8,w=1.25,h=.9,c=CYAN,size=43)for x,b in zip(xs,state)])
    s.add(VGroup(*[label('D'+str(3-i),x,1.63,26,MUTED)for i,x in enumerate(xs)]));s.play(FadeIn(reg),run_time=.6)
    s.add(label('salida D₀',2.2,-.18,22,MUTED));s.add(label('D₃ ⊕ D₀',0,3.0,27,AMBER))
    feedback=VGroup(Line([-2.25,1.3,0],[-2.25,2.35,0],color=EDGE),Line([-2.25,2.35,0],[2.25,2.35,0],color=EDGE),Line([2.25,2.35,0],[2.25,1.3,0],color=EDGE));s.play(Create(feedback),run_time=.5)
    arr=VGroup(*[Arrow([x+.55,.8,0],[x+.93,.8,0],buff=0,color=AMBER,tip_length=.12)for x in xs[:-1]])
    for t in range(5):
        new=step(state); note=label(f't={t}: salida {state[-1]} · nuevo {new[0]}',0,-1.65,27,AMBER)
        s.play(FadeIn(note),FadeIn(arr),run_time=.22)
        # Animate all three moving values right and new feedback bit entering left.
        movers=VGroup(*[label(state[i],xs[i],-.65,30,AMBER)for i in range(3)])
        s.add(movers);s.play(*[movers[i].animate.move_to([xs[i+1],-.65,0])for i in range(3)],run_time=.40);s.remove(movers)
        repl=VGroup(*[pill(str(b),x,.8,w=1.25,h=.9,c=CYAN,size=43)for x,b in zip(xs,new)])
        s.play(Transform(reg,repl),FadeOut(note),FadeOut(arr),run_time=.30);state=new
    s.play(FadeIn(label('GF(2): sumar = XOR',0,-3.15,30,AMBER)),run_time=.3);s.wait(.35)
def state_cycle(s):
    n=15;r=2.95;center=np.array([0,.35,0]);p=lambda i:center+r*np.array([np.cos(PI/2-TAU*i/n),np.sin(PI/2-TAU*i/n),0])
    s.play(Create(Circle(radius=r,color=EDGE,stroke_width=2).move_to(center)),run_time=.55)
    tags=[]
    for i,a in enumerate(ST):
        x,y=p(i)[:2];tags.append(label(''.join(map(str,a)),x,y,19,CYAN,.92))
    s.add(*tags);d=Dot(p(0),radius=.11,color=AMBER);s.add(d)
    for i in range(1,n+1):s.play(d.animate.move_to(p(i%n)),run_time=.15,rate_func=linear)
    s.play(FadeIn(label('0110 → … → 0110 · T=15',0,-3.4,29,AMBER)),run_time=.4);s.wait(.35)
def seqplot(s):
    xs=np.linspace(-3.4,3.4,15);y=.65
    s.add(label('Un período, salida D₀',0,2.55,29,CYAN))
    for i,(x,b)in enumerate(zip(xs,SEQ)):
        s.play(FadeIn(pill(str(b),x,y,w=.43,h=.55,c=AMBER if b else CYAN,size=21)),run_time=.14)
    a=VGroup(label('1: 8',-1.85,-.75,35,AMBER),label('0: 7',1.85,-.75,35,CYAN));s.play(FadeIn(a),run_time=.4)
    s.play(FadeIn(label('Rachas cíclicas: 4,2,1,1 por longitud 1,2,3,4',0,-2.5,24,MUTED)),run_time=.4);s.wait(.4)
def acplot(s):
    xs=np.linspace(-3.3,3.3,15);zero=0
    s.add(Line([-3.55,zero,0],[3.55,zero,0],color=EDGE),label('C(τ)',-3.3,2.95,26,CYAN))
    for i,x in enumerate(xs):
        val=15 if i==0 else -1;h=val*.16
        line=Line([x,zero,0],[x,h,0],color=AMBER if i==0 else CYAN,stroke_width=5)
        s.play(Create(line),GrowFromCenter(Dot([x,h,0],radius=.06,color=AMBER if i==0 else CYAN)),run_time=.12)
        if i in (0,1,14):s.add(label(i,x,-.62,20,MUTED))
    s.add(label('15',-3.0,2.5,22,AMBER));s.add(label('−1',2.7,-.32,25,CYAN))
    s.play(FadeIn(label('C(τ)=15 si τ=0; −1 si 1≤τ≤14',0,-2.75,29,AMBER)),run_time=.4);s.wait(.4)
def cover(ep):
    return VGroup(label({'EP133':'BLOQUES ↔ FLUJO','EP134':'BECA ⊕ FE12','EP135':'0110 → … → 0110'}[ep],0,1.5,44,CYAN),label('¿Cómo funciona?',0,-.15,36,AMBER),label(EPISODES[ep]['question'],0,-3.4,27,MUTED))
EPISODES={
'EP133':{'title':'Cifradores de bloque y flujo','hook':'¿Por qué AES siempre transforma bloques de 128 bits, pero un cifrador de flujo no?','question':'¿Cuál es la diferencia entre bloque y flujo?','rehook':'Dos bloques iguales revelan un patrón si usamos el modo equivocado.','scenes':[
('Permutación con clave','AES es un cifrador de bloque de 128 bits.','Eₖ:{0,1}¹²⁸→{0,1}¹²⁸','Cada clave define una permutación.\nClave AES de 128,192 o 256 bits.',lambda s:blockflow(s)),
('Una clave, distintos bloques','El modo determina cómo usar la primitiva.','cᵢ=Eₖ(mᵢ) en ECB','ECB cifra cada bloque independientemente.\nNo usarlo para proteger datos estructurados.',lambda s:blockflow(s,'ecb')),
('Flujo de claves','Un flujo de bits o bytes se combina con el mensaje.','cᵢ=mᵢ⊕kᵢ','El generador produce keystream.\nChaCha20 es un ejemplo moderno.',lambda s:blockflow(s,'stream')),
('Bloque también puede crear flujo','CTR cifra contadores distintos y hace XOR.','kᵢ=Eₖ(contadorᵢ); cᵢ=mᵢ⊕kᵢ','Nunca repetir contador bajo la misma clave.\nCTR por sí solo no autentica.',lambda s:steps(s,['Contadores distintos','Eₖ(contador) → keystream','XOR con bloques del mensaje','No repetir entrada de contador'])),
('Confidencialidad e integridad','La comparación no es tamaño de bloque 1.','AEAD: cifrado + autenticación','AES-GCM y ChaCha20-Poly1305 combinan\nconfidencialidad con autenticación.',lambda s:steps(s,['AES: bloque 128 bits','ChaCha20: flujo de claves','AEAD: ciphertext + tag','Respetar gestión de nonces']))
]},
'EP134':{'title':'Vernam, XOR y One-Time Pad','hook':'¿Puede un criptograma no revelar absolutamente nada del mensaje?','question':'¿En qué condiciones XOR brinda secreto perfecto?','rehook':'Repetir una clave destruye esa propiedad aunque el algoritmo sea el mismo.','scenes':[
('XOR bit a bit','En GF(2), sumar es XOR.','0⊕0=0; 0⊕1=1; 1⊕1=0','XOR es su propia inversa.\n(m⊕k)⊕k=m.',lambda s:residue_table(s,2,'add',{(1,1),(1,2),(2,1),(2,2)})),
('Cifrado hexadecimal','Mensaje BECA, clave FE12 de 16 bits.','BECA ⊕ FE12 = 40D8','Convertimos cada dígito a cuatro bits.\nEl ejemplo solo ilustra XOR.',lambda s:vernam(s)),
('Descifrado','Misma clave, misma operación.','40D8 ⊕ FE12 = BECA','Cada bit vuelve al original\nporque k⊕k=0.',lambda s:vernam(s,True)),
('Secreto perfecto de Shannon','Clave uniforme, independiente, misma longitud, un uso.','P(C=c|M=m)=2⁻ᵗ','Para 2 bits hay cuatro claves equiprobables.\nEl criptograma no cambia P(M=m).',secrecy),
('Reusar la clave filtra datos','Dos mensajes, el mismo keystream.','c₁⊕c₂=m₁⊕m₂','No equivale a recuperar siempre ambos mensajes.\nReusar la clave elimina el secreto perfecto.',reuse)
]},
'EP135':{'title':'LFSR: realimentación y período','hook':'¿Cómo puede una máquina de cuatro bits recorrer quince estados sin repetirse?','question':'¿Qué determina el período y la calidad de un LFSR?','rehook':'Período máximo no significa seguridad criptográfica: el sistema sigue siendo lineal.','scenes':[
('Registro de desplazamiento','4 etapas, semilla 0110; salida D₀.','(a,b,c,d)→(a⊕d,a,b,c)','Cada reloj desplaza bits hacia D₀.\nEl nuevo bit es el XOR de los taps.',register),
('Polinomio de conexión','C(D)=1+D+D⁴ en GF(2).','L=4; C(D) primitivo','La convención coincide con el desplazamiento\ny la recurrencia de este ejemplo.',lambda s:steps(s,['S₀=0110','0110 → 0011 → 1001','1001 → 0100 → 0010','Nuevo bit = D₃⊕D₀'])),
('El ciclo de estados','Recorremos 15 estados no nulos.','Tmax=2⁴−1=15','Un polinomio primitivo y semilla no nula\ndan período máximo; cero queda fijo.',state_cycle),
('Balance y rachas','Secuencia 011001000111101.','N₁=8, N₀=7','Rachas cíclicas: 4 de 1, 2 de 2,\n1 de 3 ceros y 1 de 4 unos.',seqplot),
('Autocorrelación periódica','Coincidencias menos diferencias.','C(0)=15; C(τ)=−1 (τ≠0 mod15)','Se calcula para cada desplazamiento\ncíclico; propiedad de la m-secuencia.',acplot),
('Límite de seguridad','Es un sistema lineal sobre GF(2).','Período largo ≠ secreto perfecto','Un LFSR solo es predecible; no usarlo\ncomo cifrador moderno sin construcción segura.',lambda s:steps(s,['Semilla no nula → ciclo','Propiedades estadísticas buenas','Dependencia lineal de los bits','No equivale a OTP ni a CSPRNG']))
]}}
CHEAT={'id':'CS048','title':'Bloque, Vernam y LFSR','plates':[
{'title':'Bloque frente a flujo','frame':'EP133_03_C.png','rows':[('AES','Bloque fijo 128 bits; claves de 128/192/256 bits.'),('Flujo','Keystream y XOR: cᵢ=mᵢ⊕kᵢ. Ejemplo ChaCha20.'),('Modo','CTR usa cifrador de bloque para generar flujo. ECB revela patrones.'),('Seguridad','AEAD (AES-GCM, ChaCha20-Poly1305); no confundir cifrado con autenticación.')]},
{'title':'Vernam y One-Time Pad','frame':'EP134_02_C.png','rows':[('XOR','c=m⊕k; m=c⊕k. Ejemplo BECA⊕FE12=40D8.'),('OTP','Clave uniforme, independiente, misma longitud, solo una vez.'),('Secreto perfecto','P(C=c|M=m)=2⁻ᵗ; P(M=m|C=c)=P(M=m) si P(C=c)>0.'),('Reutilización','c₁⊕c₂=m₁⊕m₂; no garantiza integridad ni autenticidad.')]},
{'title':'LFSR y período','frame':'EP135_03_C.png','rows':[('Modelo','(a,b,c,d)→(a⊕d,a,b,c), salida d; GF(2).'),('Ejemplo','Semilla 0110; C(D)=1+D+D⁴ primitivo.'),('Período','T=15=2⁴−1, estado nulo absorbente. Irreducible no implica primitivo.'),('Límite','Período máximo no implica impredecibilidad criptográfica.')]},
{'title':'Propiedades de la m-secuencia','frame':'EP135_05_C.png','rows':[('Secuencia','011001000111101; 8 unos y 7 ceros.'),('Rachas cíclicas','4 de longitud 1,2 de longitud 2,1 de 3 ceros,1 de 4 unos.'),('Autocorrelación','C(0)=15; C(τ)=−1 para 1≤τ≤14 (periódica, no normalizada).'),('Límite','Propiedades estadísticas no equivalen a seguridad de un cifrador.')]},
]}
