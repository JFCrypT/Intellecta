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
def prim(s,start='A',limit=4):
    a,b,nodes,lines,p=graph_shapes(V,E,P,weights=W,weight_positions=WP);s.play(Create(a),FadeIn(b),run_time=.7)
    seen={start};cost=0;selected=[];s.play(nodes[start].animate.set_fill(AMBER,opacity=.4),run_time=.4)
    note=label(f'Comenzar en {start}; costo 0',0,-1.45,29,CYAN);s.add(note)
    for i in range(limit):
        cut=[(w,e) for e,w in W.items() if (e[0] in seen)!=(e[1] in seen)]
        w,e=min(cut);u,v=e;j=E.index(e);vnew=v if u in seen else u
        # Cyan highlights all edges crossing cut, amber only selected.
        s.play(*[lines[E.index(f)].animate.set_color(CYAN) for _,f in cut],run_time=.35)
        cost+=w;seen.add(vnew);selected.append(e)
        s.play(lines[j].animate.set_stroke(AMBER,width=7),nodes[vnew].animate.set_fill(AMBER,opacity=.4),Transform(note,label(f'{u}–{v}: +{w} · costo={cost}',0,-1.45,29,AMBER)),run_time=.55)
        s.play(*[lines[E.index(f)].animate.set_color(EDGE) for _,f in cut if f not in selected],run_time=.25)
    s.play(FadeIn(label('Vértices incorporados: '+', '.join(sorted(seen)),0,-3.25,25,AMBER)),run_time=.35);s.wait(.35)
def kruskal(s,limit=5):
    a,b,nodes,lines,p=graph_shapes(V,E,P,weights=W,weight_positions=WP);s.play(Create(a),FadeIn(b),run_time=.75)
    H=nx.Graph();H.add_nodes_from(V);cost=0;note=label('Ordenar las aristas por peso',0,-1.35,26,CYAN);s.add(note)
    order=sorted(W,key=lambda e:(W[e],e));chosen=[]
    # Reveal selected order in running, visibly labeled.
    seq=label('  '.join(f'{e[0]}{e[1]}:{W[e]}'for e in order),0,-2.30,24,MUTED,7.65);s.add(seq)
    for e in order[:limit]:
        u,v=e;j=E.index(e);w=W[e]
        if nx.has_path(H,u,v):
            s.play(lines[j].animate.set_stroke(ROSE,width=6),Transform(note,label(f'{u}{v}:{w} · rechazar: ciclo',0,-1.35,26,ROSE)),run_time=.55);s.play(lines[j].animate.set_stroke(EDGE,width=4),run_time=.3)
        else:
            H.add_edge(u,v);chosen.append(e);cost+=w
            s.play(lines[j].animate.set_stroke(AMBER,width=7),nodes[u].animate.set_fill(CYAN,opacity=.25),nodes[v].animate.set_fill(CYAN,opacity=.25),Transform(note,label(f'{u}{v}:{w} · aceptar',0,-1.35,26,AMBER)),run_time=.55)
        if len(chosen)==len(V)-1:break
    s.play(FadeIn(label(f'{len(chosen)} aristas · costo parcial {cost}',0,-3.35,26,AMBER)),run_time=.4);s.wait(.4)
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
('Empezá desde un vértice','Raíz arbitraria A; conjunto incorporado S.','S={A}','La forma clásica puede iniciar en cualquier vértice.\nLa conectividad garantiza que crezca.',lambda s:prim(s,limit=1)),
('El corte del árbol actual','Aristas que unen S con V\S.','min w(e) que cruza S','Desde A, AC=3 es menor que AB=4.\nIncorporamos C.',lambda s:prim(s,limit=1)),
('Volver a calcular el corte','Ahora existen aristas desde A o C.','A–C:3; C–B:2','No confundas costo de arista con distancia\nacumulada desde un origen.',lambda s:prim(s,limit=2)),
('Crecer hasta todos los nodos','Elegimos B–D y finalmente D–E.','3+2+5+1=11','Cada arista incorpora exactamente un nodo.\nNo puede cerrar un ciclo.',lambda s:prim(s,limit=4)),
('Propiedad del corte','Arista mínima de un corte seguro.','T conexo con n−1 aristas','La propiedad del corte justifica el algoritmo.\nEmpates pueden producir otros MST del mismo costo.',lambda s:showtree(s,sorted(MST),'Árbol final, peso 11'))
]},
'EP117':{'title':'Algoritmo de Kruskal','hook':'¿Qué pasa si ordenamos todas las conexiones por costo?','question':'¿Cómo decide Kruskal cuándo descartar una arista?','rehook':'Una arista barata puede rechazarse si cerraría un ciclo.','scenes':[
('Orden creciente por peso','Empezamos con cinco componentes aisladas.','1,2,3,4,5,6,7,8','Kruskal examina aristas en orden no decreciente.\nUsa unión-búsqueda para componentes.',lambda s:kruskal(s,1)),
('Unir componentes','DE:1, BC:2, AC:3.','Agregar si find(u)≠find(v)','Cada arista une dos componentes.\nAparecen dos árboles parciales.',lambda s:kruskal(s,3)),
('Rechazar el ciclo','AB:4 conectaría A y B ya unidos por C.','find(A)=find(B)','Descartamos AB:4. La elección voraz\nno permite cerrar ciclos.',lambda s:kruskal(s,4)),
('Última conexión válida','BD:5 une las dos componentes.','1+2+3+5=11','Con cuatro aristas tenemos árbol recubridor.\nEl peso mínimo coincide con Prim.',lambda s:kruskal(s,5)),
('Prim y Kruskal','Dos estrategias, mismo objetivo.','MST peso 11','Prim crece una componente; Kruskal une varias.\nCon empates, diferentes árboles pueden ser óptimos.',lambda s:showtree(s,sorted(MST),'Mismo costo mínimo 11'))
]}}
CHEAT={'id':'CS042','title':'Prim y Kruskal','plates':[
{'title':'Árbol recubridor mínimo','frame':'EP115_03_C.png','rows':[('Recubridor','Árbol que contiene todos los vértices del grafo conexo, n−1 aristas.'),('MST','Minimiza la suma global de pesos. No equivale a caminos mínimos desde origen.'),('Grafo no conexo','Bosque recubridor mínimo por componentes.'),('Ejemplo','5 nodos, MST AC:3, BC:2, BD:5, DE:1; costo 11.')]},
{'title':'Prim','frame':'EP116_04_C.png','rows':[('Inicialización','Elegir raíz; S contiene ese vértice.'),('Elegir','Arista de menor peso que cruce corte (S,V\S). No usa suma acumulada de rutas.'),('Crecer','Incorporar extremo externo y arista. Repetir hasta cubrir G.'),('Ejemplo','A→C (3), C→B (2), B→D (5), D→E (1): peso 11.')]},
{'title':'Kruskal','frame':'EP117_03_C.png','rows':[('Orden','Aristas en peso no decreciente; inicializar componentes aisladas.'),('Regla','Aceptar si extremos pertenecen a componentes distintas; unirlas.'),('Ciclo','DE:1, BC:2, AC:3; AB:4 se rechaza; BD:5 se acepta.'),('Final','n−1 aristas para G conexo. Peso 11.')]},
{'title':'Comparación','frame':'EP117_05_C.png','rows':[('Prim','Una componente crece por un corte seguro.'),('Kruskal','Une varias componentes según orden global de pesos.'),('Justificación','Propiedad del corte; cada elección mínima segura preserva un MST posible.'),('Empates','No requieren pesos positivos; admiten empates y pesos negativos. Pueden producir MST distintos con mismo peso.')]},
]}
