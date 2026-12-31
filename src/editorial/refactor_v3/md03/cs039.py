"""Static 1080×1350 plates, original drawings from transcribed lesson models."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import math,json
from md03_models import *
BASE=Path(__file__).parent;OUT=BASE/'CS039';OUT.mkdir(exist_ok=True)
BG='#071A28';TEAL='#35E4DE';AMBER='#FFC66D';WHITE='#F5F8FA';MUTED='#9CB8C6';GRID='#315568';PANEL='#102B3B';ROSE='#F687BE';GREEN='#9DEB75';LAV='#AC9BFF'
PAL={1:TEAL,2:AMBER,3:ROSE,4:GREEN}
def f(sz,b=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',sz)
def tx(d,s,x,y,size=36,col=WHITE,b=False,anchor='la',maxw=None):
 font=f(size,b)
 while maxw and d.textlength(s,font=font)>maxw and size>12:size-=1;font=f(size,b)
 d.text((x,y),s,font=font,fill=col,anchor=anchor)
def base(n,a,b):
 im=Image.new('RGB',(1080,1350),BG);d=ImageDraw.Draw(im)
 tx(d,'INTELLECTA',60,42,26,MUTED,True);tx(d,'MATEMÁTICA DISCRETA • CS039',1020,42,25,MUTED,anchor='ra')
 tx(d,a,60,104,58,WHITE,True,maxw=960);tx(d,b,60,181,33,TEAL,maxw=960)
 d.line((60,233,1020,233),fill=GRID,width=3);d.line((60,1286,1020,1286),fill=GRID,width=2)
 tx(d,'PLANARIDAD Y COLORACIÓN',60,1305,25,MUTED,True);tx(d,f'{n}/7',1020,1305,25,MUTED,True,anchor='ra')
 return im,d
def card(d,box,fill=PANEL,outline=GRID):
 d.rounded_rectangle(box,radius=18,fill=fill,outline=outline,width=2)
def tr(v):
 return str(v).translate(str.maketrans('12345','₁₂₃₄₅')) if str(v)[0] in 'uvw' and len(str(v))>1 else str(v)
def graph(d,V,E,P,center,scale,rad=21,colors=None,highlight=None,curves=None):
 def cv(a):return (center[0]+a[0]*scale,center[1]-a[1]*scale)
 H={frozenset(e) for e in (highlight or [])};C=curves or {}
 for a,b in E:
  color=TEAL if frozenset([a,b]) in H else GRID
  key=frozenset([a,b]);points=[P[a],*C[key],P[b]] if key in C else [P[a],P[b]]
  d.line([cv(q) for q in points],fill=color,width=7 if color==TEAL else 4,joint='curve')
 for v in V:
  x,y=cv(P[v]);color=PAL[(colors or {})[v]] if v in (colors or {}) else None
  d.ellipse((x-rad,y-rad,x+rad,y+rad),fill=color or BG,outline=color or MUTED,width=3)
  tx(d,tr(v),x,y,rad+2,BG if color else WHITE,True,anchor='mm',maxw=rad*1.75)
def circ(V,r=2.4):
 return {a:(math.sin(2*math.pi*i/len(V))*r,math.cos(2*math.pi*i/len(V))*r) for i,a in enumerate(V)}
def rows(d,lines,x,y,size=32,dy=52,col=WHITE,w=950):
 for i,s in enumerate(lines):tx(d,s,x,y+i*dy,size,col,maxw=w)
def save(im,n):im.save(OUT/f'CS039_{n:02}.png',optimize=True)
K33P={a:(-2.3,2.1-2.1*i) for i,a in enumerate(K33V[:3])}|{a:(2.3,2.1-2.1*i) for i,a in enumerate(K33V[3:])}
# Page 1
im,d=base(1,'Planaridad','Mismo grafo ≠ mismo dibujo.')
card(d,(60,262,525,711));card(d,(555,262,1020,711))
tx(d,'K₄ con cruce',292,282,36,ROSE,True,anchor='ma')
tx(d,'K₄ sin cruces',788,282,36,TEAL,True,anchor='ma')
graph(d,K4V,K4E,K4S,(292,527),62,18)
d.ellipse((278,469,306,497),outline=ROSE,width=4)
curve={frozenset(['2','4']):[(2.5,4.25),(-3.45,4.25),(-3.45,-1.35)]}
graph(d,K4V,K4E,K4S,(788,560),50,18,highlight=[('2','4')],curves=curve)
tx(d,'n=4; m=6 en ambos',540,733,40,TEAL,True,anchor='ma')
rows(d,['Planar: existe dibujo sin cruces salvo extremos comunes.',
        'Un dibujo con cruces no prueba no planaridad.',
        'El tetraedro en ℝ³ ilustra K₄; no demuestra planaridad en ℝ².'],60,792,32,48)
card(d,(60,958,525,1237));card(d,(555,958,1020,1237))
graph(d,K5V,K5E,circ(K5V,2.1),(292,1063),36,14)
graph(d,K33V,K33E,K33P,(788,1063),35,15,colors={v:1 if v.startswith('v') else 2 for v in K33V})
tx(d,'K₅ no planar',292,1169,35,ROSE,True,anchor='ma');tx(d,'K₃,₃ no planar',788,1169,35,ROSE,True,anchor='ma')
save(im,1)
# Page 2
im,d=base(2,'Fórmula de Euler','Grafo plano conexo: n − m + f = 2.')
center=(540,556);scale=81
def qxy(v):x,y=QP[v];return(center[0]+x*scale,center[1]-y*scale)
colors=['#164B53','#614A2B','#5D3B54','#514671','#39503C']
for i,F in enumerate(QF[:5],1):
 pts=[qxy(v) for v in F];d.polygon(pts,fill=colors[i-1])
 x=sum(a for a,b in pts)/4;y=sum(b for a,b in pts)/4
 tx(d,'R'+str(i).translate(str.maketrans('12345','₁₂₃₄₅')),x,y,38,WHITE,True,anchor='mm')
graph(d,QV,QE,QP,center,scale,19)
tx(d,'R₆: cara exterior',540,830,38,AMBER,True,anchor='ma')
tx(d,'Q₃: 8 − 12 + 6 = 2',540,895,50,TEAL,True,anchor='ma')
rows(d,['Incluye la cara exterior. En K₄: 4 − 6 + 4 = 2.',
        'Simple, conexo, planar, n≥3: 3f ≤ 2m.',
        'Por Euler: m ≤ 3n − 6. K₅: 10 > 9.',
        'Sin triángulos: 4f ≤ 2m ⇒ m ≤ 2n − 4.',
        'K₃,₃: 9 > 8. Las cotas son necesarias, no suficientes.'],65,973,32,52)
save(im,2)
# Page 3
im,d=base(3,'Kuratowski','La subdivisión no elimina la obstrucción.')
tx(d,'Subdivisión elemental',60,266,43,WHITE,True)
d.line((145,384,410,384),fill=GRID,width=8)
for x,label in [(145,'v₁'),(410,'v₂')]:
 d.ellipse((x-29,355,x+29,413),fill=BG,outline=MUTED,width=4);tx(d,label,x,384,32,WHITE,True,anchor='mm')
tx(d,'→',540,384,60,TEAL,True,anchor='mm')
d.line((650,384,940,384),fill=TEAL,width=8)
for x,label in [(650,'v₁'),(795,'w₁'),(940,'v₂')]:
 d.ellipse((x-29,355,x+29,413),fill=BG,outline=TEAL,width=4);tx(d,label,x,384,32,WHITE,True,anchor='mm')
tx(d,'w₁ es nuevo: grado 2.',540,448,33,MUTED,anchor='ma')
V=K33V+['w1'];E=[e for e in K33E if e!=('v1','u1')]+[('v1','w1'),('w1','u1')]
P=dict(K33P,w1=(0,2.1))
graph(d,V,E,P,(540,735),77,24,colors={v:1 if v.startswith('v') else 2 for v in K33V},highlight=[('v1','w1'),('w1','u1')])
tx(d,'Subdivisión de K₃,₃: v₁–w₁–u₁',540,933,39,TEAL,True,anchor='ma',maxw=960)
rows(d,['G finito simple es no planar si y solo si contiene',
        'un SUBGRAFO que es una subdivisión de K₅ o K₃,₃.',
        'Subdividir: reemplazar una arista por un camino.',
        'No es lo mismo que un menor (contracciones).'],60,1012,33,60)
save(im,3)
# Page 4
im,d=base(4,'Número cromático','χ(G) = mínimo número de colores propios.')
card(d,(60,260,525,693));card(d,(555,260,1020,693))
tx(d,'C₅: conflicto con 2',292,283,34,ROSE,True,anchor='ma')
tx(d,'C₅: solución con 3',788,283,34,TEAL,True,anchor='ma')
cp=circ(CV,2.1)
graph(d,CV,CE,cp,(292,467),61,23,colors=dict(zip(CV,[1,2,1,2,1])),highlight=[('1','5')])
graph(d,CV,CE,cp,(788,467),61,23,colors=dict(zip(CV,[1,2,1,2,3])))
tx(d,'5 y 1: mismo color',292,624,30,ROSE,anchor='ma')
tx(d,'χ(C₅)=3',788,624,37,TEAL,True,anchor='ma')
graph(d,G1V,G1E,G1P,(298,938),48,19,colors=G1COL,highlight=list(combinations('aceg',2)))
rows(d,['G₁ contiene K₄','en {a,c,e,g}.','χ(G₁) ≥ 4.','La asignación usa 4.','Por tanto χ(G₁)=4.'],584,769,35,61,WHITE,420)
rows(d,['Coloración propia: c(u)≠c(v) si uv∈E.','K₄ necesita 4. Bipartito con aristas: χ=2; sin aristas, χ=1 si no vacío.'],60,1184,30,43)
save(im,4)
# Page 5
im,d=base(5,'Ejemplo G₂','Un triángulo no garantiza que 3 colores alcancen.')
graph(d,G2V,G2E,G2P,(540,543),82,28,colors=G2COL4,highlight=[('d','e'),('d','f'),('e','f'),('a','j')])
tx(d,'χ(G₂) = 4',540,849,51,TEAL,True,anchor='ma')
rows(d,['1. d,e,f forman K₃: los tres colores son distintos.',
        '2. g es vecino de e y f: queda con el color de d.',
        '3. b/c y h/i deben usar los otros dos colores.',
        '4. a y j quedan forzados al color de d, pero aj∈E.',
        '5. Un cuarto color en j valida toda la asignación.'],60,934,34,61)
save(im,5)
# Page 6
im,d=base(6,'Cuatro colores','Mapa continental: las 13 regiones del ejemplo.')
geo=json.loads((BASE/'south_america_class_regions.json').read_text())['regions']
def mp(lon,lat):return (540+10.4*(lon+60),575-8.5*(lat+21))
for k,ring in geo.items():
 d.polygon([mp(x,y) for x,y,*_ in ring],fill=PAL[MAPCOL[k]],outline=BG,width=3)
tx(d,'4 colores; 25 fronteras del modelo',540,889,38,TEAL,True,anchor='ma')
# Legend relates regions as in the same class coloring partition.
legend=[('VE, GF, PE, AR',TEAL),('CO, SR, BO, UY',AMBER),('BR, CL',ROSE),('EC, GY, PY',GREEN)]
for i,(s,col) in enumerate(legend):
 x=80+(i%2)*504;y=947+(i//2)*52
 d.rounded_rectangle((x,y,x+36,y+36),radius=6,fill=col)
 tx(d,s,x+50,y+1,32,WHITE,maxw=435)
rows(d,['Frontera común = arista; un contacto puntual no cuenta.',
        'Todo grafo finito simple planar admite χ(G) ≤ 4.',
        'No exige usar cuatro. K₇ no planar tiene χ(K₇)=7.'],60,1074,31,58)
tx(d,'Mapa simplificado: Natural Earth (dominio público), no cartografía oficial.',540,1254,23,MUTED,anchor='ma',maxw=970)
save(im,6)
# Page 7: class p14 compact reference, preserving conditions.
im,d=base(7,'Reglas de coloración','Fórmulas de referencia con sus hipótesis.')
cards=[('Completo','χ(Kₙ)=n','Cada par de vértices es adyacente.'),
       ('Bipartito','χ(G)=2 si tiene aristas','Si no tiene aristas: χ=1 cuando no es vacío.'),
       ('Ciclo Cₙ','χ=2 (n par); χ=3 (n impar)','n≥3. Un ciclo impar no es bipartito.'),
       ('Rueda Wₙ','χ=3 (n par); χ=4 (n impar)','n≥3 vértices del aro; además, un centro.'),
       ('No conexo','χ(G)=maxᵢ χ(Gᵢ)','Gᵢ son las componentes conexas.')]
for i,(heading,formula,note) in enumerate(cards):
 y=260+200*i;card(d,(60,y,1020,y+178))
 tx(d,heading,92,y+12,34,MUTED,True,maxw=890)
 tx(d,formula,92,y+58,46,TEAL,True,maxw=890)
 tx(d,note,92,y+123,31,WHITE,maxw=890)
save(im,7)
print("CS039: siete PNG 1080×1350")
