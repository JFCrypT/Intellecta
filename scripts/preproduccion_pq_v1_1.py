"""Preproducción visual PQC v1.1, sin audio ni publicación."""
from pathlib import Path
import sys,json,hashlib,math
import numpy as np
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from src.produccion.revision_didactica import compose,font,place_formula,BG,PANEL,GRID,WHITE,MUTED,CYAN,AMBER,content_pixel_change
from cheatsheets import style as cs
# título, definición, fórmula, aplicación, diagrama, narración.
D={
'EP064':('ML-KEM: SECRETO COMPARTIDO',[
('¿Cómo acordar una clave poscuántica?','ML-KEM establece un secreto compartido mediante encapsulación de claves (KEM).',r'(e_k,d_k)\leftarrow\mathrm{KeyGen}()','FIPS 203. Deriva de CRYSTALS-Kyber; no cifra directamente mensajes de aplicación.','keys','Un mecanismo de encapsulación de claves permite establecer un secreto compartido sin enviarlo directamente. ML-KEM es el estándar FIPS doscientos tres, derivado de Kyber.'),
('Fundamento: Module-LWE','Se trabaja con módulos de polinomios y ecuaciones lineales con un error pequeño.',r'\mathbf{t}=\mathbf{A}\mathbf{s}+\mathbf{e}\ (\mathrm{mod}\ q)','R = Zq[x]/(x²⁵⁶+1), q=3329. Ejemplo escalar ilustrativo: módulo 17, no seguro.','lwe','La seguridad se relaciona con Module Learning with Errors. El producto matricial tiene un pequeño error. En este ejemplo escalar, solo para ilustrar, cinco por tres más uno da dieciséis módulo diecisiete. En ML-KEM se utilizan polinomios y dimensiones mucho mayores.'),
('Encapsular con la clave pública','El emisor usa e_k y aleatoriedad interna; obtiene un secreto K y un ciphertext c.',r'(K,c)\leftarrow\mathrm{Encaps}(e_k)','Solo c se transmite. K tiene 32 bytes en todos los conjuntos ML-KEM.','encaps','El emisor recibe la clave pública de encapsulación. Encapsula y obtiene dos resultados: un secreto de treinta y dos bytes y un ciphertext. Solo transmite el ciphertext.'),
('Decapsular con la clave privada','El receptor usa d_k y c para recuperar el mismo secreto de una encapsulación válida.',r'K^\prime\leftarrow\mathrm{Decaps}(d_k,c)','K=K′ en funcionamiento correcto; el estándar incorpora rechazo implícito para c inválidos.','decaps','El receptor decapsula con su clave privada. Si la encapsulación es válida, ambos comparten el mismo secreto, salvo la diminuta probabilidad de fallo especificada. El estándar incorpora rechazo implícito para entradas inválidas de longitud válida.'),
('Aplicación a comunicaciones','El secreto se incorpora a la derivación de claves de un protocolo autenticado.',r'K_{\mathrm{sesion}}=\mathrm{KDF}(K,\mathrm{contexto})','Con una clave derivada se usa AEAD. Un KEM por sí solo no autentica identidades.','aead','En un protocolo, el secreto alimenta una derivación de claves. Después se usa cifrado autenticado, por ejemplo AES GCM. El KEM por sí solo no autentica a las partes: hacen falta las garantías del protocolo.')
]),
'EP065':('ML-DSA: FIRMA DIGITAL',[
('Firma digital poscuántica','ML-DSA permite comprobar integridad y autenticidad con una clave pública confiable.',r'\sigma\leftarrow\mathrm{Sign}(s_k,M)','FIPS 204, derivado de CRYSTALS-Dilithium. Firma no equivale a cifrado.','sign','¿Cómo firmar un documento frente a la amenaza cuántica? ML-DSA es el estándar FIPS doscientos cuatro, derivado de Dilithium. No oculta el mensaje: permite validar su integridad y la firma.'),
('Problemas de retículas','Module-LWE oculta información con ruido. Module-SIS busca relaciones modulares cortas.',r'\mathbf{A}\mathbf{z}=\mathbf{0}\ (\mathrm{mod}\ q)','Module-SIS exige z no nulo y pequeño. Ilustración geométrica 2D; el esquema real usa módulos de polinomios.','lattice','ML-DSA se apoya en problemas de retículas modulares, relacionados con Module-LWE y Module-SIS. Este último busca relaciones no nulas y cortas que satisfagan una ecuación modular. La ilustración bidimensional no representa los parámetros reales.'),
('Firmar: desafío y respuesta','Un compromiso aleatorio se vincula al mensaje mediante una función hash.',r'\mathbf{z}=\mathbf{y}+c\mathbf{s}_1','μ vincula clave pública y mensaje; w₁ son bits altos. Se controlan normas y se aplica rechazo.','response','El firmante genera un vector de enmascaramiento y un compromiso. El hash vincula ese compromiso con el mensaje y genera un desafío. La respuesta combina el enmascaramiento con parte del secreto. Se descartan respuestas que no cumplan las cotas.'),
('Verificar la firma','El verificador reconstruye información del compromiso y vuelve a calcular el desafío.',r'\mathrm{Verify}(p_k,M,\sigma)\in\{0,1\}','ML-DSA usa redondeos, pistas y cotas; no se recupera la clave privada.','verify','El verificador usa la clave pública, el mensaje y la firma. Reconstruye la información necesaria del compromiso y comprueba el desafío y las cotas. El resultado es aceptar o rechazar, no recuperar la clave privada.'),
('Tamaños y aplicaciones','Las firmas permiten autenticar software, firmware, documentos o credenciales.',r'\mathrm{ML\!\!-\!\!DSA\!\!-\!\!44}:\ |\sigma|=2420\ \mathrm{B}','ML-DSA-44: clave pública 1312 bytes. FIPS 204, tabla 2. Claves públicas confiables.','sizesd','Por ejemplo, ML-DSA cuarenta y cuatro usa una clave pública de mil trescientos doce bytes y una firma de dos mil cuatrocientos veinte. Se puede aplicar a firmware o documentos; la clave pública debe estar autenticada.')
]),
'EP066':('SLH-DSA: FIRMAS HASH',[
('¿Firmar solamente con hashes?','SLH-DSA es una firma digital basada en funciones hash, sin estado persistente de índice.',r'\sigma=\mathrm{Sign}(s_k,M)','FIPS 205, derivado de SPHINCS+. No usa retículas; sin estado no significa sin clave privada.','hash','SLH-DSA es una alternativa poscuántica basada en hash, derivada de SPHINCS más. No necesita llevar un contador persistente de índices entre firmas; sigue teniendo una clave privada.'),
('Árbol de Merkle','Se combinan pares de nodos con hash hasta obtener una raíz que compromete las hojas.',r'R=H(H(L_0\Vert L_1)\Vert H(L_2\Vert L_3))','Esquema abstracto de cuatro hojas. La doble barra concatena. El estándar usa funciones hash direccionadas.','merkle','Un árbol de Merkle combina pares de nodos mediante una función hash. Cuatro hojas producen dos nodos internos y finalmente una raíz. Esta raíz compromete el conjunto de hojas.'),
('Camino de autenticación','Con una hoja y los hermanos del camino se puede reconstruir la raíz.',r'R=H(H(L_0\Vert L_1)\Vert N_{23})','Ejemplo: autenticar L0 usando L1 y N23. El orden de los hermanos importa.','path','Si queremos comprobar la hoja cero, no necesitamos descargar todo el árbol. Conocemos su hermano, la hoja uno, y el nodo del otro subárbol. Aplicando los hashes en el orden correcto reconstruimos la raíz.'),
('Construcción SLH-DSA','FORS firma un resumen; un hipertree de XMSS y WOTS+ autentica su clave pública.',r'\sigma=R_{\mathrm{rand}}\Vert\sigma_{\mathrm{FORS}}\Vert\sigma_{\mathrm{HT}}','La raíz final reconstruida se compara con la raíz de la clave pública. Diagrama conceptual.','hypertree','SLH-DSA combina un conjunto de árboles FORS con un hipertree de XMSS. Cada capa utiliza firmas WOTS más. El verificador reconstruye la raíz final y la compara con la clave pública.'),
('Tamaño frente a velocidad','Los parámetros s favorecen firmas pequeñas; los f favorecen una firma más rápida.',r'|\sigma_s|=7856\ \mathrm{B},\quad |\sigma_f|=17088\ \mathrm{B}','SLH-DSA-SHA2-128s y 128f: clave pública 32 bytes. FIPS 205, tabla 2.','sizess','Para SHA dos ciento veintiocho, la variante ese produce firmas de siete mil ochocientos cincuenta y seis bytes; la variante efe, de diecisiete mil ochenta y ocho. Las claves públicas tienen treinta y dos bytes. Elegir depende del ancho de banda y del tiempo de firma.')
])}
def txt(d,xy,s,n=33,c=WHITE,b=False,a=None):d.text(xy,s,font=font(n,b),fill=c,anchor=a)
def mid(d,y,s,n=33,c=WHITE,b=False):txt(d,(510,y),s,n,c,b,'mt')
def box(d,b,c=GRID):d.rounded_rectangle(b,20,fill=PANEL,outline=c,width=4)
def arr(d,a,b,c=CYAN):
 d.line((a,b),fill=c,width=6);t=math.atan2(b[1]-a[1],b[0]-a[0]);d.polygon([b,(b[0]-19*math.cos(t-.5),b[1]-19*math.sin(t-.5)),(b[0]-19*math.cos(t+.5),b[1]-19*math.sin(t+.5))],fill=c)
def flow(im,d,rows,u):
 for i,(a,b) in enumerate(rows):
  y=540+255*i; box(d,(110,y,910,y+205),AMBER if u<1 and i==min(len(rows)-1,int(u*len(rows))) else GRID)
  mid(d,y+22,a,35,CYAN,True);place_formula(im,b,(145,y+84,875,y+181))
  if i<len(rows)-1:arr(d,(510,y+205),(510,y+247))
def tree(d,u,path=False):
 pts={'R':(510,660),'N01':(295,900),'N23':(725,900),'L0':(185,1140),'L1':(405,1140),'L2':(615,1140),'L3':(835,1140)}
 edges=[('L0','N01'),('L1','N01'),('L2','N23'),('L3','N23'),('N01','R'),('N23','R')]
 for a,b in edges:
  x,y=pts[a];xx,yy=pts[b];arr(d,(x,y-47),(xx,yy+47),AMBER if path and a in ('L1','N23') else GRID if u<.5 and b=='R' else CYAN)
 for n,(x,y) in pts.items():
  col=AMBER if path and n in ('L1','N23') else CYAN if path and n in ('L0','N01','R') else GRID
  box(d,(x-82,y-47,x+82,y+47),col);txt(d,(x,y),n,35,WHITE,True,'mm')
 mid(d,1285,'N01 = H(L0 || L1)',32,MUTED,True)
 if path:mid(d,1345,'Ámbar: hermanos del camino',29,AMBER)
def art(k,u=1):
 im=Image.new('RGB',(1080,1920),BG);d=ImageDraw.Draw(im)
 diagrams={
 'keys':[('RECEPTOR',r'\mathrm{ML\!\!-\!\!KEM.KeyGen}()'),('CLAVE PÚBLICA',r'e_k\ \longrightarrow\ \mathrm{emisor}'),('CLAVE PRIVADA',r'd_k\ \mathrm{reservada}')],
 'lwe':[('MODELO ESCALAR DIDÁCTICO',r'q=17,\quad a=5,\ s=3,\ e=1'),('ECUACIÓN SIN ERROR',r'5\times3=15'),('ECUACIÓN CON ERROR',r't=(15+1)\ \mathrm{mod}\ 17=16')],
 'encaps':[('ENTRADA',r'e_k+\mathrm{azar}'),('SALIDA LOCAL',r'K\ (32\ \mathrm{bytes})'),('SALIDA POR EL CANAL',r'c\longrightarrow\mathrm{receptor}')],
 'decaps':[('EMISOR',r'K\quad\vert\quad c'),('CANAL Y RECEPTOR',r'c\longrightarrow\mathrm{Decaps}(d_k,c)'),('MISMO SECRETO',r'K^\prime=K')],
 'aead':[('SECRETO DEL KEM',r'K'),('DERIVACIÓN',r'K_{\mathrm{sesion}}=\mathrm{KDF}(K,\mathrm{ctx})'),('CIFRADO AUTENTICADO',r'(C,T)=\mathrm{AEAD}(K_{\mathrm{sesion}},M,\ldots)')],
 'sign':[('FIRMANTE',r'(p_k,s_k)\leftarrow\mathrm{KeyGen}()'),('DOCUMENTO Y SECRETO',r'\mathrm{Sign}(s_k,M)\longrightarrow\sigma'),('ENVÍO',r'(M,\sigma)\longrightarrow\mathrm{receptor}')],
 'response':[('COMPROMISO',r'\mathbf{w}=\mathbf{A}\mathbf{y}'),('DESAFÍO (ESQUEMA)',r'c=\mathrm{SampleInBall}(H(\mu,\mathbf{w}_1))'),('RESPUESTA',r'\mathbf{z}=\mathbf{y}+c\mathbf{s}_1')],
 'verify':[('ENTRADAS PÚBLICAS',r'(p_k,M,\sigma)'),('VERIFICACIÓN',r'\mathrm{Verify}(p_k,M,\sigma)'),('RESULTADO',r'\mathrm{Aceptar}\ (1)\quad\mathrm{o}\quad\mathrm{rechazar}\ (0)')],
 'sizesd':[('CLAVE PÚBLICA',r'1312\ \mathrm{B}'),('FIRMA',r'2420\ \mathrm{B}'),('CLAVE PRIVADA EXPANDIDA',r'2560\ \mathrm{B}')],
 'hash':[('DATOS',r'M'),('FUNCIÓN HASH',r'H(M)'),('FIRMA DIGITAL',r'\sigma=\mathrm{SLH\!\!-\!\!DSA.Sign}(s_k,M)')],
 'hypertree':[('FORS',r'\mathrm{resumen}\longrightarrow PK_{\mathrm{FORS}}'),('HIPERTREE XMSS / WOTS+',r'PK_{\mathrm{FORS}}\longrightarrow R_{\mathrm{superior}}'),('VERIFICACIÓN',r'R_{\mathrm{superior}}=PK_{\mathrm{root}}')],
 'sizess':[('SHA2-128s: FIRMA PEQUEÑA',r'7856\ \mathrm{B}'),('SHA2-128f: FIRMA RÁPIDA',r'17088\ \mathrm{B}'),('CLAVE PÚBLICA (AMBAS)',r'32\ \mathrm{B}')]
 }
 if k in diagrams:flow(im,d,diagrams[k],u)
 elif k in ('merkle','path'):tree(d,u,k=='path')
 elif k=='lattice':
  o=np.array([510,940]);v1=np.array([88,-27]);v2=np.array([24,-88])
  for i in range(-3,4):
   for j in range(-3,4):
    p=o+i*v1+j*v2;d.ellipse((p[0]-7,p[1]-7,p[0]+7,p[1]+7),fill=MUTED)
  for v in (v1,v2):arr(d,tuple(o),tuple(o+v),CYAN)
  p=o+v1+v2;arr(d,tuple(o),tuple(o+(v1+v2)*u),AMBER)
  mid(d,550,'RETÍCULA 2D ILUSTRATIVA',34,CYAN,True)
  mid(d,1320,'Vectores enteros y relaciones cortas',31,WHITE,True)
 return im
def frame(ep,i,u=1):
 t,rows=D[ep];a,b,c,e,k,_=rows[i-1];return compose(art(k,u),t,dict(title=a,definition=b,formula=c,application=e),i,len(rows),ep,u)
CS=[
('Tres estándares poscuánticos','01 / Función y fundamento',[('ML-KEM / FIPS 203',r'(K,c)\leftarrow\mathrm{Encaps}(e_k)','Establecimiento de claves, Module-LWE; KEM no es firma ni AEAD.'),('ML-DSA / FIPS 204',r'\sigma\leftarrow\mathrm{Sign}(s_k,M)','Firma de retículas modulares, derivada de Dilithium.'),('SLH-DSA / FIPS 205',r'\sigma\leftarrow\mathrm{Sign}(s_k,M)','Firma basada en hash, FORS + hipertree XMSS; derivada de SPHINCS+.')],'Diseñados para resistir ataques cuánticos conocidos; no seguridad absoluta.\nAlias didácticos: e_k, d_k, p_k, s_k. FIPS: ek, dk, pk, sk.'),
('ML-KEM: parámetros','02 / Tamaños en bytes',[('ML-KEM-512',r'|e_k|=800,\ |d_k|=1632,\ |c|=768','Secreto compartido de 32 bytes.'),('ML-KEM-768',r'|e_k|=1184,\ |d_k|=2400,\ |c|=1088','Secreto compartido de 32 bytes.'),('ML-KEM-1024',r'|e_k|=1568,\ |d_k|=3168,\ |c|=1568','Secreto compartido de 32 bytes.')],'FIPS 203 tabla 3. Autenticar las partes y derivar claves en el protocolo.'),
('ML-DSA y SLH-DSA','03 / Clave pública y firma, bytes',[('ML-DSA-44 / 65 / 87',r'|p_k|=1312,1952,2592','Firmas: 2420, 3309, 4627 bytes respectivamente.'),('SLH-DSA-SHA2-128s',r'|p_k|=32,\quad |\sigma|=7856','Variante s: firmas relativamente pequeñas.'),('SLH-DSA-SHA2-128f',r'|p_k|=32,\quad |\sigma|=17088','Variante f: firma relativamente rápida; más bytes.')],'FIPS 204 tabla 2 y FIPS 205 tabla 2. Ejemplos, no equivalencias de seguridad.'),
('Migrar con criterio','04 / Confidencialidad y autenticidad',[('ESTABLECER CLAVES',r'\mathrm{KEM}\longrightarrow\mathrm{KDF}\longrightarrow\mathrm{AEAD}','Usar protocolos y bibliotecas validadas; no implementar variantes caseras.'),('AUTENTICAR DATOS',r'\mathrm{Verify}(p_k,M,\sigma)','Firmas requieren claves públicas confiables y protección de claves privadas.'),('PLANIFICAR',r'\mathrm{Inventario}\longrightarrow\mathrm{Pruebas}\longrightarrow\mathrm{Migracion}','Evaluar tamaño, latencia, memoria, interoperabilidad y agilidad criptográfica.')],'Ningún algoritmo elimina fallos de implementación ni canales laterales.')
]
def card(i):
 title,sub,rows,end=CS[i-1];im,d=cs.page('CS025',title,sub,i,len(CS),'CRIPTOGRAFÍA POSCUÁNTICA')
 for j,(a,b,c) in enumerate(rows):
  y=260+j*260;cs.box(d,(60,y,1020,y+235),a);place_formula(im,b,(90,y+67,990,y+139));assert cs.wrapped(d,(90,y+157),c,900,26,cs.MUTED)<y+238
 assert cs.wrapped(d,(77,1070),end,935,32,cs.TEAL,True)<1260
 return im
def checks():
 # Scalar noisy illustration, modular relationship, independent SHA256 Merkle example.
 assert (5*3+1)%17==16
 rng=np.random.default_rng(6401);q=3329
 for _ in range(500):
  A=rng.integers(0,q,(3,3));s=rng.integers(-2,3,3);e=rng.integers(-2,3,3);t=(A@s+e)%q
  assert np.array_equal((t-A@s)%q,e%q)
 H=lambda v:hashlib.sha256(v).digest()
 L=[H(bytes([i])) for i in range(4)]
 n=[H(L[0]+L[1]),H(L[2]+L[3])];r=H(n[0]+n[1])
 assert H(H(L[0]+L[1])+n[1])==r
 assert H(H(H(b'changed')+L[1])+n[1])!=r
 return dict(toy_lwe=16,module_identity_cases=500,merkle_root=r.hex(),merkle_modified_rejected=True,note='Ejemplos algebraicos y SHA256, no implementación FIPS')
def main(out):
 out.mkdir(parents=True,exist_ok=True);records=[]
 for ep,(topic,rows) in D.items():
  story=[]
  for i,row in enumerate(rows,1):
   p=out/f'{ep}_v1.1_{i:02}.png';frame(ep,i).save(p,optimize=True)
   assert content_pixel_change(art(row[4],.4),art(row[4],1),ep)
   records.append(dict(id=ep,scene=i,title=row[0],file=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size))
   story.append(dict(scene=i,title=row[0],definition=row[1],formula=row[2],application=row[3],voiceover=row[5]))
  (out/f'{ep}_storyboard.json').write_text(json.dumps(dict(episode=ep,version='v1.1',status='PENDING_APPROVAL',target_seconds=80,scenes=story),ensure_ascii=False,indent=2)+'\n')
  (out/f'{ep}_guion.md').write_text('# '+topic+'\n\n'+'\n\n'.join(f'## Escena {i}: {r[0]}\n\n{r[5]}' for i,r in enumerate(rows,1))+'\n')
 for i,s in enumerate(CS,1):
  p=cs.export(card(i),'CS025',i,out);records.append(dict(id='CS025',scene=i,title=s[0],file=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size))
 (out/'manifest.json').write_text(json.dumps(dict(version='v1.1',state='pendiente_aprobacion',frames=records,numerical_QA=checks()),ensure_ascii=False,indent=2)+'\n')
 print(checks())
if __name__=='__main__':main(Path(sys.argv[1]))
