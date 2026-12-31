"""Original static 1080×1350 cheat sheets. Exact class graph; no source PDF excerpts."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math
BASE=Path(__file__).parent
OUT=BASE/'CS040'
OUT.mkdir(exist_ok=True)
BG='#071A28'; TEAL='#35E4DE'; AMBER='#FFC66D'; WHITE='#F5F8FA'; MUTED='#9CB8C6'; GRID='#315568'; PANEL='#102B3B'
P={1:(-.1,-3.18),2:(-2.72,-1.75),3:(2.65,-2.3),4:(2.65,1.28),5:(-2.67,.9),6:(-2.65,3.84),7:(.93,3.8)}
W={(1,3):30,(1,2):13,(2,5):10,(2,4):50,(3,5):5,(3,4):9,(4,5):45,(4,7):11,(5,7):27,(5,6):41,(6,7):32}
OFF={(1,3):(.38,-.45),(1,2):(-.38,-.43),(2,5):(-.52,0),(2,4):(-1.04,-.65),
     (3,5):(.97,-.52),(3,4):(.52,0),(4,5):(.18,.48),(4,7):(.52,.18),(5,7):(-.14,.4),
     (5,6):(-.52,0),(6,7):(0,.47)}
ROUTE=[1,2,5,3,4,7]
SHORT=[1,3,4,7]
V=list(range(1,8))
def vn(v):return 'v'+str(v).translate(str.maketrans('1234567','₁₂₃₄₅₆₇'))
def f(size,bold=False):
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf',size=size)
def txt(d,s,x,y,size=36,color=WHITE,bold=False,anchor='la',max_width=None):
    font=f(size,bold)
    while max_width and d.textlength(s,font=font)>max_width and size>12:
        size-=1;font=f(size,bold)
    d.text((x,y),s,font=font,fill=color,anchor=anchor)
    return d.textbbox((x,y),s,font=font,anchor=anchor)
def card(d,box,fill=PANEL,outline=GRID,r=20):
    d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=2)
def base(n,title,subtitle):
    im=Image.new('RGB',(1080,1350),BG);d=ImageDraw.Draw(im)
    txt(d,'INTELLECTA',60,44,26,MUTED,True)
    txt(d,'MATEMÁTICA DISCRETA  •  CS040',1020,44,25,MUTED,anchor='ra')
    txt(d,title,60,105,58,WHITE,True,max_width=955)
    txt(d,subtitle,60,181,33,TEAL,max_width=955)
    d.line((60,233,1020,233),fill=GRID,width=3)
    d.line((60,1286,1020,1286),fill=GRID,width=2)
    txt(d,'DIJKSTRA Y RUTAS MÍNIMAS',60,1305,25,MUTED,True)
    txt(d,f'{n}/4',1020,1305,25,MUTED,True,anchor='ra')
    return im,d
def graph(d,center=(540,560),scale=80,highlight=None,short=False):
    def p(v): x,y=P[v];return (center[0]+x*scale*1.27,center[1]-y*scale)
    H={frozenset([a,b]) for a,b in zip(highlight or [],(highlight or [])[1:])}
    S={frozenset([a,b]) for a,b in zip(SHORT,SHORT[1:])} if short else set()
    for a,b in W:
        color=TEAL if frozenset([a,b]) in H else AMBER if frozenset([a,b]) in S else GRID
        wid=9 if color!=GRID else 4
        d.line([p(a),p(b)],fill=color,width=wid)
    for (a,b),w in W.items():
        x1,y1=p(a);x2,y2=p(b);ox,oy=OFF[a,b];x=(x1+x2)/2+ox*scale*1.27;y=(y1+y2)/2-oy*scale
        d.rounded_rectangle((x-31,y-23,x+31,y+23),radius=9,fill=BG,outline=GRID,width=2)
        txt(d,str(w),x,y,32,WHITE,True,anchor='mm')
    for v in V:
        x,y=p(v);r=28
        colored=v in (highlight or [])
        d.ellipse((x-r,y-r,x+r,y+r),fill=PANEL if colored else BG,outline=TEAL if colored else MUTED,width=5 if colored else 3)
        txt(d,vn(v),x,y,33,WHITE,True,anchor='mm')
def save(im,n):
    im.save(OUT/f'CS040_{n:02d}.png',optimize=True)
def multiline(d,lines,x,y,size=31,color=WHITE,dy=46,maxw=950,bold=False):
    for i,line in enumerate(lines):
        txt(d,line,x,y+dy*i,size,color,bold,max_width=maxw)
# 01 weighted graph
im,d=base(1,'Grafos ponderados','Menos aristas no significa menor costo.')
graph(d,(540,565),68,ROUTE,True)
# Both routes share final edges; explicit legend.
txt(d,'Las dos rutas comparten v₃–v₄ y v₄–v₇.',540,842,28,MUTED,anchor='ma')
card(d,(65,890,519,1003));card(d,(561,890,1015,1003))
txt(d,'3 aristas · 50',292,907,38,AMBER,True,anchor='ma')
txt(d,'30 + 9 + 11',292,958,31,AMBER,anchor='ma')
txt(d,'5 aristas · 48',788,907,38,TEAL,True,anchor='ma')
txt(d,'13 + 10 + 5 + 9 + 11',788,958,30,TEAL,anchor='ma')
multiline(d,['Peso: w(e) es el costo de una arista.','Peso del camino: W(C) = Σ w(e), e ∈ C.','Distancia: d(v₁,v₇) = min W(C) = 48.','Dijkstra requiere pesos no negativos.'],74,1030,32,WHITE,50)
save(im,1)
# 02 algorithm
im,d=base(2,'Algoritmo de Dijkstra','L: etiqueta; P: predecesor; S: fijados.')
steps=[
('01','Inicializar','L(v₁)=0; otras L=∞; P=nulo; S=∅.'),
('02','Seleccionar','Fijar u de menor L entre vértices fuera de S.'),
('03','Relajar aristas','Para cada v∉S adyacente a u, calcular L(u)+W(u,v).'),
('04','Actualizar si mejora','L(v) ← min{L(v), L(u)+W(u,v)}; P(v)←u si baja L.'),
('05','Terminar','Al fijar v₇, su L ya es definitiva.')]
for i,(k,heading,body) in enumerate(steps):
  y=268+i*132;card(d,(60,y,1020,y+113));txt(d,k,90,y+21,31,TEAL,True)
  txt(d,heading,151,y+15,37,WHITE,True,max_width=832)
  txt(d,body,151,y+64,31,MUTED,max_width=835)
# small actual local relaxation diagram
txt(d,'Detalle del grafo: v₅ → v₃',60,940,36,WHITE,True)
d.line((212,1050,851,1050),fill=TEAL,width=9)
for (x,v,lab) in [(212,5,'L=23'),(851,3,'L=28')]:
   d.ellipse((x-38,1012,x+38,1088),fill=BG,outline=TEAL,width=5)
   txt(d,vn(v),x,1050,37,WHITE,True,anchor='mm')
   txt(d,lab,x,1093,30,TEAL,True,anchor='ma')
txt(d,'W=5',540,1002,31,TEAL,True,anchor='ma')
txt(d,'23 + 5 = 28 < 30',540,1128,45,TEAL,True,anchor='ma')
txt(d,'L(v₃)=28; P(v₃)=v₅.  Si empata, no cambia P.',540,1197,31,MUTED,anchor='ma',max_width=970)
save(im,2)
# 03 trace
im,d=base(3,'Traza del ejemplo','Cada celda: L(v) / P(v). Un guion indica nulo.')
# table with before+six rows exact.
rows=[
('Inicio',['0/—','∞/—','∞/—','∞/—','∞/—','∞/—','∞/—']),
('v₁',['0/—','13/v₁','30/v₁','∞/—','∞/—','∞/—','∞/—']),
('v₂',['0/—','13/v₁','30/v₁','63/v₂','23/v₂','∞/—','∞/—']),
('v₅',['0/—','13/v₁','28/v₅','63/v₂','23/v₂','64/v₅','50/v₅']),
('v₃',['0/—','13/v₁','28/v₅','37/v₃','23/v₂','64/v₅','50/v₅']),
('v₄',['0/—','13/v₁','28/v₅','37/v₃','23/v₂','64/v₅','48/v₄']),
('v₇',['0/—','13/v₁','28/v₅','37/v₃','23/v₂','64/v₅','48/v₄'])]
xs=[130]+[259+i*109 for i in range(7)]
txt(d,'Fijar',xs[0],267,30,MUTED,True,anchor='ma')
for i,v in enumerate(V):txt(d,vn(v),xs[i+1],267,30,WHITE,True,anchor='ma')
fixed=set()
for i,(row,vals) in enumerate(rows):
    y=325+i*64
    if i%2==0:card(d,(60,y-4,1020,y+53),fill='#0E2635',outline='#0E2635',r=10)
    if row!='Inicio':
        u=[1,2,5,3,4,7][i-1];fixed.add(u)
    txt(d,row,xs[0],y+25,29,TEAL if row!='Inicio' else MUTED,True,anchor='mm')
    for j,val in enumerate(vals):
        col=TEAL if j+1 in fixed else MUTED
        txt(d,val,xs[j+1],y+25,29,col,anchor='mm')
txt(d,'Relajaciones verificadas · 11 en total',60,803,36,WHITE,True,max_width=950)
multiline(d,['v₁: L₂=13, L₃=30.     v₂: L₄=63, L₅=23.',
            'v₅: L₃=28, L₆=64, L₇=50.',
            '23 + 45 = 68 ≥ 63: L₄ y P₄ no cambian.',
            'v₃: L₄=37.     v₄: L₇=48.',
            'v₇: 48 + 32 = 80 ≥ 64; L₆ no cambia.'],60,858,33,WHITE,54,955)
card(d,(60,1142,1020,1256));txt(d,'Orden: v₁, v₂, v₅, v₃, v₄, v₇',540,1162,36,TEAL,True,anchor='ma',max_width=920)
txt(d,'L(v₇)=48 definitiva; L(v₆)=64 todavía provisional.',540,1215,30,MUTED,anchor='ma',max_width=920)
save(im,3)
# 04 reconstruction
im,d=base(4,'Recuperar la ruta','Seguir P desde destino y luego invertir.')
graph(d,(540,555),65,ROUTE)
txt(d,'P hacia atrás: v₇ → v₄ → v₃ → v₅ → v₂ → v₁',540,819,34,MUTED,anchor='ma',max_width=950)
card(d,(60,879,1020,1008));txt(d,'v₁ → v₂ → v₅ → v₃ → v₄ → v₇',540,895,41,TEAL,True,anchor='ma',max_width=934)
txt(d,'13 + 10 + 5 + 9 + 11 = 48',540,952,39,TEAL,anchor='ma')
multiline(d,['Empates: puede existir más de una ruta óptima.',
            'Búsqueda completa: L(v)=∞ indica inalcanzable.',
            'Árbol de caminos mínimos ≠ recubridor mínimo.',
            'Al completar Dijkstra: SPT pesa 89; MST pesa 80.'],68,1030,32,WHITE,53,951)
save(im,4)
print('4 PNG 1080×1350')
