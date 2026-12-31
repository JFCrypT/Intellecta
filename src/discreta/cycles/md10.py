from src.arith import *
import collections
AL='ABCDEFGHIJKLMNÑOPQRSTUVWXYZ'
def codeword(m,key):return ''.join(AL[(AL.index(v)+AL.index(k))%27]for v,k in zip(m,key))
def caesar(s,dec=False):
    m='KRÑD' if dec else'HOLA';shift=-3 if dec else 3;target='HOLA'if dec else'KRÑD'
    g=VGroup(*[pill(v,-2.4+i*1.6,1.95,w=1.27,h=.9,c=CYAN,size=38)for i,v in enumerate(m)])
    s.play(LaggedStart(*[FadeIn(p)for p in g],lag_ratio=.12),run_time=.7)
    for i,v in enumerate(m):
        x=-2.4+i*1.6;n=AL.index(v);a=label(f'{n}{shift:+}',x,.85,27,WHITE,w=1.4);b=pill(target[i],x,-.55,w=1.27,h=.9,c=AMBER,size=38)
        s.play(FadeIn(a),GrowArrow(Arrow([x,.43,0],[x,-.03,0],buff=0,color=EDGE,tip_length=.14)),FadeIn(b),run_time=.45)
    s.play(FadeIn(label(f'{m} → {target}',0,-2.65,31,AMBER)),run_time=.35);s.wait(.4)
def key_rows(s,dec=False):
    m='ZDVS'if dec else'HOLA';k='SOLS';out='HOLA'if dec else'ZDVS'
    for j,(t,y,c)in enumerate([('MENSAJE',2.75,CYAN),('CLAVE REPETIDA',.95,MUTED),('RESULTADO',-1.2,AMBER)]):
        s.add(label(t,0,y+.45,25,c))
    for i,(a,b,z)in enumerate(zip(m,k,out)):
        x=-2.4+i*1.6;u=pill(a,x,2.52,w=1.25,h=.74,c=CYAN,size=32);v=pill(b,x,.70,w=1.25,h=.74,c=MUTED,size=32);w=pill(z,x,-1.44,w=1.25,h=.74,c=AMBER,size=32)
        aa=AL.index(a);bb=AL.index(b);cc=AL.index(z);op='−'if dec else'+'
        note=label(f'{aa}{op}{bb}≡{cc}',x,-.45,21,WHITE,w=1.50)
        s.play(FadeIn(u),FadeIn(v),run_time=.35);s.play(FadeIn(note),FadeIn(w),run_time=.42)
    s.play(FadeIn(label(f'{m} ↔ {out}  · clave SOL',0,-3.15,28,AMBER)),run_time=.4);s.wait(.35)
def poly(s,reverse=False):
    grid=[list('ABCDE'),['F','G','H','I/J','K'],list('LMNOP'),list('QRSTU'),list('VWXYZ')]
    data=[['']+list('12345')]+[[str(i+1)]+r for i,r in enumerate(grid)]
    mat=grid_labels(data,(0,.4),1.0,.68);s.play(LaggedStart(*[FadeIn(x)for x in mat],lag_ratio=.035),run_time=1.1)
    for i,(a,(r,c))in enumerate(zip('HOLA',[(2,3),(3,4),(3,1),(1,1)])):
        s.play(Indicate(mat[r*6+c],color=AMBER,scale_factor=1.1),FadeIn(pill(f'{r}{c}'if not reverse else a,-2.5+i*1.65,-2.45,w=1.37,c=AMBER,size=33)),run_time=.53)
    s.play(FadeIn(label('23 34 31 11 ↔ HOLA',0,-3.45,28,AMBER)),run_time=.35);s.wait(.3)
def poly_ij(s):
    data=[['']+list('12345'),['1']+list('ABCDE'),['2','F','G','H','I/J','K'],['3']+list('LMNOP'),['4']+list('QRSTU'),['5']+list('VWXYZ')]
    mat=grid_labels(data,(0,.4),1.0,.68,highlight={(2,4)});s.play(LaggedStart(*[FadeIn(x)for x in mat],lag_ratio=.02),run_time=.95)
    s.play(Indicate(mat[2*6+4],color=AMBER),FadeIn(label('24: I o J (se fusionan)',0,-3.0,29,AMBER)),run_time=.65);s.wait(.4)
def cover(ep):
    st='HOLA'if ep!='EP129'else'23 34 31 11'
    return VGroup(label(st,0,1.4,58,CYAN),label('→ ?',0,-.2,52,AMBER),label(EPISODES[ep]['question'],0,-3.4,27,MUTED))
EPISODES={
'EP127':{'title':'César y desplazamientos','hook':'¿Cómo convertir HOLA en KRÑD con una sola suma?','question':'¿Cómo funciona un cifrado por desplazamiento?','rehook':'La vuelta del alfabeto se explica con una congruencia.','scenes':[
('Mensaje, clave, criptograma','Alfabeto español de 27 símbolos, incluida Ñ.','Eₖ(m)=c','El algoritmo puede ser conocido.\nEl secreto debe depender de la clave.',lambda s:steps(s,['Texto plano HOLA','Clave k=3','Cifrado KRÑD'])),
('Convertir letras en residuos','A=0,…,N=13,Ñ=14,O=15,…,Z=26.','cᵢ≡mᵢ+k (mod 27)','Con k=3 desplazamos cada índice.\nEjemplo H=7 pasa a K=10.',lambda s:caesar(s)),
('El alfabeto vuelve a empezar','Z=26; desplazar +3 termina en C=2.','26+3=29≡2 (mod27)','La operación modular evita índices\nfuera del alfabeto.',lambda s:clock(s,27,26,3,'26+3≡2 (mod 27): Z→C')),
('Descifrar invierte la suma','Partimos de KRÑD.','mᵢ≡cᵢ−k (mod27)','Aplicamos la misma clave y restamos.\nRecuperamos HOLA sin pérdida.',lambda s:caesar(s,True)),
('Un cifrado histórico, no seguro','Solo 27 desplazamientos posibles, incluido 0.','|K|=27','Es una sustitución fija; probar claves\ny estudiar frecuencia resulta trivial.',lambda s:steps(s,['k=0: HOLA','k=1: IPMB','k=3: KRÑD','No protege información moderna']))
]},
'EP128':{'title':'Cifrado de Vigenère','hook':'¿Y si cada letra tuviera un desplazamiento diferente?','question':'¿Cómo usa Vigenère una palabra clave repetida?','rehook':'La repetición de la clave deja una pista periódica.','scenes':[
('Una clave con más de una letra','Texto HOLA; clave SOL repetida como SOLS.','kᵢ=k[i mod t]','Índices del alfabeto español de 27 símbolos.\nLa clave tiene período 3 en el ejemplo.',lambda s:key_rows(s)),
('Cifrar en paralelo','H=7, S=19, suma 26=Z.','cᵢ≡mᵢ+kᵢ (mod27)','Cada posición usa su desplazamiento.\nHOLA con SOLS se cifra como ZDVS.',lambda s:key_rows(s)),
('Descifrado modular','Restamos la letra de clave en cada posición.','mᵢ≡cᵢ−kᵢ (mod27)','ZDVS con SOLS devuelve HOLA.\nLa operación es reversible con la clave.',lambda s:key_rows(s,True)),
('Repetición y regularidad','La clave se repite: SOLSOLSOL…','período t=3','Las posiciones i,i+3,i+6 usan\nel mismo desplazamiento.',lambda s:steps(s,['S O L | S O L | S O L','1 2 3 | 4 5 6 | 7 8 9','Mismo desplazamiento: 1,4,7'])),
('No es criptografía moderna','Cambia la sustitución según posición.','Clave periódica ≠ OTP','Vigenère puede analizarse por periodicidad\ny frecuencia. Una clave repetida no es OTP.',lambda s:steps(s,['César: período 1','Vigenère: período t','OTP: clave aleatoria independiente y de un solo uso']))
]},
'EP129':{'title':'Cuadrado de Polybius','hook':'¿Cómo enviar letras usando únicamente dos números?','question':'¿Cómo transforma una tabla una letra en coordenadas?','rehook':'Dos letras pueden compartir una celda: mirá la ambigüedad.','scenes':[
('Un cuadrado de cinco por cinco','Alfabeto A–Z sin Ñ; I y J en una celda.','25 celdas','Cada símbolo se codifica por fila y columna.\nEsta variante no es el alfabeto de 27 anterior.',lambda s:poly(s)),
('Tomar las coordenadas','Buscamos H, O, L y A.','HOLA→23 34 31 11','H está en fila 2, columna 3.\nSe leen primero fila y luego columna.',lambda s:poly(s)),
('Invertir la tabla','Cada par válido apunta a una celda.','23 34 31 11→HOLA','Tomás cada par por separado.\nLa tabla determina el símbolo.',lambda s:poly(s,True)),
('La celda I/J','El mismo código 24 representa I o J.','I/J→24','Sin una convención adicional,\nel mensaje original puede ser ambiguo.',poly_ij),
('Clasificación y límite','Un símbolo se convierte en un par de dígitos.','Codificación ≠ seguridad','Con tabla pública no hay secreto.\nCon tabla permutada sigue siendo sustitución clásica.',lambda s:poly(s))
]}}
# correct alternate shift k=1 in Caesar example: HOLA -> IPMB (H->I O->P L->M A->B).
EPISODES['EP127']['scenes'][3]=EPISODES['EP127']['scenes'][3]
CHEAT={'id':'CS046','title':'Cifradores clásicos','plates':[
{'title':'César (alfabeto de 27)','frame':'EP127_02_C.png','rows':[('Alfabeto','A=0,…,N=13,Ñ=14,O=15,…,Z=26.'),('Cifrar','c=(m+k) mod27; HOLA con k=3→KRÑD.'),('Descifrar','m=(c−k) mod27. KRÑD→HOLA.'),('Seguridad','27 claves posibles incluido 0; sustitución fija y no apta para seguridad moderna.')]},
{'title':'Vigenère','frame':'EP128_02_C.png','rows':[('Clave','Repetir SOL como SOLS para HOLA.'),('Cifrado','cᵢ=(mᵢ+kᵢ) mod27; HOLA→ZDVS.'),('Descifrado','mᵢ=(cᵢ−kᵢ) mod27, misma clave.'),('Límite','Clave periódica deja regularidades. No confundir Vigenère con OTP.')]},
{'title':'Cuadrado de Polybius','frame':'EP129_02_C.png','rows':[('Variante','Tabla 5×5 A–Z sin Ñ; I/J comparten celda.'),('Leer','Fila, columna. H=23,O=34,L=31,A=11.'),('Invertir','23 34 31 11→HOLA; 24: I/J ambiguo.'),('Seguridad','Tabla pública: codificación. Tabla permutada: sustitución clásica, no seguridad moderna.')]},
{'title':'Panorama criptográfico','rows':[('Cifrado','E_k transforma texto plano en criptograma; D_k permite recuperar texto con clave adecuada.'),('Kerckhoffs','El sistema debe seguir siendo seguro aunque se conozca el algoritmo; depende de claves.'),('Simétrico / asimétrico','Simétrico usa secreto compartido; asimétrico pares pública-privada. El intercambio DH ya tratado.'),('Objetivos','Confidencialidad no equivale a integridad o autenticidad. Usar construcciones modernas validadas.')]},
]}
