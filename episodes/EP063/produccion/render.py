"""EP063 v1.0 — preproducción original, aprobable; no síntesis ni publicación."""
from pathlib import Path
import sys, math, hashlib, json
import numpy as np
from PIL import Image,ImageDraw,ImageChops
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT))
from src.produccion.revision_didactica import compose,font,place_formula,BG,PANEL,GRID,WHITE,MUTED,CYAN,AMBER
from scripts.preproduccion_cuantica import txt,mid,box,arr,cards
EP='EP063'; TOPIC='CUÁNTICA Y CRIPTOGRAFÍA'
ROWS=[
 ('¿Una computadora cuántica rompe toda la criptografía?','No. Su impacto depende del problema matemático y del algoritmo utilizado.',r'\mathrm{Shor}\ne\mathrm{Grover}','Shor afecta claves públicas clásicas; Grover acelera búsquedas sin estructura.','Dos algoritmos cuánticos cambian el panorama criptográfico. Shor amenaza sistemas de clave pública clásicos. Grover, en cambio, acelera la búsqueda exhaustiva de claves. No son equivalentes.'),
 ('Shor y la factorización','RSA usa un módulo N, producto de dos primos. Shor factoriza en tiempo polinómico en bits.',r'N=pq','Ejemplo didáctico: N=35. Sus factores son 5 y 7; no es una clave real.','La seguridad de RSA depende de problemas asociados a factorizar enteros grandes. Multiplicar cinco por siete es fácil. Recuperar los factores de un módulo enorme es difícil clásicamente. Shor hace la factorización en tiempo polinómico.'),
 ('Shor: periodicidad e interferencia','La factorización se puede reducir a buscar períodos de funciones modulares.',r'f(x)=2^x\ \mathrm{mod}\ 7','Período r=3. La transformada de Fourier cuántica ayuda a estimar períodos.','La clave conceptual de Shor es hallar períodos de funciones modulares. La transformada de Fourier cuántica permite que la interferencia revele información sobre ese período.'),
 ('¿Y Diffie–Hellman y ECC?','La otra familia vulnerable se basa en el logaritmo discreto en grupos, incluidas curvas elípticas.',r'y=g^a\ \mathrm{mod}\ p','En curvas: Q=aG. Shor comprometería DH, ECDH y ECDSA.','En Diffie Hellman, obtener la potencia modular es fácil, pero recuperar el exponente secreto es difícil. En curvas elípticas ocurre algo similar con la multiplicación escalar. Shor también resuelve estos logaritmos discretos.'),
 ('Grover: búsqueda cuadrática','Para una clave de k bits, Grover reduce las consultas ideales a la raíz del espacio de claves.',r'O(2^k)\ \longrightarrow\ O(2^{k/2})','Son consultas ideales. No equivalen a tiempo real de ataque.','Grover acelera la búsqueda no estructurada de una clave. Si hay dos elevado a k posibilidades, necesita del orden de dos elevado a k sobre dos consultas cuánticas. Es una mejora cuadrática, no la solución polinómica de Shor.'),
 ('Algoritmo no equivale a máquina','Atacar claves reales exige qubits lógicos fiables, corrección de errores y circuitos largos.',r'\mathrm{Coste}\ne\mathrm{Consultas}','Qubits físicos, puertas y tiempo dependen del circuito, hardware y tamaño de clave.','Pero un algoritmo teórico no implica una ruptura inmediata. Atacar tamaños reales de clave requiere una computadora cuántica suficientemente grande y tolerante a fallos, capaz de ejecutar circuitos muy costosos.'),
 ('La respuesta: criptografía poscuántica','Nuevos mecanismos de clave pública diseñados para resistir ataques cuánticos conocidos.',r'\mathrm{RSA,\ DH,\ ECC}\longrightarrow\mathrm{PQC}','Próximo ciclo: ML-KEM, ML-DSA y SLH-DSA.','Por eso ya existen estándares poscuánticos. ML KEM establece claves; ML DSA y SLH DSA generan firmas. Se ejecutan en computadoras convencionales. El próximo ciclo explica cómo funcionan y por qué son diferentes.')
]
def art(i,u=1):
 im=Image.new('RGB',(1080,1920),BG);d=ImageDraw.Draw(im)
 if i==1:
  cards(im,d,[('CLAVE PÚBLICA',r'\mathrm{RSA,\ DH,\ ECC}'),('SHOR',r'\mathrm{Factorizaci\acute{o}n,\ log\ discreto}'),('GROVER: CLAVE SIMÉTRICA',r'\mathrm{AES:}\ O(2^{k/2})')],u)
 elif i==2:
  box(d,(130,575,890,830),CYAN);mid(d,610,'PRODUCTO PÚBLICO',34,CYAN,True);place_formula(im,r'35=5\times7',(175,680,845,790))
  arr(d,(510,855),(510,925),AMBER)
  for x,v in [(155,'5'),(565,'7')]:
   box(d,(x,965,x+330,1150),AMBER if u<1 else GRID);place_formula(im,v,(x+25,1000,x+305,1110))
  mid(d,1230,'Primos pequeños: ejemplo de estudio',32,MUTED,True)
  mid(d,1300,'RSA real usa módulos muy grandes',30,MUTED)
 elif i==3:
  place_formula(im,r'f(x)=2^x\ \mathrm{mod}\ 7',(130,545,890,635))
  xs=list(range(7));ys=[pow(2,x,7) for x in xs];d.line((150,1130,900,1130),fill=MUTED,width=3);d.line((150,660,150,1130),fill=MUTED,width=3)
  for j,v in enumerate(ys):
   x=175+j*110;y=1130-v*95
   d.line((x,1130,x,y),fill=GRID,width=3);d.ellipse((x-12,y-12,x+12,y+12),fill=CYAN if j<3 else AMBER);txt(d,(x,y-58),str(v),35,WHITE,True,'mt');txt(d,(x,1150),str(j),32,MUTED,False,'mt')
  mid(d,1260,'r = 3: el patrón se repite',35,WHITE,True)
  if u<1:d.rounded_rectangle((150,685,430,1150),12,outline=AMBER,width=4)
 elif i==4:
  cards(im,d,[('GRUPO MULTIPLICATIVO',r'y=g^a\ \mathrm{mod}\ p'),('CURVA ELÍPTICA',r'Q=aG'),('PROBLEMA INVERSO',r'\mathrm{Recuperar}\ a')],u)
 elif i==5:
  mid(d,550,'Exponente de consultas ideales',35,CYAN,True)
  for j,(label,k) in enumerate([('AES-128',128),('AES-256',256)]):
   y=640+j*365
   mid(d,y,label,36,WHITE,True)
   for z,(lab,val,col) in enumerate([('Clásico',k,MUTED),('Grover',k//2,CYAN)]):
    yy=y+65+110*z;txt(d,(135,yy+12),lab,29,col,True)
    w=round(510*val/256);d.rounded_rectangle((310,yy,310+max(12,int(w*u)),yy+64),8,fill=col)
    place_formula(im,rf'2^{{{val}}}',(int(320+w),yy+6,int(425+w),yy+58))
  mid(d,1390,'Escala lineal del exponente, no del tiempo',25,MUTED)
 elif i==6:
  cards(im,d,[('QUBITS LÓGICOS FIABLES',r'\mathrm{Correcci\acute{o}n\ de\ errores}'),('CIRCUITO CUÁNTICO',r'\mathrm{Puertas\ +\ profundidad}'),('COSTO FÍSICO',r'\mathrm{Qubits\ +\ tiempo}')],u)
 elif i==7:
  cards(im,d,[('FIPS 203: ML-KEM',r'\mathrm{Establecimiento\ de\ claves}'),('FIPS 204: ML-DSA',r'\mathrm{Firmas\ de\ ret\acute{i}culas}'),('FIPS 205: SLH-DSA',r'\mathrm{Firmas\ basadas\ en\ hash}')],u)
 return im
def frame(i,u=1):
 a,b,c,d,_=ROWS[i-1]
 return compose(art(i,u),TOPIC,dict(title=a,definition=b,formula=c,application=d),i,len(ROWS),EP,u)
def checks():
 assert 5*7==35 and all(35%i for i in (2,3,4))
 assert [pow(2,x,7) for x in range(6)]==[1,2,4,1,2,4] and pow(2,3,7)==1 and all(pow(2,x,7)!=1 for x in (1,2))
 assert 2**128==(2**64)**2 and 2**256==(2**128)**2
 return {'toy_product':35,'toy_prime_factors':[5,7],'Grover_ideal_query_exponents':[64,128],'classical_exponents':[128,256],'notes':'Oracle query counts, not wall-clock or demonstrated key recovery. Shor polynomial in bit length; no claim of classical impossibility.'}
def main(out=None):
 out=Path(out or ROOT/"build/EP063/preproduccion");out.mkdir(parents=True,exist_ok=True); imgs=[]; records=[]
 for i, row in enumerate(ROWS,1):
  im=frame(i);p=out/f'{EP}_v1.0_{i:02}.png';im.save(p,optimize=True);imgs.append(im)
  records.append(dict(id=EP,scene=i,title=row[0],file=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size))
  assert ImageChops.difference(frame(i,.4),im).crop((60,489,960,1370)).getbbox() or i==2
 (out/'manifest.json').write_text(json.dumps(dict(version='v1.0',state='pendiente_aprobacion',frames=records,QA=checks()),ensure_ascii=False,indent=2)+'\n')
 (out/'storyboard.json').write_text(json.dumps(dict(episode=EP,version='v1.0',status='PENDING_APPROVAL',target_seconds=80,scenes=[dict(scene=i,title=r[0],definition=r[1],formula=r[2],application=r[3],voiceover=r[4]) for i,r in enumerate(ROWS,1)]),ensure_ascii=False,indent=2)+'\n')
 (out/'guion.md').write_text('# CUÁNTICA Y CRIPTOGRAFÍA\n\n'+'\n\n'.join(f'## Escena {i}: {r[0]}\n\n{r[4]}' for i,r in enumerate(ROWS,1))+'\n')
 imgs[0].save(out/'EP063_fotogramas_v1.0.pdf',save_all=True,append_images=imgs[1:],resolution=144)
 contact=Image.new('RGB',(810,1440))
 for j,im in enumerate(imgs):contact.paste(im.resize((270,480)),((j%3)*270,(j//3)*480))
 contact.save(out/'contacto.png')
 print(checks())
if __name__=='__main__':main(sys.argv[1] if len(sys.argv)>1 else None)
