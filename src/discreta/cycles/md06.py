from src.graphs import *
import networkx as nx,itertools
V=list('ABCDE');E=[('A','B'),('A','C'),('B','C'),('B','D'),('C','D'),('C','E'),('D','E'),('B','E')]
W=dict(zip(E,[4,3,2,5,6,7,1,8]))
P={'A':np.array([-3.15,1.80,0]),'B':np.array([-.7,3.05,0]),'C':np.array([-.7,.25,0]),'D':np.array([2.0,2.95,0]),'E':np.array([2.6,.25,0])}
WP={('C','D'):np.array([-.23,1.11,0]),('B','E'):np.array([.27,2.51,0])}
G=nx.Graph();G.add_weighted_edges_from([(a,b,w)for(a,b),w in W.items()])
MST={('D','E'),('B','C'),('A','C'),('B','D')}
def norm(u,v):return tuple(sorted((u,v)))
def showtree(s,sel,caption):
    a,b,nodes,lines,p=graph_shapes(V,E,P,weights=W,weight_positions=WP);s.play(Create(a),FadeIn(b),run_time=.75)
    for e in sel:
        j=E.index(norm(*e));s.play(lines[j].animate.set_stroke(AMBER,width=6),run_time=.40)
    s.play(FadeIn(label(caption,0,-2.55,28,AMBER)),run_time=.35);s.wait(.4)
def prim(s,start='A',limit=4,begin=0):
    a,b,nodes,lines,p=graph_shapes(V,E,P,weights=W,weight_positions=WP,vertex_radius=.24);s.play(Create(a),FadeIn(b),run_time=.5)
    seen={start};cost=0;selected=[]
    for i in range(begin):
        w,e=min((w,e)for e,w in W.items()if (e[0] in seen)!=(e[1] in seen));seen.update(e);cost+=w;selected.append(e)
    for v in seen:nodes[v].set_fill(AMBER,opacity=.45)
    for e in selected:lines[E.index(e)].set_stroke(AMBER,width=7)
    note=label(f'Costo acumulado: {cost}',0,-1.45,28,AMBER);state=label('S = {'+','.join(sorted(seen))+'}',0,-3.3,26,CYAN);s.add(note,state)
    for i in range(begin,limit):
        cut=[(w,e)for e,w in W.items()if (e[0] in seen)!=(e[1] in seen)];w,e=min(cut);u,v=e;j=E.index(e);vnew=v if u in seen else u;vin=u if u in seen else v
        s.play(*[lines[E.index(f)].animate.set_color(CYAN)for _,f in cut],Transform(note,label('Corte: comparar '+', '.join(str(x)for x,_ in sorted(cut)),0,-1.45,25,CYAN)),run_time=.45)
        d=Dot(p[vin],radius=.12,color=AMBER);s.add(d);cost+=w;seen.add(vnew);selected.append(e)
        s.play(d.animate.move_to(p[vnew]),lines[j].animate.set_stroke(AMBER,width=7),nodes[vnew].animate.set_fill(AMBER,opacity=.50),Transform(note,label(f'{vin}–{vnew}: +{w} ⇒ costo {cost}',0,-1.45,28,AMBER)),Transform(state,label('S = {'+','.join(sorted(seen))+'}',0,-3.3,26,CYAN)),run_time=.60,rate_func=linear);s.remove(d)
        rest=[lines[E.index(f)].animate.set_color(EDGE)for _,f in cut if f not in selected]
        if rest:s.play(*rest,run_time=.22)
    s.wait(.55)
def kruskal(s,limit=5,begin=0):
    a,b,nodes,lines,p=graph_shapes(V,E,P,weights=W,weight_positions=WP,vertex_radius=.24);s.play(Create(a),FadeIn(b),run_time=.5)
    H=nx.Graph();H.add_nodes_from(V);cost=0;chosen=[];order=sorted(W,key=lambda e:(W[e],e))
    for e in order[:begin]:
        if not nx.has_path(H,*e):H.add_edge(*e);cost+=W[e];chosen.append(e);lines[E.index(e)].set_stroke(AMBER,width=7)
    palette=[BLUE,TEAL,PURPLE,RED,GOLD]
    def shade():
        comps=sorted([sorted(c)for c in nx.connected_components(H)])
        for i,comp in enumerate(comps):
            for v in comp:nodes[v].set_fill(palette[i],opacity=.48)
        return ' | '.join(''.join(c)for c in comps)
    note=label('Componentes: '+shade(),0,-1.35,24,CYAN);s.add(note)
    orderrow=VGroup(*[pill(str(W[e]),-3.25+i*.93,-2.25,w=.78,h=.55,c=AMBER if i<begin else MUTED,size=25)for i,e in enumerate(order)]);s.add(orderrow)
    total=label(f'Costo {cost} · {nx.number_connected_components(H)} componentes',0,-3.3,26,AMBER);s.add(total)
    for k,e in enumerate(order[begin:limit],begin):
        u,v=e;j=E.index(e);w=W[e];d=Dot(p[u],color=AMBER,radius=.10);s.add(d)
        s.play(d.animate.move_to(p[v]),Indicate(orderrow[k],color=AMBER),run_time=.45,rate_func=linear);s.remove(d)
        if nx.has_path(H,u,v):
            cycle=nx.shortest_path(H,u,v);g=VGroup(*[Line(p[q],p[r],color=ROSE,stroke_width=8)for q,r in zip(cycle,cycle[1:])],Line(p[u],p[v],color=ROSE,stroke_width=7))
            s.play(Create(g),Transform(note,label(f'{u}{v}:{w} · rechazar: ciclo',0,-1.35,26,ROSE)),run_time=.6);s.play(FadeOut(g),run_time=.25)
        else:
            H.add_edge(u,v);chosen.append(e);cost+=w
            s.play(lines[j].animate.set_stroke(AMBER,width=7),Transform(note,label(f'{u}{v}:{w} · unir componentes',0,-1.35,26,AMBER)),run_time=.5)
            sh=shade();s.play(Transform(note,label('Componentes: '+sh,0,-1.35,25,CYAN)),Transform(total,label(f'Costo {cost} · {nx.number_connected_components(H)} componentes',0,-3.3,26,AMBER)),run_time=.4)
        s.play(Transform(orderrow[k],pill(str(w),-3.25+k*.93,-2.25,w=.78,h=.55,c=AMBER if e in chosen else ROSE,size=25)),run_time=.2)
    s.wait(.5)
def cover(ep):
    a,b,*_=graph_shapes(V,E,P,weights=W,weight_positions=WP);return VGroup(a,b,label(EPISODES[ep]['question'],0,-2.9,28,AMBER))
EPISODES={
'EP115':{'title':'Árbol recubridor de peso mínimo','hook':'¿Cómo conectar cinco lugares gastando lo mínimo?','question':'¿Cuál es la diferencia entre conectar y optimizar?','rehook':'No necesitas el camino más corto desde un único origen.','scenes':[
('La red debe seguir conectada','Buscamos subgrafo con todos los vértices y sin ciclos.','|E(T)|=n−1','Un árbol recubridor conserva los cinco\nvértices usando cuatro aristas.',lambda s:showtree(s,[('A','B'),('B','C'),('B','D'),('D','E')],'Conexión válida: costo 12')),
('Optimizar la suma global','Todas las aristas tienen costos.','W(T)=Σₑ∈T w(e)','Dos árboles pueden conectar todo\ncon costos diferentes.',lambda s:showtree(s,[('A','B'),('A','C'),('C','E'),('D','E')],'Otro recubridor: costo 15')),
('El árbol de menor peso','Seleccionamos 4 aristas de costo 1,2,3,5.','W(T*)=11','Prim y Kruskal encuentran un árbol\nrecubridor de peso mínimo.',lambda s:showtree(s,sorted(MST),'1 + 2 + 3 + 5 = 11')),
('No es un árbol de caminos mínimos','Desde A, Dijkstra elige AB para llegar a B.','SPT ≠ MST','El MST usa AC y CB (costo 5 desde A a B),\naunque AB directo cuesta 4.',lambda s:showtree(s,[('A','C'),('B','C'),('B','D'),('D','E')],'MST=11; d árbol(A,B)=5; d G(A,B)=4')),
('Si hay desconexión','No existe un árbol recubridor global.','G conexo ⇒ MST','En grafos no conexos se obtiene\nun bosque mínimo por componentes.',lambda s:show_graph(s,V,[('A','C'),('B','C'),('D','E')],positions=P,weights=W,caption='Dos componentes separadas: bosque'))
]},
'EP116':{'title':'Algoritmo de Prim','hook':'¿Se puede construir una red óptima una conexión a la vez?','question':'¿Qué arista elige Prim en cada paso?','rehook':'No elige la arista más barata global: exige cruzar el corte.','scenes':[
('Empezá desde un vértice','Raíz arbitraria A; conjunto incorporado S.','S={A}','La forma clásica puede iniciar en cualquier vértice.\nLa conectividad garantiza que crezca.',lambda s:prim(s,limit=0)),
('El corte del árbol actual','Aristas que unen S con V\S.','min w(e) que cruza S','Desde A, AC=3 es menor que AB=4.\nIncorporamos C.',lambda s:prim(s,limit=1)),
('Volver a calcular el corte','Ahora existen aristas desde A o C.','A–C:3; C–B:2','No confundas costo de arista con distancia\nacumulada desde un origen.',lambda s:prim(s,limit=2,begin=1)),
('Crecer hasta todos los nodos','Elegimos B–D y finalmente D–E.','3+2+5+1=11','Cada arista incorpora exactamente un nodo.\nNo puede cerrar un ciclo.',lambda s:prim(s,limit=4,begin=2)),
('Propiedad del corte','Arista mínima de un corte seguro.','T conexo con n−1 aristas','La propiedad del corte justifica el algoritmo.\nEmpates pueden producir otros MST del mismo costo.',lambda s:showtree(s,sorted(MST),'Árbol final, peso 11'))
]},
'EP117':{'title':'Algoritmo de Kruskal','hook':'¿Qué pasa si ordenamos todas las conexiones por costo?','question':'¿Cómo decide Kruskal cuándo descartar una arista?','rehook':'Una arista barata puede rechazarse si cerraría un ciclo.','scenes':[
('Orden creciente por peso','Empezamos con cinco componentes aisladas.','1,2,3,4,5,6,7,8','Kruskal examina aristas en orden no decreciente.\nUsa unión-búsqueda para componentes.',lambda s:kruskal(s,0)),
('Unir componentes','DE:1, BC:2, AC:3.','Agregar si find(u)≠find(v)','Cada arista une dos componentes.\nAparecen dos árboles parciales.',lambda s:kruskal(s,3)),
('Rechazar el ciclo','AB:4 conectaría A y B ya unidos por C.','find(A)=find(B)','Descartamos AB:4. La elección voraz\nno permite cerrar ciclos.',lambda s:kruskal(s,4,begin=3)),
('Última conexión válida','BD:5 une las dos componentes.','1+2+3+5=11','Con cuatro aristas tenemos árbol recubridor.\nEl peso mínimo coincide con Prim.',lambda s:kruskal(s,5,begin=4)),
('Prim y Kruskal','Dos estrategias, mismo objetivo.','MST peso 11','Prim crece una componente; Kruskal une varias.\nCon empates, diferentes árboles pueden ser óptimos.',lambda s:showtree(s,sorted(MST),'Mismo costo mínimo 11'))
]}}
CHEAT={'id':'CS042','title':'Prim y Kruskal','plates':[
{'title':'Árbol recubridor mínimo','frame':'EP115_03_C.png','rows':[('Recubridor','Árbol que contiene todos los vértices del grafo conexo, n−1 aristas.'),('MST','Minimiza la suma global de pesos. No equivale a caminos mínimos desde origen.'),('Grafo no conexo','Bosque recubridor mínimo por componentes.'),('Ejemplo','5 nodos, MST AC:3, BC:2, BD:5, DE:1; costo 11.')]},
{'title':'Prim','frame':'EP116_04_C.png','rows':[('Inicialización','Elegir raíz; S contiene ese vértice.'),('Elegir','Arista de menor peso que cruce corte (S,V\S). No usa suma acumulada de rutas.'),('Crecer','Incorporar extremo externo y arista. Repetir hasta cubrir G.'),('Ejemplo','A→C (3), C→B (2), B→D (5), D→E (1): peso 11.')]},
{'title':'Kruskal','frame':'EP117_03_C.png','rows':[('Orden','Aristas en peso no decreciente; inicializar componentes aisladas.'),('Regla','Aceptar si extremos pertenecen a componentes distintas; unirlas.'),('Ciclo','DE:1, BC:2, AC:3; AB:4 se rechaza; BD:5 se acepta.'),('Final','n−1 aristas para G conexo. Peso 11.')]},
{'title':'Comparación','frame':'EP117_05_C.png','rows':[('Prim','Una componente crece por un corte seguro.'),('Kruskal','Une varias componentes según orden global de pesos.'),('Justificación','Propiedad del corte; cada elección mínima segura preserva un MST posible.'),('Empates','No requieren pesos positivos; admiten empates y pesos negativos. Pueden producir MST distintos con mismo peso.')]},
]}
