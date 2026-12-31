from PIL import Image,ImageDraw,ImageFont
from graphs import *
from collections import Counter
from math import *
from pathlib import Path
BG='#071A28';CY='#36E4DD';A='#FFC66D';WH='#F1FAFF';MU='#9CBBCB';R='#FF7A90';OUT=Path(__file__).parent.parent/'cs037';OUT.mkdir(exist_ok=True)
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(size,b=False):return ImageFont.truetype(B if b else F,size)
def page(n,title,sub):
 im=Image.new('RGB',(1080,1350),BG);d=ImageDraw.Draw(im)
 d.text((62,52),'INTELLECTA  /  MATEMÁTICA DISCRETA',font=ft(24,1),fill=MU)
 d.line((62,108,1018,108),fill=CY,width=4)
 d.text((62,142),title,font=ft(54,1),fill=CY)
 d.text((62,217),sub,font=ft(29),fill=WH)
 d.line((62,1267,1018,1267),fill=CY,width=2)
 d.text((62,1290),'CS037  •  FUNDAMENTOS DE GRAFOS',font=ft(23,1),fill=MU);d.text((945,1290),f'{n}/6',font=ft(23,1),fill=MU)
 return im,d
def txt(d,x,y,s,size=31,color=WH,b=False):d.text((x,y),s,font=ft(size,b),fill=color)
def diagram(d,pos,edges,rect,prefix='v',hot=None,colors=None,directed=False):
 x,y,w,h=rect; xs=[p[0] for p in pos.values()];ys=[p[1] for p in pos.values()];s=min(w/(max(xs)-min(xs)),h/(max(ys)-min(ys)));cx=(min(xs)+max(xs))/2;cy=(min(ys)+max(ys))/2
 P={k:(x+w/2+(a-cx)*s,y+h/2-(b-cy)*s) for k,(a,b) in pos.items()}
 seen=Counter();hot=hot or [];colors=colors or {}
 for a,b in edges:
  p,q=P[a],P[b];last=p;key=tuple(sorted((a,b)));n=seen[key];seen[key]+=1;m=sum(tuple(sorted(e))==key for e in edges);c=A if key in hot else MU;lw=7 if key in hot else 4
  if a==b:
   d.ellipse((p[0],p[1]-31,p[0]+62,p[1]+31) if pos is multi else (p[0]-31,p[1]-62,p[0]+31,p[1]),outline=c,width=4)
   if directed:d.polygon([(p[0]+11,p[1]-6),(p[0]+28,p[1]-10),(p[0]+17,p[1]-29)],fill=c)
  elif m>1 or (pos is walk and key in [(1,5),(4,6)]) or (pos is multi and key==(5,7)):
   vx,vy=q[0]-p[0],q[1]-p[1];length=hypot(vx,vy);off=((n-(m-1)/2)*45*(1 if a<=b else -1)) if m>1 else (185 if key==(1,5) else 140 if pos is multi else -170);mid=((p[0]+q[0])/2-off*vy/length,(p[1]+q[1])/2+off*vx/length)
   pts=[((1-t)**2*p[0]+2*t*(1-t)*mid[0]+t*t*q[0],(1-t)**2*p[1]+2*t*(1-t)*mid[1]+t*t*q[1]) for t in [i/30 for i in range(31)]]
   d.line(pts,fill=c,width=lw);last=pts[-4]
  else:d.line((p,q),fill=c,width=lw)
  if directed and a!=b:
   vx,vy=q[0]-last[0],q[1]-last[1];l=hypot(vx,vy);ux,uy=vx/l,vy/l;end=(q[0]-14*ux,q[1]-14*uy);base=(end[0]-18*ux,end[1]-18*uy);d.polygon([end,(base[0]-uy*9,base[1]+ux*9),(base[0]+uy*9,base[1]-ux*9)],fill=c)
 for k,(a,b) in P.items():
  d.ellipse((a-11,b-11,a+11,b+11),fill=colors.get(k,CY))
  d.text((a,b-32),prefix+str(k),font=ft(22),fill=WH,anchor='ms',stroke_width=2,stroke_fill=BG)
def save(im,n):im.save(OUT/f'CS037_{n:02}.png')
im,d=page(1,'Vértices y aristas','G = (V, E) · modelo de relaciones')
diagram(d,simple,SE,(120,306,820,410),hot=[tuple(sorted(e)) for e in SE if 1 in e],colors={1:A})
txt(d,62,770,'Grafo simple: |V| = 10, |E| = 13',32,A,1)
txt(d,62,827,'Sin lazos ni aristas paralelas.',31)
txt(d,62,885,'gr(v1) = 5; gr(v10) = 0 (aislado).',31)
txt(d,62,959,'Σ gr(v) = 2|E| = 26',43,CY,1)
txt(d,62,1032,'Cada arista aporta dos incidencias.',31)
txt(d,62,1112,'En multigrafos, un lazo cuenta dos veces.',28,MU)
save(im,1)
im,d=page(2,'Tipos de grafos','Paralelas, lazos y orientación')
diagram(d,multi,ME,(94,320,420,290),'u',hot=[(4,4)])
diagram(d,direct,DE,(570,320,415,290),directed=True)
txt(d,62,658,'Multigrafo',35,A,1);txt(d,560,658,'Digrafo',35,A,1)
txt(d,62,714,'|V|=7, |E|=12',31);txt(d,560,714,'|V|=6, |E|=9',31)
txt(d,62,767,'gr(u4)=5',31);txt(d,560,767,'gs(v1)=2, ge(v1)=0',27)
txt(d,62,820,'Lazo: 2 incidencias.',27);txt(d,560,820,'Arcos orientados.',27)
txt(d,62,918,'Σ gs(v) = Σ ge(v) = |E|',41,CY,1)
txt(d,62,998,'gs: grado de salida; ge: grado de entrada.',30)
txt(d,62,1060,'Conexo: existe un camino entre cada par.',30)
txt(d,62,1115,'Digrafo fuerte: caminos dirigidos en ambos sentidos.',26)
txt(d,62,1165,'Débil: conexo al olvidar las orientaciones.',28)
save(im,2)
im,d=page(3,'Familias de grafos','Regulares, completos y bipartitos')
cp=complete
import itertools
diagram(d,cp,list(itertools.combinations(cp,2)),(100,310,360,345))
bip=bipart
diagram(d,bip,list(itertools.product(range(1,5),range(5,8))),(600,310,330,345),colors={i:A for i in range(5,8)})
txt(d,62,700,'K5: completo',35,CY,1);txt(d,560,700,'K4,3: bipartito completo',29,CY,1)
txt(d,62,756,'5 vértices, 10 aristas',28);txt(d,560,756,'7 vértices, 12 aristas',28)
txt(d,62,818,'Kn: n(n−1)/2 aristas',28);txt(d,560,818,'Km,n: mn aristas',28)
txt(d,62,913,'Regular: todos los grados iguales.',35,A,1)
txt(d,62,974,'Kn es (n−1)-regular.',32)
txt(d,62,1030,'Ciclo Cn: cada vértice tiene grado 2 (n ≥ 3).',28)
txt(d,62,1100,'En Km,n, grados de un lado = n; del otro = m.',28)
save(im,3)
im,d=page(4,'Caminos y distancia','Terminología de clase: camino admite repeticiones')
diagram(d,walk,WE,(145,315,790,345),hot=[(1,5),(4,5),(3,4)])
txt(d,62,720,'d(v1,v3)=3 · v1 → v5 → v4 → v3',35,A,1)
txt(d,62,792,'Recorrido: no repite aristas.',32)
txt(d,62,848,'Camino simple: no repite vértices.',32)
txt(d,62,904,'Circuito: recorrido cerrado.',32)
txt(d,62,960,'Ciclo: camino simple cerrado.',32)
txt(d,62,1033,'C2 repite {v7,v8}; no es recorrido.',29,MU)
txt(d,62,1085,'C3 repite v5, no aristas: recorrido,',29,MU)
txt(d,62,1128,'pero no camino simple.',29,MU)
save(im,4)
im,d=page(5,'Euler','¿Se puede recorrer cada arista exactamente una vez?')
diagram(d,euler,EE,(92,319,425,325),hot=[tuple(sorted(e)) for e in EE],colors={3:A,5:A})
diagram(d,bad,BE,(574,319,410,325),colors={k:R for k in [1,2,3,4]})
txt(d,62,696,'2 impares: sí',34,A,1);txt(d,560,696,'4 impares: no',34,R,1)
txt(d,62,751,'v5 → v1 → v2 → v3',27);txt(d,62,792,'→ v4 → v1 → v3',27)
txt(d,560,751,'Ni camino ni circuito.',27)
txt(d,62,904,'Para un grafo no dirigido:',34,CY,1)
txt(d,62,963,'• 0 impares: circuito euleriano.',32)
txt(d,62,1019,'• 2 impares: camino abierto euleriano.',32)
txt(d,62,1075,'• Los vértices no aislados deben',32)
txt(d,91,1120,'formar una única componente conexa.',32)
txt(d,62,1186,'Digrafo: circuito si conexo débil y gs = ge.',26,MU)
save(im,5)
im,d=page(6,'Hamilton','Visitar cada vértice una vez; cerrar en un ciclo')
diagram(d,ham,HE,(180,310,720,545),prefix='',hot=[tuple(sorted(e)) for e in zip(HC,HC[1:])])
txt(d,62,895,'Dodecaedro: 20 vértices, ciclo de 20 aristas.',30,A,1)
txt(d,62,950,'Euler: todas las aristas. Hamilton: todos los vértices.',26)
txt(d,62,1000,'Necesaria para un ciclo: conexo y δ(G) ≥ 2.',29)
txt(d,62,1054,'Dirac: si δ(G) ≥ n/2, existe ciclo hamiltoniano.',29,CY,1)
txt(d,62,1103,'Grafo simple, n ≥ 3. Suficiente, no necesaria.',27)
txt(d,62,1158,'Dodecaedro: δ=3 < 10 y sí tiene ciclo.',30,MU)
save(im,6)
