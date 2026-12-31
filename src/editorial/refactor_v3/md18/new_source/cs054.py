from PIL import Image,ImageDraw,ImageFont
from model import *
from pathlib import Path
import math
BG='#071A28';CY='#36E4DD';A='#FFC66D';WH='#F1FAFF';MU='#9CBBCB';R='#FF7A90';G='#88E8AD'
OUT=Path(__file__).parent.parent/'cs054';OUT.mkdir(exist_ok=True)
FNT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(s,b=False):return ImageFont.truetype(B if b else FNT,s)
def tx(d,x,y,s,size=30,c=WH,b=False):
 if x==62 and d.textlength(s,font=ft(size,b))>956:raise ValueError(s)
 d.text((x,y),s,font=ft(size,b),fill=c)
def page(n,title,sub):
 im=Image.new('RGB',(1080,1350),BG);d=ImageDraw.Draw(im);tx(d,62,52,'INTELLECTA  /  MATEMÁTICA DISCRETA',24,MU,True);d.line((62,108,1018,108),fill=CY,width=4)
 tx(d,62,142,title,54,CY,True);tx(d,62,218,sub,29,WH);d.line((62,1267,1018,1267),fill=CY,width=2);tx(d,62,1290,'CS054  •  AUTÓMATAS FINITOS',23,MU,True);tx(d,945,1290,f'{n}/7',23,MU,True);return im,d
def save(im,n):im.save(OUT/f'CS054_{n:02}.png')
def rows(d,lines,y=310):
 for s,size,c,b in lines:tx(d,62,y,s,size,c,b);y+=size+25
def graph(d,T,start,final,y=510,output=None,mealy=False,nfa=False):
 import numpy as np
 xs=np.linspace(250,830,len(T));p={q:np.array([x,y])for q,x in zip(T,xs)}
 r=57;groups={}
 for q in T:
  for sym,t in T[q].items():
   for a in (t if nfa else [t]):groups.setdefault((q,a),[]).append(sym)
 def curve(p1,p2,p3,p4):
  return [(1-t)**3*p1+3*(1-t)**2*t*p2+3*(1-t)*t*t*p3+t**3*p4 for t in np.linspace(0,1,60)]
 def arr(path,col=MU):
  d.line([tuple(z)for z in path],fill=col,width=5,joint='curve');v=path[-1]-path[max(0,len(path)-4)];u=v/np.linalg.norm(v);per=np.array([-u[1],u[0]]);end=path[-1];tail=end-20*u;d.polygon([tuple(end),tuple(tail+9*per),tuple(tail-9*per)],fill=col)
 for (q,a),syms in groups.items():
  P=p[q];Q=p[a]
  if q==a:
   path=curve(P+[-36,44],P+[-128,176],P+[128,176],P+[36,44]);l=path[len(path)//2]+[0,26]
  else:
   u=(Q-P)/np.linalg.norm(Q-P);per=np.array([u[1],-u[0]])
   bend=90 if(a,q)in groups else 0
   w=u+.50*per if bend else u;z=-u+.50*per if bend else-u
   st=P+r*w/np.linalg.norm(w);en=Q+r*z/np.linalg.norm(z);path=curve(st,st+(en-st)*.33+per*bend,en-(en-st)*.33+per*bend,en);l=path[len(path)//2]+per*25
  arr(path);lab=','.join(s+'/'+str(output[a])if mealy else s for s in syms);d.text(tuple(l),lab,font=ft(31,True),fill=A,anchor='mm',stroke_width=3,stroke_fill=BG)
 for q,pp in p.items():
  x,y1=pp;d.ellipse((x-r,y1-r,x+r,y1+r),outline=CY,width=5,fill=BG)
  if q in final:d.ellipse((x-r+10,y1-r+10,x+r-10,y1+r-10),outline=CY,width=3)
  if output is not None and not mealy:
   d.text((x,y1-20),fmt(q),font=ft(33,True),fill=WH,anchor='mm');d.line((x-43,y1,x+43,y1),fill=MU,width=2);d.text((x,y1+25),str(output[q]),font=ft(30,True),fill=A,anchor='mm')
  else:d.text((x,y1),fmt(q),font=ft(35,True),fill=WH,anchor='mm')
 pp=p[start];arr([pp+[-150,0],pp+[-r-22,0],pp+[-r,0]],G)
 d.text(tuple(pp+[-124,-28]),'inicio',font=ft(22),fill=G,anchor='mm')
def table(d,head,data,y=380,step=86):
 xs=np.linspace(160,920,len(head)) if False else [130+i*820/(len(head)-1)for i in range(len(head))]
 for x,v in zip(xs,head):d.text((x,y),str(v),font=ft(28,True),fill=A,anchor='mm')
 d.line((62,y+32,1018,y+32),fill=MU,width=2)
 for i,r in enumerate(data):
  yy=y+(i+1)*step
  for x,v in zip(xs,r):d.text((x,yy),str(v),font=ft(32),fill=CY,anchor='mm')
  d.line((62,yy+step/2,1018,yy+step/2),fill='#264655',width=1)
im,d=page(1,'AFD','Autómata finito determinista y paridad')
rows(d,[('M=(Q,Σ,δ,q₀,F); δ:Q×Σ→Q',39,CY,True),('Transición total y unívoca; F contiene estados finales.',28,MU,False)])
graph(d,P,'P',{'P'},y=610)
rows(d,[('P: cantidad par; I: cantidad impar de unos.',31,WH,True),('101: P→I→I→P ⇒ acepta.',36,CY,True),('1011: P→I→I→P→I ⇒ rechaza.',36,A,True),('ε: acepta porque P es inicial y final.',31,WH,False),('Aceptar si δ*(q₀,w)∈F tras consumir toda w.',29,MU,False)],850)
save(im,1)
im,d=page(2,'AFD: contiene 01','Ejemplo exacto de clase, alfabeto binario')
graph(d,CON,'q0',{'q2'},y=465)
table(d,['Estado','0','1'],[('→q₀','q₁','q₀'),('q₁','q₁','q₂'),('q₂ final','q₂','q₂')],y=720,step=77)
rows(d,[('111101 → q₂: acepta. 111110 → q₁: rechaza.',31,CY,True),('L={w01v : w,v∈{0,1}*}',37,A,True),('q₂ es absorbente; ya encontró la subcadena 01.',29,MU,False)],1070)
save(im,2)
im,d=page(3,'AFN: sufijo BA','Ejemplo exacto de clase; alfabeto {A,B}')
graph(d,NBA,'q0',{'q2'},y=470,nfa=True)
rows(d,[('δ(q₀,B)={q₀,q₁}; δ(q₁,B)=∅',37,CY,True),('La rama sin destino termina.',31,MU,False),('ABBA: {q₀}→{q₀}→{q₀,q₁}',31,WH,True),('→{q₀,q₁}→{q₀,q₂} ⇒ acepta.',31,A,True),('BBABAB termina en {q₀,q₁}: rechaza.',32,WH,True),('L={wBA : w∈{A,B}*}',37,CY,True),('Visitar q₂ antes del fin no garantiza aceptación.',28,MU,False)],720)
save(im,3)
im,d=page(4,'AFN: sufijo 01','Ejemplo binario equivalente por renombrado B→0, A→1')
graph(d,N01,'q0',{'q2'},y=465,nfa=True)
rows(d,[('δ:Q×Σ→P(Q), sin ε en estos ejemplos.',37,CY,True),('P(Q) es el conjunto de partes de Q.',29,MU,False),('1001: termina en {q₀,q₂} ⇒ acepta.',34,A,True),('1000: termina en {q₀,q₁} ⇒ rechaza.',34,WH,True),('Aceptar si S final∩F≠∅: basta un camino.',34,CY,True),('L={w01 : w∈{0,1}*}',36,A,True),('El conjunto vacío significa ninguna rama activa.',28,MU,False)],720)
save(im,4)
im,d=page(5,'AFN → AFD','Construcción por subconjuntos sin transiciones ε')
rows(d,[('Estado inicial: {q₀}; finales: S∩F≠∅.',35,CY,True),('δD(S,a) = unión de δ(q,a), para q∈S.',32,WH,True)])
table(d,['S','0','1'],[('{q₀}','{q₀,q₁}','{q₀}'),('{q₀,q₁}','{q₀,q₁}','{q₀,q₂}'),('{q₀,q₂}*','{q₀,q₁}','{q₀}')],y=595,step=102)
rows(d,[('Tres subconjuntos alcanzables de hasta 2³=8.',34,CY,True),('* indica estado final del AFD equivalente.',31,WH,False),('Si hay transiciones ε: usar cierre-ε.',30,A,True),('Ambos reconocen los lenguajes regulares.',33,MU,False)],1035)
save(im,5)
im,d=page(6,'Mealy y Moore','Ejemplo exacto: complemento bit a bit')
graph(d,INV,'q0',set(),y=430,output=INVOUT,mealy=True)
tx(d,62,330,'Mealy: λ(q,x)',35,CY,True)
tx(d,62,630,'Entrada 0010111 → salida 1101000',34,A,True)
graph(d,INV,'q0',set(),y=900,output=INVOUT)
tx(d,62,780,'Moore: λ(q)',35,CY,True)
tx(d,62,1090,'Entrada 0010111 → salida 01101000',34,A,True)
tx(d,62,1152,'Moore incluye aquí el valor inicial 0.',29,MU,False)
save(im,6)
im,d=page(7,'Salidas y paridad','La salida no es necesariamente aceptación')
rows(d,[('δ:Q×Σ→Q · Γ alfabeto de salida',39,CY,True),('Mealy: λ:Q×Σ→Γ',38,A,True),('Moore: λ:Q→Γ',38,CY,True),('Ejemplo adicional: paridad de unos.',32,WH,True)])
graph(d,P,'P',set(),y=770,output=POUT)
rows(d,[('Entrada 1011 · estados P,I,I,P,I',32,WH,True),('Mealy: 1101 · Moore: 01101',38,A,True),('Contando salida inicial, Moore añade un 0.',29,MU,False),('El retardo físico depende de la implementación.',29,MU,False)],1000)
save(im,7)
