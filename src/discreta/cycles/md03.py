from src.graphs import *
from itertools import combinations
V=list('ABCD');K=list(combinations(V,2))
triangle={'A':np.array([0,2.55,0]),'B':np.array([-2.6,-1.85,0]),'C':np.array([2.6,-1.85,0]),'D':np.array([0,-.25,0])}
sq={'A':np.array([-2.1,2.1,0]),'B':np.array([-2.1,-2.1,0]),'C':np.array([2.1,-2.1,0]),'D':np.array([2.1,2.1,0])}
def redraw(s):
    t=ValueTracker(0)
    def draw():
        q=t.get_value();p={v:(1-q)*sq[v]+q*triangle[v] for v in V};a,b,*_=graph_shapes(V,K,p);return VGroup(a,b)
    g=always_redraw(draw);s.add(g);s.play(t.animate.set_value(1),run_time=2.6,rate_func=smooth);s.play(FadeIn(label('K₄: mismas aristas, dibujo sin cruces',0,-3.4,26,AMBER)),run_time=.3);s.wait(.4)
def tetra(s):
    xyz=np.array([[1,1,1],[-1,-1,1],[-1,1,-1],[1,-1,-1]],float);r=ValueTracker(0)
    def obj():
        a=r.get_value();c=.55
        R=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]])
        S=np.array([[1,0,0],[0,np.cos(c),-np.sin(c)],[0,np.sin(c),np.cos(c)]])
        q=xyz@R.T@S.T;pp={v:np.r_[1.50*q[i,:2],0]for i,v in enumerate(V)}
        ed,n,*_=graph_shapes(V,K,pp);return VGroup(ed,n)
    s.add(always_redraw(obj));s.play(r.animate.set_value(2.2),run_time=2.5,rate_func=linear)
    s.play(FadeIn(label('Modelo en R³. La planaridad exige dibujo en R².',0,-3.45,24,AMBER)),run_time=.4);s.wait(.3)
def k5(s):
    v=list('ABCDE');show_graph(s,v,list(combinations(v,2)),caption='K₅: n=5, m=10 > 3·5−6=9')
def k33(s,sub=False):
    v=list('ABCXYZ');p={v:np.array([-2.5,2.2-2.2*i,0])for i,v in enumerate('ABC')};p.update({v:np.array([2.5,2.2-2.2*i,0])for i,v in enumerate('XYZ')})
    ed=[(a,b)for a in 'ABC' for b in 'XYZ']
    if sub:
        ed.remove(('A','X'));v.append('W');ed.extend([('A','W'),('W','X')]);p['W']=np.array([0,2.2,0])
    show_graph(s,v,ed,positions=p,colors={v:CYAN if v in 'ABC'else AMBER for v in v},highlight_nodes=['W']if sub else [],caption='A–W–X subdivide A–X'if sub else 'K₃,₃: 9 > 2·6−4=8')
def faces(s):
    a,b,*_=graph_shapes(V,K,triangle)
    patches=VGroup(*[Polygon(triangle[u],triangle[v],triangle['D'],fill_color=color,fill_opacity=.23,stroke_width=0) for (u,v),color in zip([('A','B'),('B','C'),('C','A')],[CYAN,AMBER,ROSE])])
    s.play(Create(a),FadeIn(b),run_time=.75)
    for i,(pa,uv) in enumerate(zip(patches,[('A','B'),('B','C'),('C','A')]),1):
        lab=label(f'f{i}',*np.mean([triangle[x] for x in (*uv,'D')],axis=0)[:2],size=23,c=WHITE)
        s.play(FadeIn(pa),FadeIn(lab),run_time=.5)
    s.play(FadeIn(label('f4: región exterior',0,-3.35,25,AMBER)),run_time=.35);s.wait(.4)
def colors(s,mode):
    if mode=='K4': v=V;e=K;p=triangle;cl=[CYAN,AMBER,ROSE,'#92a7ff'];result='K₄ necesita 4 colores'
    else:v=list('ABCDE');e=[(v[i],v[(i+1)%5])for i in range(5)];p=pos_circle(v);cl=[CYAN,AMBER,CYAN,AMBER,ROSE];result='C₅ necesita 3 colores'
    a,b,n,lines,_=graph_shapes(v,e,p,vertex_radius=.25)
    s.play(Create(a),FadeIn(b),run_time=.75)
    for v0,c in zip(v,cl):s.play(n[v0].animate.set_fill(c,opacity=.55).set_stroke(c,width=4),run_time=.45)
    s.play(FadeIn(label(result,0,-3.35,27,AMBER)),run_time=.35);s.wait(.35)
def mapdual(s):
    v=list('ABCD');p={'A':np.array([-1.2,1.2,0]),'B':np.array([1.2,1.2,0]),'C':np.array([1.2,-1.2,0]),'D':np.array([-1.2,-1.2,0])}
    regions=VGroup(*[Square(side_length=2.4,stroke_width=2,stroke_color=WHITE,fill_color=CYAN if i%2==0 else AMBER,fill_opacity=.28).move_to(p[x])for i,x in enumerate(v)])
    s.play(LaggedStart(*[DrawBorderThenFill(x)for x in regions],lag_ratio=.2),run_time=1.2)
    a,b,*_=graph_shapes(v,[('A','B'),('B','C'),('C','D'),('D','A')],p,vertex_radius=.24)
    s.play(FadeIn(b),Create(a),run_time=.9)
    s.play(FadeOut(regions),run_time=.55);s.play(FadeIn(label('C₄: no hay diagonales por contacto puntual',0,-3.35,26,AMBER)),run_time=.35);s.wait(.4)
def cover(ep):
    if ep=='EP108':
        v=list('ABCDE');ed=[(v[i],v[(i+1)%5])for i in range(5)];a,b,*_=graph_shapes(v,ed,colors={x:[CYAN,AMBER,CYAN,AMBER,ROSE][i] for i,x in enumerate(v)})
    else:a,b,*_=graph_shapes(V,K,sq)
    return VGroup(a,b,label(EPISODES[ep]['question'],0,-3.45,29,AMBER))
EPISODES={
'EP106':{'title':'Grafos planares','hook':'¿Un cruce de líneas demuestra que un grafo no es plano?','question':'¿Cómo sabemos si existe un dibujo sin cruces?','rehook':'K₄ parece imposible hasta que movemos un vértice.','scenes':[
('El cruce no es la prueba','K₄ tiene un dibujo con dos diagonales cruzadas.','Planar ⇔ existe dibujo sin cruces','Mover vértices cambia el dibujo,\nno la estructura del grafo.',redraw),
('K₄ en el espacio','Tetraedro: 4 vértices y 6 aristas.','K₄: n=4; m=6','Un modelo R³ puede ayudar a visualizar,\npero planaridad se comprueba en el plano.',tetra),
('El caso imposible: K₅','Cinco vértices conectados todos con todos.','m≤3n−6 (simple, n≥3)','K₅ tiene 10 aristas y el máximo planar\nes 9. Por tanto no es planar.',k5),
('El otro obstrucción: K₃,₃','Tres vértices unidos a otros tres.','m≤2n−4 (bipartito planar, n≥3)','Para n=6, se permiten hasta 8.\nK₃,₃ tiene 9: no es planar.',lambda s:k33(s)),
('No confundir dibujo y estructura','La existencia del dibujo sin cruces es lo esencial.','K₄ planar; K₅ y K₃,₃ no','Un dibujo espacial no prueba planaridad.\nTeoremas y cotas son los criterios rigurosos.',redraw)
]},
'EP107':{'title':'Euler y Kuratowski','hook':'¿Podés detectar la imposibilidad sin dibujar todos los casos?','question':'¿Qué herramientas prueban que un grafo no es planar?','rehook':'Los obstáculos sobreviven incluso si insertamos vértices en sus aristas.','scenes':[
('Contá las caras','Un dibujo plano conexo de K₄.','n−m+f=2','Incluimos la región exterior.\n4−6+4=2.',faces),
('De caras a aristas','G simple, conexo, planar, n≥3.','3f≤2m ⇒ m≤3n−6','Cada cara limita al menos 3 incidencias;\ncada arista tiene dos lados.',faces),
('Si además es bipartito','No hay triángulos; caras de longitud al menos 4.','4f≤2m ⇒ m≤2n−4','Aplicable a K₃,₃, simple conexo.\nPara n≥3 la cota es necesaria, no suficiente.',lambda s:k33(s)),
('La subdivisión conserva el obstáculo','Insertamos W en la arista A–X de K₃,₃.','A–X → A–W–X','Subdividir una arista no elimina\nel obstáculo topológico.',lambda s:k33(s,True)),
('Teorema de Kuratowski','G finito simple: buscar una subdivisión.','No planar ⇔ contiene subdiv. de K₅ o K₃,₃','Debe contenerla como subgrafo.\nNo confundir subdivisión con menor.',lambda s:k33(s,True))
]},
'EP108':{'title':'Número cromático y cuatro colores','hook':'¿Cuántos colores necesitamos para evitar conflictos entre vecinos?','question':'¿Qué mide χ(G) y cuándo alcanzan cuatro colores?','rehook':'Un ciclo impar ya obliga a sumar un color.','scenes':[
('Colorear sin conflictos','Cada par de vecinos debe tener colores distintos.','c(u)≠c(v) si uv∈E','Coloración propia de vértices,\nno de aristas.',lambda s:colors(s,'C5')),
('Dos colores no bastan en C₅','Al alternar, el último choca con el primero.','χ(C₅)=3','El ciclo impar no es bipartito.\nCon un tercer color queda válido.',lambda s:colors(s,'C5')),
('Completo K₄','Cada vértice es vecino de los otros tres.','χ(K₄)=4','Se necesitan al menos cuatro;\nla asignación mostrada los utiliza.',lambda s:colors(s,'K4')),
('El teorema de los cuatro colores','Todo grafo planar simple admite coloración ≤4.','χ(G)≤4 si G es planar','Es un teorema: no se demuestra\nsolo mostrando ejemplos.',lambda s:colors(s,'K4')),
('Del mapa a su grafo de adyacencia','Regiones internas: exterior excluido.','Conflictos → aristas','Contactos solo en un punto no cuentan\ncomo frontera compartida en el problema clásico.',mapdual)
]}}
EPISODES['EP106']['scenes'][3]=('La otra obstrucción: K₃,₃',*EPISODES['EP106']['scenes'][3][1:])
CHEAT={'id':'CS039','title':'Planaridad y coloración','plates':[
{'title':'Dibujos planos y planaridad','frame':'EP106_01_C.png','rows':[('Planar','Existe una representación en el plano sin cruces entre aristas salvo extremos comunes.'),('No basta un dibujo','Puede haber dibujos de un mismo grafo con cruces y sin cruces.'),('K₄','Planar: embebido como triángulo con un nodo interior; n=4, m=6.'),('Obstáculos clásicos','K₅ y K₃,₃ no son planares. Un modelo 3D no prueba planaridad.')]},
{'title':'Fórmula de Euler y cotas','frame':'EP107_01_C.png','rows':[('Euler','Grafo plano conexo: n−m+f=2, incluyendo la cara exterior.'),('Cota general','Simple conexo planar con n≥3: m≤3n−6.'),('Bipartitos','Simple conexo bipartito planar n≥3: m≤2n−4.'),('Pruebas','K₅: 10>9; K₃,₃: 9>8. Satisfacer cotas no garantiza planaridad.')]},
{'title':'Kuratowski','frame':'EP107_04_C.png','rows':[('Subdivisión','Reemplazar arista uv por un camino u–w–v con nuevos vértices internos.'),('Teorema','G simple finito es no planar ssi contiene un subgrafo que es subdivisión de K₅ o K₃,₃.'),('Visualización','Insertar W en A–X no elimina la obstrucción.'),('Distinción','Un menor es otra noción (contracción); Kuratowski se formula con subdivisiones.')]},
{'title':'Número cromático','frame':'EP108_03_C.png','rows':[('Coloración propia','Vértices adyacentes reciben colores diferentes.'),('χ(G)','Mínimo número de colores para una coloración propia.'),('Ejemplos','C₅: χ=3. K₄: χ=4. Bipartito con arista: χ=2 (si no hay aristas, χ=1 para no vacío).'),('Cuatro colores','Grafo planar simple admite ≤4 colores; no afirma que todos requieran 4.')]},
]}
