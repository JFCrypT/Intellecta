from src.graphs import *
import heapq,networkx as nx
V=list('ABCDE'); E=[('A','B'),('A','C'),('B','C'),('B','D'),('C','D'),('D','E'),('C','E')]
W=dict(zip(E,[4,1,2,1,5,3,9]))
P={'A':np.array([-3.15,1.90,0]),'B':np.array([-.7,3.05,0]),'C':np.array([-.7,.5,0]),'D':np.array([1.75,2.70,0]),'E':np.array([3.15,.8,0])}
G=nx.Graph();G.add_weighted_edges_from([(a,b,w)for (a,b),w in W.items()])
def weight(a,b):return W.get((a,b),W.get((b,a)))
def route(s,seq,caption):
    show_graph(s,V,E,seq,positions=P,weights=W,caption=caption)
def compare(s):
    a,b,nodes,lines,p=graph_shapes(V,E,P,weights=W);s.play(Create(a),FadeIn(b),run_time=.8)
    for j,(seq,c) in enumerate([('ACE',ROSE),('ACBDE',AMBER)]):
        if j:s.play(*[x.animate.set_color(EDGE).set_stroke(width=4)for x in lines],run_time=.3)
        marker=Dot(p[seq[0]],radius=.10,color=c);s.add(marker);tot=0
        for u,v in zip(seq,seq[1:]):
            k=next(i for i,x in enumerate(E)if set(x)=={u,v});tot+=weight(u,v);s.play(marker.animate.move_to(p[v]),lines[k].animate.set_color(c).set_stroke(width=6),run_time=.36)
        s.play(FadeIn(pill(' → '.join(seq)+f'  = {tot}',0,-.9-j*.9,w=6.8,h=.68,c=c,size=27)),run_time=.3);s.remove(marker)
    s.wait(.4)
def dijkstra_trace(s,limit=5,label_final=True):
    a,b,nodes,lines,p=graph_shapes(V,E,P,weights=W);s.play(Create(a),FadeIn(b),run_time=.8)
    dist={v:float('inf')for v in V};dist['A']=0;prev={};done=set();values={}
    for i,v in enumerate(V):
        x=-2.9+i*1.45
        s.add(label(v,x,-.30,25,CYAN));o=pill('0'if v=='A'else'∞',x,-.97,w=1.27,h=.67,c=WHITE);s.add(o);values[v]=o
    note=label('Inicializar distancias tentativas',0,-2.13,25,MUTED);s.add(note)
    for k in range(limit):
        u=min((v for v in V if v not in done),key=lambda v:(dist[v],v));assert dist[u]<float('inf');done.add(u)
        s.play(nodes[u].animate.set_fill(AMBER,opacity=.5).set_stroke(AMBER,width=4),Transform(note,label(f'Fijar {u}: d={dist[u]}',0,-2.13,27,AMBER)),run_time=.36)
        for v in sorted(G.neighbors(u)):
            if v in done:continue
            n=dist[u]+G[u][v]['weight'];j=next(i for i,e in enumerate(E)if set(e)=={u,v})
            old=dist[v];comparetext=f'{u}→{v}: {dist[u]}+{G[u][v]["weight"]}={n}'
            s.play(lines[j].animate.set_color(AMBER),Transform(note,label(comparetext,0,-2.13,26,CYAN)),run_time=.30)
            if n<old:
                dist[v]=n;prev[v]=u;x=-2.9+V.index(v)*1.45
                s.play(Transform(values[v],pill(str(n),x,-.97,w=1.27,h=.67,c=CYAN)),run_time=.28)
            s.play(lines[j].animate.set_color(EDGE),run_time=.16)
    if label_final:s.play(FadeIn(label('Fijados: '+', '.join(v for v in V if v in done),0,-3.4,25,AMBER)),run_time=.3)
    s.wait(.4);return dist,prev
def predecessor(s,reverse=False):
    a,b,nodes,lines,p=graph_shapes(V,E,P,weights=W);s.play(Create(a),FadeIn(b),run_time=.7)
    path=list('EDBCA'if reverse else'ACBDE');marker=Dot(p[path[0]],color=AMBER,radius=.10);s.add(marker)
    for u,v in zip(path,path[1:]):
        k=next(i for i,e in enumerate(E)if set(e)=={u,v});s.play(marker.animate.move_to(p[v]),lines[k].animate.set_color(AMBER).set_stroke(width=6),run_time=.36)
    s.play(FadeIn(pill(' → '.join(path),0,-1.0,w=6.4,h=.7,c=CYAN,size=29)),run_time=.5)
    s.play(FadeIn(label('Predecesores desde destino'if reverse else'Costo = 1 + 2 + 1 + 3 = 7',0,-2.15,27,AMBER)),run_time=.4);s.wait(.4)
def negative(s):
    v=list('ABC');p={'A':np.array([-2.5,1.7,0]),'B':np.array([0,-.8,0]),'C':np.array([2.5,1.7,0])}
    show_graph(s,v,[('A','B'),('A','C'),('C','B')],['A','C','B'],positions=p,directed=True,weights={('A','B'):2,('A','C'):5,('C','B'):-4},caption='A→B cuesta 2; A→C→B cuesta 1')
def cover(ep):
    a,b,*_=graph_shapes(V,E,P,weights=W);return VGroup(a,b,label(EPISODES[ep]['question'],0,-2.75,29,AMBER))
EPISODES={
'EP109':{'title':'Grafos ponderados y costos','hook':'¿El camino con menos conexiones siempre es el más barato?','question':'¿Cómo cambia la búsqueda cuando cada arista cuesta algo?','rehook':'Dos saltos cuestan más que cuatro: veamos los números.','scenes':[
('Cada conexión tiene un costo','Distancias, tiempo, consumo o precio.','w:E→ℝ','El peso es un atributo de cada arista.\nEs distinta la cantidad de saltos del costo.',lambda s:route(s,'ACE','Camino con dos aristas')),
('Sumar los pesos','Seguimos A→C→E.','W(P)=Σ w(e)','Costo 1+9=10. Se recorren dos aristas,\npero minimizar saltos no minimiza costo.',lambda s:route(s,'ACE','1+9=10')),
('Dos rutas, costos diferentes','Ruta corta en saltos vs. ruta de menor costo.','10 > 7','A→C→B→D→E cuesta 7.\nEl objetivo es minimizar la suma de pesos.',compare),
('¿Qué respuesta buscamos?','Distancia ponderada entre A y E.','d(A,E)=min W(P)','En este ejemplo la ruta óptima cuesta 7.\nCon pesos no negativos se aplica Dijkstra.',lambda s:route(s,'ACBDE','Camino de costo 7')),
('La condición importante','Un peso negativo puede romper la selección voraz.','Dijkstra: w(e)≥0','Este ejemplo dirigido tiene peso −4.\nUsar un algoritmo apto para pesos negativos.',negative)
]},
'EP110':{'title':'Dijkstra: la relajación','hook':'¿Cómo encuentra un algoritmo la ruta más barata sin probarlas todas?','question':'¿Cómo se actualiza la distancia tentativa en Dijkstra?','rehook':'El vecino más barato se confirma y puede mejorar todos los demás.','scenes':[
('Inicializar distancias','Desde A: solo conocemos d(A)=0.','d(A)=0; d(resto)=∞','Usamos un grafo conexo con pesos\nno negativos.',lambda s:dijkstra_trace(s,1)),
('Relajación','Fijamos A; sus vecinos reciben candidatos.','d(v)←min(d(v),d(u)+w(u,v))','Desde A: B=4, C=1. Elegimos C\npor ser el menor candidato sin fijar.',lambda s:dijkstra_trace(s,2)),
('Una mejora real','Al fijar C, cambia la estimación de B.','d(B)=min(4,1+2)=3','Relajar C→B mejora costo 4 a 3.\nGuardamos también el predecesor.',lambda s:dijkstra_trace(s,3)),
('El algoritmo sigue','Fijamos B y después D.','d(D)=4; d(E)=7','Los candidatos pueden bajar; cuando\nse fijan, son definitivos con w≥0.',lambda s:dijkstra_trace(s,4)),
('Distancias mínimas','Desde A hacia todos los nodos.','(A,B,C,D,E)=(0,3,1,4,7)','El vértice de menor distancia tentativa\nse fija una sola vez. El proceso termina.',lambda s:dijkstra_trace(s,5))
]},
'EP111':{'title':'Dijkstra: recuperar la ruta','hook':'Saber que el costo es siete no te dice por dónde ir.','question':'¿Cómo reconstruimos el camino óptimo?','rehook':'Leé los predecesores al revés y aparece la ruta completa.','scenes':[
('Distancias y predecesores','Dijkstra registra un antecesor cuando mejora d.','pred(v)=u','Al relajar una arista con mejora,\nse actualiza el predecesor.',lambda s:dijkstra_trace(s,2)),
('Seguimos E hacia atrás','pred(E)=D, pred(D)=B, pred(B)=C.','E ← D ← B ← C ← A','El destino remonta los predecesores\nhasta alcanzar el origen.',lambda s:predecessor(s,True)),
('Invertimos la secuencia','Ahora leemos el camino en sentido de ida.','A→C→B→D→E','Reconstrucción óptima desde origen\na destino; costo 1+2+1+3=7.',lambda s:predecessor(s,False)),
('Comprobación del camino','Sumar pesos de las aristas seleccionadas.','W(P)=7=d(E)','Si existen empates puede haber varias rutas\nóptimas; un predecesor elige una.',compare),
('No confundir con árbol mínimo','Dijkstra minimiza desde un origen.','SPT ≠ MST en general','El árbol de caminos mínimos no tiene por qué\nminimizar la suma global de aristas.',lambda s:dijkstra_trace(s,5))
]}}
CHEAT={'id':'CS040','title':'Dijkstra y rutas mínimas','plates':[
{'title':'Grafos ponderados','frame':'EP109_03_C.png','rows':[('Peso','w(e) es costo, distancia, latencia o magnitud elegida.'),('Costo','W(P)=Σ w(e). Distancia ponderada: menor costo de un camino.'),('Comparación','A–C–E: 10; A–C–B–D–E: 7. Menos aristas no implica menor costo.'),('Condición','Dijkstra requiere pesos no negativos. Con pesos negativos no se garantiza.')]},
{'title':'Algoritmo de Dijkstra','frame':'EP110_03_C.png','rows':[('Inicializar','d(origen)=0, restantes infinito, S vacío.'),('Elegir','u con menor distancia tentativa entre los no fijados.'),('Relajar','Si d(u)+w(u,v)<d(v), actualizar distancia y pred(v)=u.'),('Terminar','Cuando todos alcanzables están fijados (o el destino); inalcanzables quedan infinito.')]},
{'title':'Traza del ejemplo','frame':'EP110_05_C.png','rows':[('A','Fija A=0; d(B)=4, d(C)=1.'),('C','Fija C=1; mejora B=3, D=6, E=10.'),('B y D','B=3 mejora D=4; D=4 mejora E=7.'),('Resultado','D=(0,3,1,4,7) para A,B,C,D,E. Orden A,C,B,D,E.')]},
{'title':'Reconstrucción y control','frame':'EP111_03_C.png','rows':[('Predecesores','E←D←B←C←A, luego invertir.'),('Ruta','A→C→B→D→E, 4 aristas, costo total 7.'),('Empates','Puede haber más de una ruta óptima. Si d=∞, no hay camino desde origen.'),('Diferencia','Árbol de caminos mínimos ≠ árbol recubridor mínimo en general.')]},
]}
