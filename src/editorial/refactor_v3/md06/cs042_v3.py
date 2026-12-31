"""Four redesigned static CS042 plates retaining the approved example."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import numpy as np
from network_data import *
WID,HEI=1080,1350
BG="#071A28";CY="#35E4DE";AM="#FFC66D";WH="#F5F8FA";SOFT="#ADCAD6";GRID="#355567";PK="#FF82B3";PANEL="#0D2737";DARK="#163444"
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf";BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OUT=Path("CS042");OUT.mkdir(exist_ok=True)
P={k:np.array(v,float) for k,v in {"A":(-3.48,.82),"B":(-.95,3.64),"C":(-.95,-1.82),"D":(2.56,3.64),"E":(3.12,-1.82)}.items()}
LP={("A","B"):(-2.42,2.55),("A","C"):(-2.60,-.54),("B","C"):(-1.35,.85),("B","D"):(.86,4.12),("C","D"):(.42,.08),("C","E"):(1.15,-2.20),("D","E"):(3.28,.9),("B","E"):(.14,2.12)}
def F(sz,b=False):return ImageFont.truetype(BOLD if b else FONT,sz)
def tx(d,x,y,s,sz=32,col=WH,b=False,limit=940):
 f=F(sz,b)
 while d.textlength(s,font=f)>limit and sz>20:
  sz-=1;f=F(sz,b)
 assert d.textlength(s,font=f)<=limit and x>=0 and x+d.textlength(s,font=f)<=WID and y>=0 and y+sz*1.4<HEI,(s,x,y,sz)
 d.text((x,y),s,font=f,fill=col);return y+int(sz*1.24)
def multi(d,x,y,s,sz=31,col=WH,b=False,width=925,spacing=6):
 f=F(sz,b)
 for para in s.split("\n"):
  line=""
  for word in para.split(" "):
   attempt=(line+" "+word).strip()
   if line and d.textlength(attempt,font=f)>width:y=tx(d,x,y,line,sz,col,b,width)+spacing;line=word
   else:line=attempt
  y=tx(d,x,y,line,sz,col,b,width)+spacing
 return y
def panel(d,b):d.rounded_rectangle(b,radius=22,fill=PANEL,outline=GRID,width=2)
def title(title,sub,n):
 im=Image.new("RGB",(WID,HEI),BG);d=ImageDraw.Draw(im);d.ellipse((53,55,73,75),fill=CY)
 tx(d,87,45,"INTELLECTA  /  CS042",27,CY,True);tx(d,757,45,"GRAFOS PONDERADOS",23,SOFT,True,265)
 tx(d,58,98,title,56,WH,True,964);tx(d,60,178,sub,29,SOFT,False,955)
 d.line((60,229,1020,229),fill=GRID,width=3);d.line((60,1280,1020,1280),fill=GRID,width=3)
 tx(d,60,1293,"CONOCIMIENTO EN MOVIMIENTO",20,CY,True);tx(d,921,1292,f"{n:02d}/04",25,WH,True,99)
 return im,d

def graph(d,rect,selected=(),cut_edges=(),reject=(),nodes=None,edges=E,muted=False):
 x0,y0,x1,y1=rect;s=min((x1-x0)/8.2,(y1-y0)/7.0);c=np.array([(x0+x1)/2,(y0+y1)/2])+np.array([0,s*.85])
 def p(q):return tuple(c+[s*q[0],-s*q[1]])
 for e in edges:
  col=AM if e in selected else CY if e in cut_edges else PK if e in reject else GRID
  if muted and e not in selected and e not in reject:col="#233B47"
  d.line((p(P[e[0]]),p(P[e[1]])),fill=col,width=7 if e in selected or e in reject else 5 if e in cut_edges else 3)
 for e in edges:
  col=AM if e in selected else CY if e in cut_edges else PK if e in reject else SOFT
  px,py=p(LP[e]);rr=max(11,min(16,int(s*.25)))
  d.rounded_rectangle((px-rr,py-rr,px+rr,py+rr),radius=5,fill=BG,outline=col,width=2)
  d.text((px,py),str(W[e]),fill=col,font=F(max(18,rr+6),True),anchor="mm")
 for v in V:
  px,py=p(P[v]);r=max(13,min(20,int(s*.34)));col=SOFT if nodes is None else nodes.get(v,SOFT)
  d.ellipse((px-r,py-r,px+r,py+r),fill=DARK,outline=col,width=3)
  d.text((px,py),v,fill=WH,font=F(max(20,r+5),True),anchor="mm")
def save(im,n):im.save(OUT/f"CS042_{n:02d}_v3.png")

# Plate 1: objective, both graph representations, recubridor and disconnected caveat.
im,d=title("Árbol recubridor mínimo","01 • Conectar todo al menor costo",1)
panel(d,(60,253,1020,690));tx(d,83,273,"GRAFO PONDERADO",27,CY,True,450);tx(d,562,273,"MST: PESO 11",27,AM,True,450)
graph(d,(73,316,519,654));graph(d,(554,316,1007,654),MST,nodes={v:AM for v in V},muted=True)
tx(d,87,649,"5 vértices, 8 aristas",24,SOFT,True,440);tx(d,570,649,"1+2+3+5 = 11",27,AM,True,425)
panel(d,(60,708,1020,950));tx(d,84,725,"RECUBRIDOR",25,CY,True)
multi(d,84,770,"Contiene todos los vértices, es conexo y no tiene ciclos. Si hay n vértices, usa n−1 aristas.",32,WH,True,width=922)
tx(d,84,887,"MST: minimiza la suma global de los pesos.",31,AM,True,920)
panel(d,(60,968,1020,1251));tx(d,84,985,"OJO: NO ES CAMINO MÍNIMO",25,CY,True)
multi(d,84,1030,"En el MST A–C–B cuesta 5; en G, AB directo cuesta 4. Si G no es conexo, obtenemos un bosque mínimo por componentes.",31,WH,width=922)
save(im,1)

# Plate 2: Prim, crossing edges and all states (root A, course variant)
im,d=title("Algoritmo de Prim","02 • Una componente crece a través de su corte",2)
panel(d,(60,253,1020,681));tx(d,84,274,"INICIO S={A}",26,CY,True)
graph(d,(72,317,548,641),cut_edges=cut({"A"}),nodes={"A":AM})
tx(d,562,322,"CANDIDATAS",24,CY,True,420)
tx(d,562,368,"AC : 3    AB : 4",36,WH,True,425)
multi(d,562,435,"AC cruza el corte y es menor. DE : 1 no cruza.",29,SOFT,width=420)
multi(d,562,541,"Incorporar C y su arista.",29,AM,True,width=420)
panel(d,(60,699,1020,1034));tx(d,84,716,"EJECUCIÓN DESDE A",25,CY,True)
for i,(s,e,plus,tot) in enumerate([("{A,C}","AC",3,3),("{A,B,C}","BC",2,5),("{A,B,C,D}","BD",5,10),("{A,B,C,D,E}","DE",1,11)]):
 y=764+i*58
 tx(d,84,y,s,30,WH,True,410);tx(d,547,y,f"{e} : +{plus}",30,CY,True,230);tx(d,832,y,f"W={tot}",30,AM,True,150)
panel(d,(60,1052,1020,1251));tx(d,84,1068,"REGLA DEL CORTE",25,CY,True)
multi(d,84,1108,"Elegir raíz; agregar arista mínima que cruza (S,V∖S), no suma de rutas. Repetir hasta cubrir G. También se puede iniciar por DE:1 y obtener el mismo peso 11.",29,WH,width=922)
save(im,2)

# Plate 3: Kruskal, partial components and rejected cycle
im,d=title("Algoritmo de Kruskal","03 • Ordenar y unir componentes distintas",3)
panel(d,(60,253,1020,693));tx(d,84,271,"RECHAZAR AB:4",26,PK,True)
graph(d,(76,316,559,660),selected=[("D","E"),("B","C"),("A","C")],reject=[("A","B")],nodes={**{v:CY for v in "ABC"},**{v:AM for v in "DE"}})
multi(d,578,323,"A y B ya están unidos a través de C.",30,WH,True,width=410)
tx(d,578,444,"find(A)=find(B)",31,PK,True,410)
multi(d,578,508,"Agregar AB cerraría un ciclo.",30,SOFT,width=390)
panel(d,(60,711,1020,1016));tx(d,84,729,"ORDEN NO DECRECIENTE",25,CY,True)
tx(d,84,775,"DE1  BC2  AC3  AB4  BD5  CD6  CE7  BE8",32,WH,True,930)
tx(d,84,836,"Aceptar: DE1, BC2, AC3",31,AM,True,920)
tx(d,84,895,"Rechazar AB4; aceptar BD5.",31,PK,True,920)
tx(d,84,954,"4 aristas • W = 11",34,AM,True,920)
panel(d,(60,1034,1020,1251));tx(d,84,1052,"REGLA UNION-FIND",25,CY,True)
multi(d,84,1095,"Iniciar componentes aisladas. Aceptar una arista si sus extremos están en componentes distintas, unirlas. Terminar con n−1 aristas si G es conexo.",30,WH,width=920)
save(im,3)

# Plate 4: comparative method, cut property and weight assumptions.
im,d=title("Prim vs. Kruskal","04 • Distintas estrategias, mismo objetivo",4)
panel(d,(60,252,523,794));panel(d,(557,252,1020,794))
tx(d,84,271,"PRIM",29,CY,True);tx(d,581,271,"KRUSKAL",29,AM,True)
graph(d,(80,318,505,627),selected=[("A","C"),("B","C")],cut_edges=cut({"A","B","C"}),nodes={v:CY for v in "ABC"})
graph(d,(575,318,999,627),selected=[("A","C"),("B","C"),("D","E")],nodes={**{v:CY for v in "ABC"},**{v:AM for v in "DE"}})
multi(d,83,650,"Crece una componente por un corte seguro.",29,WH,True,width=412)
multi(d,580,650,"Une varias componentes por orden global.",29,WH,True,width=412)
panel(d,(60,812,1020,1029));tx(d,84,830,"JUSTIFICACIÓN",25,CY,True)
multi(d,84,875,"Propiedad del corte: una arista mínima que cruza un corte compatible con las ya elegidas es segura; preserva algún MST posible.",30,WH,width=918)
panel(d,(60,1047,1020,1251));tx(d,84,1064,"EMPATES Y PESOS",25,AM,True)
multi(d,84,1108,"No requieren pesos positivos. Admiten ceros, negativos y empates. Pueden generar MST distintos con el mismo peso mínimo.",30,WH,width=918)
save(im,4)
