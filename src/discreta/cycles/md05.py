from src.graphs import *
import networkx as nx
V=list('ABCDEFG');E=[('A','B'),('A','C'),('B','D'),('B','E'),('C','F'),('C','G')]
P={'A':np.array([0,2.6,0]),'B':np.array([-1.8,.75,0]),'C':np.array([1.8,.75,0]),'D':np.array([-3,-1.25,0]),'E':np.array([-1,-1.25,0]),'F':np.array([1,-1.25,0]),'G':np.array([3,-1.25,0])}
def tree(s,ed=E,seq=(),direction=False,caption='',highlight=()):
    return show_graph(s,V,ed,seq,positions=P,directed=direction,highlight_nodes=highlight,caption=caption)
def cut(s):
    a,b,nodes,lines,p=graph_shapes(V,E,P);s.play(Create(a),FadeIn(b),run_time=.85)
    s.play(Indicate(lines[1],color=ROSE),run_time=.65);s.play(FadeOut(lines[1]),run_time=.55)
    s.play(*[nodes[v].animate.set_stroke(AMBER,width=4)for v in 'CFG'],run_time=.40);s.play(FadeIn(label('Dos componentes: 7−2=5 aristas',0,-3.35,27,AMBER)),run_time=.35);s.wait(.4)
def add_cycle(s):
    a,b,nodes,lines,p=graph_shapes(V,E,P);s.play(Create(a),FadeIn(b),run_time=.85)
    new=Line(p['E'],p['F'],color=ROSE,stroke_width=5);s.play(Create(new),run_time=.55)
    cycle=list('EBA CFE'.replace(' ',''));edgekeys=[set(x)for x in zip(cycle,cycle[1:])]
    s.play(*[line.animate.set_color(AMBER).set_stroke(width=6)for line,e in zip(lines,E)if set(e)in edgekeys],run_time=.55)
    s.play(FadeIn(label('Ciclo E–B–A–C–F–E',0,-3.35,27,AMBER)),run_time=.35);s.wait(.4)
def levels(s):
    p2={v:np.array([.83*u[0]+.60,u[1],0])for v,u in P.items()};a,b,nodes,lines,p=graph_shapes(V,E,p2,directed=True);s.play(Create(a),FadeIn(b),run_time=.75)
    for i,part in enumerate(['A','BC','DEFG']):
        s.play(*[nodes[v].animate.set_fill(CYAN,opacity=.4)for v in part],FadeIn(label(f'Nivel {i}',-3.39,2.6-i*1.93,24,AMBER,1.15)),run_time=.5)
    s.play(FadeIn(label('Raíz A · hojas D,E,F,G · altura h=2',0,-3.35,26,AMBER)),run_time=.4);s.wait(.35)
def ternary(s):
    v=list('ABCDEFGHIJ');ed=[('A','B'),('A','C'),('A','D'),('B','E'),('B','F'),('B','G'),('C','H'),('C','I'),('C','J')]
    p={'A':np.array([0,2.7,0]),'B':np.array([-2.4,.75,0]),'C':np.array([.4,.75,0]),'D':np.array([2.85,.75,0])}
    for x,pos in zip('EFGHIJ',[-3.4,-2.4,-1.4,-.55,.45,1.45]):p[x]=np.array([pos,-1.25,0])
    show_graph(s,v,ed,positions=p,caption='m=3; R=3 internos; 10 nodos, 7 hojas')
def unbalanced(s):
    vs=list('ABCDEF');ed=[('A','B'),('A','C'),('B','D'),('D','E'),('E','F')]
    p={'A':np.array([0,2.6,0]),'B':np.array([-1.7,1.2,0]),'C':np.array([1.7,1.2,0]),'D':np.array([-1.7,-.1,0]),'E':np.array([-1.7,-1.35,0]),'F':np.array([-1.7,-2.55,0])}
    show_graph(s,vs,ed,positions=p,highlight_nodes=['C','F'],caption='Hojas en niveles 1 y 4: no equilibradas')
def traversal_events(G,method):
    """Exact frontier events, deterministic alphabetical neighbor order."""
    if method=='BFS':
        from collections import deque
        q=deque(['A']);seen={'A'};yield ('init','A',None,list(q),list(seen))
        while q:
            u=q.popleft();yield ('process',u,None,list(q),list(seen))
            for v in sorted(G[u]):
                if v not in seen:
                    seen.add(v);q.append(v);yield ('discover',u,v,list(q),list(seen))
    else:
        seen={'A'};stack=['A'];yield ('init','A',None,stack.copy(),list(seen))
        def visit(u):
            for v in sorted(G[u]):
                if v not in seen:
                    seen.add(v);stack.append(v);yield ('discover',u,v,stack.copy(),list(seen))
                    yield from visit(v)
            stack.pop();yield ('backtrack',u,stack[-1]if stack else None,stack.copy(),list(seen))
        yield from visit('A')
def travers(s,method):
    ed=E+[('D','E'),('E','F')];G=nx.Graph(ed);a,b,nodes,lines,p=graph_shapes(V,ed,P,vertex_radius=.25);s.play(Create(a),FadeIn(b),run_time=.55)
    prefix='Cola FIFO'if method=='BFS'else'Pila recursiva';front=label(prefix+': A',0,-2.12,27,CYAN);note=label('Descubrir A',0,-2.69,26,AMBER);seq=label('Visita: A',0,-3.38,24,MUTED);s.add(front,note,seq);seen=['A'];nodes['A'].set_fill(AMBER,opacity=.50)
    for typ,u,v,q,_ in traversal_events(G,method):
        if typ=='init':continue
        fr=prefix+': '+(' → '.join(q)or 'vacía')
        if typ=='process':
            s.play(Indicate(nodes[u],color=AMBER),Transform(front,label(fr,0,-2.12,27,CYAN)),Transform(note,label('Extraer '+u+' y explorar vecinos',0,-2.69,26,AMBER)),run_time=.38)
        elif typ=='discover':
            k=next(i for i,e in enumerate(ed)if set(e)=={u,v});marker=Dot(p[u],radius=.12,color=AMBER);s.add(marker);seen.append(v)
            s.play(marker.animate.move_to(p[v]),lines[k].animate.set_color(AMBER).set_stroke(width=6),nodes[v].animate.set_fill(CYAN,opacity=.44),Transform(front,label(fr,0,-2.12,27,CYAN)),Transform(note,label(f'{u}→{v} · descubrir y '+('encolar' if method=='BFS'else'apilar'),0,-2.69,26,AMBER)),Transform(seq,label('Visita: '+' '.join(seen),0,-3.38,24,MUTED)),run_time=.48,rate_func=linear);s.remove(marker)
        else:
            d=Dot(p[u],radius=.11,color=ROSE);s.add(d)
            if v:s.play(d.animate.move_to(p[v]),Transform(front,label(fr,0,-2.12,27,CYAN)),Transform(note,label(f'Retroceso {u}→{v}',0,-2.69,26,ROSE)),run_time=.35)
            else:s.play(Transform(front,label(fr,0,-2.12,27,CYAN)),Transform(note,label('Retornar desde la raíz',0,-2.69,26,ROSE)),run_time=.3)
            s.remove(d)
    expected=['A']+[v for u,v in (nx.bfs_edges(G,'A',sort_neighbors=sorted)if method=='BFS'else nx.dfs_edges(G,'A',sort_neighbors=sorted))]
    assert seen==expected
    s.play(Transform(note,label('Árbol recubridor: 6 aristas',0,-2.69,26,AMBER)),run_time=.35);s.wait(.5)
def order(s,seq,caption):
    # The traversal cursor follows actual tree edges, including intermediate returns.
    a,b,nodes,lines,p=graph_shapes(V,E,P,vertex_radius=.24);s.play(Create(a),FadeIn(b),run_time=.5)
    G=nx.Graph(E);o=label('Procesados: —',0,-2.25,28,CYAN);status=label('Moverse desde la raíz A',0,-3.4,25,MUTED);s.add(o,status);ss=[];curr='A'
    for v in seq:
        route=nx.shortest_path(G,curr,v)
        for u,w in zip(route,route[1:]):
            vdir=(p[w]-p[u])/np.linalg.norm(p[w]-p[u]);start=p[u]+vdir*.29;end=p[w]-vdir*.29
            marker=Dot(start,radius=.10,color=CYAN);s.add(marker);s.play(marker.animate.move_to(end),Transform(status,label(f'Transitar {u}→{w}',0,-3.4,25,MUTED)),run_time=.30,rate_func=linear);s.remove(marker)
        ss.append(v);s.play(nodes[v].animate.set_fill(AMBER,opacity=.52),Transform(o,label('Procesados: '+' '.join(ss),0,-2.25,27,CYAN)),Transform(status,label('Procesar '+v,0,-3.4,27,AMBER)),run_time=.45);curr=v
    s.play(Transform(status,label(caption,0,-3.4,25,AMBER)),run_time=.36);s.wait(.5)
def cover(ep):
    a,b,*_=graph_shapes(V,E,P);return VGroup(a,b,label(EPISODES[ep]['question'],0,-3.4,29,AMBER))
EPISODES={
'EP112':{'title':'Árboles, bosques y raíz','hook':'¿Cómo conectás todos los puntos con la cantidad mínima de enlaces?','question':'¿Qué hace especial a un árbol?','rehook':'Cortá una arista y deja de estar conectado.','scenes':[
('Una red sin ciclos','Grafo conexo, acíclico, finito.','|E|=|V|−1','En un árbol hay un único camino simple\nentre cualquier par de vértices.',lambda s:tree(s,caption='7 vértices; 6 aristas')),
('Cada arista importa','Eliminamos A–C.','Árbol−arista ⇒ bosque','Toda arista de un árbol es puente.\nEl bosque tiene dos componentes.',cut),
('Agregar una conexión crea un ciclo','Insertamos E–F, arista nueva.','Árbol+arista ⇒ un ciclo','El camino único entre E y F se cierra.\nEl ciclo resultante es único.',add_cycle),
('Elegí una raíz','Orientamos cada arista desde padre a hijo.','Raíz: nivel 0','Cada nodo distinto de raíz tiene un padre.\nUna hoja no tiene hijos.',levels),
('Árbol recubridor','Subgrafo acíclico con todos los vértices.','Conexo ⇒ existe recubridor','En un grafo desconectado hay bosque\nrecubridor, no árbol global.',lambda s:travers(s,'BFS'))
]},
'EP113':{'title':'Árboles m-arios y balance','hook':'¿Cuánto puede crecer un árbol sin aumentar mucho su altura?','question':'¿Cómo se relacionan ramas, hojas y niveles?','rehook':'Si todos los nodos internos tienen m hijos, las cuentas encajan.','scenes':[
('El caso binario','Como máximo dos hijos por nodo.','m=2','La raíz tiene altura 2 hacia hojas.\nUn árbol binario puede tener nodos de un hijo.',levels),
('Tres hijos por nodo interno','Convención de clase: m-ario completo o lleno.','V=mR+1','Si cada interno tiene exactamente m hijos,\nR=3 y m=3 implican V=10.',ternary),
('Contá las hojas','Nodos internos R; hojas H=V−R.','H=(m−1)R+1','Con m=3 y R=3 hay 7 hojas.\nEsta fórmula exige árbol lleno.',ternary),
('Altura y máximo de hojas','En árbol m-ario, m≥2.','H≤mʰ; h≥⌈logₘ H⌉','Ejemplo binario h=2: como máximo\ncuatro hojas.',levels),
('¿Balanceado?','Convención del curso: hojas a niveles h o h−1.','h=max profundidad','Hojas en niveles muy separados no cumplen\nesa condición. No confundir con criterio AVL.',unbalanced)
]},
'EP114':{'title':'BFS y DFS animados','hook':'¿Explorar por niveles o hasta el fondo?','question':'¿Cómo recorren una red BFS y DFS?','rehook':'El mismo grafo produce dos árboles de búsqueda distintos.','scenes':[
('Búsqueda en anchura','BFS: cola, vecinos por orden alfabético.','FIFO','Visita por distancia en aristas.\nEn un grafo no ponderado da rutas mínimas.',lambda s:travers(s,'BFS')),
('Búsqueda en profundidad','DFS: pila o recursión y retroceso.','LIFO / recursión','Explora una rama antes de volver.\nNo garantiza el camino más corto.',lambda s:travers(s,'DFS')),
('Recorrido preorden','Árbol binario ordenado, izquierda primero.','Raíz → izq. → der.','Se procesa el nodo antes de sus hijos;\nes una variante de DFS.',lambda s:order(s,'ABDECFG','Preorden: A B D E C F G')),
('Recorrido inorden','Árbol binario ordenado.','Izq. → raíz → der.','Procesar entre subárboles izquierdo\ny derecho.',lambda s:order(s,'DBEAFCG','Inorden: D B E A F C G')),
('Recorrido postorden','Procesamos el nodo al final.','Izq. → der. → raíz','Primero los hijos, luego el padre.\nCon lista de adyacencia BFS/DFS: O(V+E).',lambda s:order(s,'DEBFGCA','Postorden: D E B F G C A'))
]}}
CHEAT={'id':'CS041','title':'Árboles y recorridos','plates':[
{'title':'Árboles y bosques','frame':'EP112_01_C.png','rows':[('Árbol','Conexo, acíclico. Equivalencias: camino simple único, conexo con n−1 aristas.'),('Bosque','Grafo acíclico; cada componente es un árbol. Con c componentes, m=n−c.'),('Raíz','Nivel 0; cada nodo no raíz tiene padre único. Altura = máximo nivel.'),('Recubridor','Árbol con todos los vértices de G; existe si G conexo.')]},
{'title':'Árboles m-arios','frame':'EP113_02_C.png','rows':[('m-ario','Cada nodo tiene a lo sumo m hijos. Binario: m=2.'),('Lleno (completo en el curso)','Cada interno tiene m hijos. V=mR+1, H=(m−1)R+1.'),('Altura','H≤m^h para m≥2; h≥ceil(log_m H).'),('Balanceado','Aquí, hojas en niveles h o h−1; otras disciplinas usan distintas definiciones de balance.')]},
{'title':'BFS y DFS','frame':'EP114_01_C.png','rows':[('BFS','Cola FIFO, visita por niveles desde un nodo. Rutas mínimas si aristas sin peso o peso uniforme.'),('DFS','Pila/recursión, profundiza y retrocede. No garantiza distancia mínima.'),('Árbol de búsqueda','Solo agrega arista al descubrir un vértice; ambos producen árbol de componente alcanzable.'),('Complejidad','O(n+m) con listas de adyacencia, no contando ordenamiento previo.')]},
{'title':'Recorridos de árbol binario','frame':'EP114_04_C.png','rows':[('Preorden','Raíz, izquierda, derecha. A B D E C F G.'),('Inorden','Izquierda, raíz, derecha. D B E A F C G.'),('Postorden','Izquierda, derecha, raíz. D E B F G C A.'),('Nota','El orden requiere fijar lado izquierdo y derecho; DFS de un grafo depende de orden de vecinos.')]},
]}
