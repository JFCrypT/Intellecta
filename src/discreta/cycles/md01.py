# Intellecta MD01 · original teaching text; private course material not embedded.
from src.graphs import *
from itertools import combinations
from collections import Counter
V=list('ABCD')
E=[('A','B'),('B','C'),('C','D'),('D','A'),('A','C')]
P={'A':np.array([-2.1,1.85,0]),'B':np.array([2.1,1.85,0]),'C':np.array([2.1,-1.6,0]),'D':np.array([-2.1,-1.6,0])}
# Every tuple contains title, subtitle, formula, interpretation, and diagram callback.
def g(s,vs=V,ed=E,seq=(),**kw): return show_graph(s,vs,ed,seq,positions=P if vs==V else None,**kw)
def types(s):
    for i,(title,ed,directed) in enumerate([('Simple',[('a','b')],False),('Multigrafo',[('a','b'),('a','b'),('a','a')],False),('Dirigido',[('a','b')],True)]):
        if i: s.play(FadeOut(group),run_time=.3)
        p={'a':np.array([-2.1,.5,0]),'b':np.array([2.1,.5,0])}
        a,b,_,_,_=graph_shapes(['a','b'],ed,p,directed=directed)
        group=VGroup(a,b,label(title,0,2.45,33,CYAN),label('lazo / aristas paralelas' if i==1 else ('importa el orden' if i==2 else 'sin lazos ni paralelas'),0,-2.1,26,AMBER))
        s.play(Create(a),FadeIn(b),FadeIn(group[2]),FadeIn(group[3]),run_time=.75);s.wait(.35)
def degree(s):
    G,n,nodes,lines,p=graph_shapes(V,E,P)
    s.play(Create(G),FadeIn(n),run_time=.85)
    dd=Counter(x for edge in E for x in edge)
    for v in V:
        q=p[v]+(UP if v in 'AB' else DOWN)*.48
        s.play(FadeIn(label(str(dd[v]),*q[:2],size=29,c=AMBER)),nodes[v].animate.set_stroke(AMBER,width=4),run_time=.4)
    s.play(FadeIn(label('3 + 2 + 3 + 2 = 10 = 2 · 5',0,-3.40,31,CYAN)),run_time=.45);s.wait(.3)
def complete(s):
    vs=list('ABCDE');ed=list(combinations(vs,2));show_graph(s,vs,ed,caption='K₅: 5 vértices y 10 aristas')
def bipartite(s):
    vs=['a','b','c','1','2']; p={'a':np.array([-2.45,2.4,0]),'b':np.array([-2.45,0,0]),'c':np.array([-2.45,-2.4,0]),'1':np.array([2.45,1.35,0]),'2':np.array([2.45,-1.35,0])}
    show_graph(s,vs,[(a,b)for a in 'abc' for b in '12'],positions=p,colors={v:CYAN if v.isalpha()else AMBER for v in vs},caption='K₃,₂: 3 × 2 = 6 aristas')
def walk_demo(s):
    g(s,seq=list('ABACD'),caption='Longitud 4 · repite AB; no recorrido')
def dist(s):
    g(s,seq=list('AC'),caption='d(A,C)=1; A–B–C tiene longitud 2')
def euler(s):
    g(s,seq=list('ABCDA C'.replace(' ','')),highlight_nodes=['A','C'],caption='5 aristas distintas · A y C impares')
def euler_closed(s):
    g(s,ed=E[:4],seq=list('ABCDA'),caption='Cada vértice tiene grado 2')
def disconnected(s):
    vs=list('ABCDEF'); ed=[('A','B'),('B','C'),('C','A'),('D','E'),('E','F'),('F','D')];p={v:np.r_[np.array([-2.05,1.40])+np.array([1.15*np.cos(PI/2+TAU*i/3),1.15*np.sin(PI/2+TAU*i/3)]),0]for i,v in enumerate('ABC')}
    p.update({v:np.r_[np.array([2.05,-.9])+np.array([1.15*np.cos(PI/2+TAU*i/3),1.15*np.sin(PI/2+TAU*i/3)]),0]for i,v in enumerate('DEF')})
    show_graph(s,vs,ed,positions=p,caption='Todos pares, pero no hay un único circuito')
def hamilton(s):
    g(s,seq=list('ABCDA'),caption='4 vértices distintos · diagonal sin utilizar')
def hamilton_path(s):
    g(s,seq=list('ABCD'),caption='Visita A, B, C y D una sola vez')
def noham(s):
    vs=list('ABCDE');ed=[('A','B'),('B','C'),('C','A'),('A','D'),('D','E'),('E','A')];p={'A':np.array([0,.1,0]),'B':np.array([-2.45,2.2,0]),'C':np.array([-2.45,-2,0]),'D':np.array([2.45,2.2,0]),'E':np.array([2.45,-2,0])}
    show_graph(s,vs,ed,positions=p,highlight_nodes=['A'],caption='Un ciclo hamiltoniano debería repetir A')
def dirac(s):
    g(s,ed=list(combinations(V,2)),seq=list('ABCDA'),caption='δ(K₄)=3 ≥ 4/2; ciclo garantizado')
def compared(s):
    # Use same graph to contrast the two traversal objectives.
    g(s,seq=list('ABCDA'),caption='Hamilton: 4/4 vértices · 4/5 aristas')
EPISODES={
'EP100':{'title':'Vértices, aristas y grados','hook':'¿Qué tienen en común Internet y un cubo?','question':'¿Cómo modelamos conexiones matemáticamente?','rehook':'Ahora contemos aristas sin enumerarlas.','scenes':[
('¿Qué tienen en común?','Conexiones: personas, routers, ciudades.','G=(V,E)','Los objetos son vértices;\nlas relaciones son aristas.',lambda s:g(s,caption='Una misma estructura, muchas aplicaciones')),
('Así se construye un grafo','Ejemplo simple con cuatro vértices.','|V|=4; |E|=5','La geometría del dibujo no determina\nqué vértices son adyacentes.',lambda s:g(s,caption='A y C: dos vértices adyacentes')),
('No todas las aristas son iguales','Simple, multigrafo y dirigido.','{a,b}={b,a}; (a,b)≠(b,a)','Si a≠b, el arco inverso es distinto.\nUn lazo incide dos veces en el grado.',types),
('El truco de los grados','Contamos las incidencias de cada arista.','Σ gr(v)=2|E|','Cada arista aporta dos incidencias,\ncontando los extremos de un lazo.',degree),
('Un cubo también es un grafo','Modelo espacial Q₃; rotación en 3D.','2|E|=8·3=24','El grafo es 3-regular. La profundidad\nno cambia sus conexiones.',rotating_cube),
('Completos y bipartitos','En K₃,₂ las conexiones cruzan dos grupos.','|E(Kₘ,ₙ)|=mn','En Kₙ hay n(n−1)/2 aristas.\nGuardá estas reglas para los próximos videos.',bipartite)
]},
'EP101':{'title':'Caminos y recorridos eulerianos','hook':'¿Podés dibujar una red sin levantar el lápiz?','question':'¿Cuándo se puede pasar por cada arista una vez?','rehook':'No hace falta ensayar todas las rutas: mirá los grados.','scenes':[
('El desafío del lápiz','Pasar por todas las aristas sin repetir.','Vértices ≠ aristas','Un recorrido puede volver a un vértice.\nNo puede reutilizar una arista.',lambda s:g(s,caption='¿Podés atravesar las cinco aristas?')),
('Camino, recorrido, ciclo','Seguimos A–B–A–C–D.','ℓ=4','Un camino (paseo) puede repetir;\nrecorrido: no repite aristas; ciclo: simple cerrado.',walk_demo),
('Distancia y conectividad','Tomamos el camino más corto.','d(A,C)=1','Sin pesos, la distancia es la mínima\ncantidad de aristas.',dist),
('Solo dos grados impares','Red conexa sin vértices aislados.','2 impares ⇒ recorrido abierto','A y C son los únicos impares.\nComienza en uno y termina en el otro.',euler),
('¿Y si todos son pares?','Quitamos AC. La red sigue conexa.','0 impares ⇒ circuito','Un circuito euleriano visita cada arista\nuna vez y vuelve al inicio.',euler_closed),
('No alcanza con la paridad','Dos ciclos separados: todos pares.','Conectividad + paridad','Se exige conexión de la parte con aristas.\nSin esto, no hay circuito euleriano global.',disconnected)
]},
'EP102':{'title':'Caminos y ciclos hamiltonianos','hook':'¿Visitar todos los puntos es lo mismo que recorrer cada conexión?','question':'¿Qué cambia si debemos visitar cada vértice una vez?','rehook':'Los grados ayudan, pero no resuelven todo.','scenes':[
('Ahora importa el vértice','La condición ya no habla de aristas.','Visitar |V| vértices','Un camino hamiltoniano pasa por cada\nvértice exactamente una vez.',hamilton_path),
('Cerrar la vuelta','A–B–C–D–A: regreso al inicio.','Ciclo hamiltoniano','Cada vértice aparece una vez, salvo\nel inicial repetido para cerrar.',hamilton),
('Una red puede tener ambos','Mismo grafo, dos objetivos diferentes.','Euler: E · Hamilton: V','El ciclo Hamilton usa cuatro aristas.\nEuler usa las cinco en un recorrido abierto.',compared),
('Un contraejemplo revelador','Dos triángulos unidos por A.','δ(G)≥2 no basta','Un ciclo que visite ambos lados debe\nrepetir A: por eso no existe.',noham),
('El criterio de Dirac','G simple, n≥3; grado mínimo ≥n/2.','δ(G)≥n/2 ⇒ Hamilton','Es suficiente para ciclo hamiltoniano,\nno es una condición necesaria.',dirac),
('¿Cómo se verifica?','Probar una secuencia candidata.','Vértices únicos + aristas válidas','Verificar una ruta es sencillo. Encontrarla\npuede ser difícil; no existe regla de paridad igual a Euler.',hamilton)
]}}
CHEAT={'id':'CS037','title':'Fundamentos de grafos','plates':[
{'title':'Vértices, aristas y tipos','rows':[('Grafo simple','G=(V,E); E contiene pares no ordenados distintos; sin lazos ni multiplicidades.'),('Grafo dirigido','Cada arco tiene origen y destino. Para u≠v, los arcos (u,v) y (v,u) son distintos.'),('Multigrafo','Puede contener aristas paralelas; aclarar la convención sobre lazos.'),('Grados','Σ gr(v)=2|E|. Un lazo aporta 2. En digrafos, Σ ge=Σ gs=|E|.')],'frame':'EP100_04_C.png'},
{'title':'Familias de grafos','rows':[('k-regular','Cada vértice tiene grado k. En Q₃ hay 8 vértices, 12 aristas y grado 3.'),('Completo Kₙ','Todos los pares distintos están conectados: |E|=n(n−1)/2.'),('Bipartito','Partición en dos conjuntos; todas las aristas cruzan. En Kₘ,ₙ: |E|=mn.'),('Conexidad','Existe camino entre cada par; en digrafos distinguir conexidad débil y fuerte.')],'frame':'EP100_06_C.png'},
{'title':'Caminos, recorridos y Euler','rows':[('Camino/paseo','Sucesión de vértices consecutivos adyacentes. Longitud = número de aristas.'),('Recorrido / circuito','Sin repetir aristas; circuito si termina donde empieza. Ciclo: cerrado y sin otros vértices repetidos.'),('Distancia','Menor longitud de camino entre dos vértices; infinito si no están conectados.'),('Euler no dirigido','Conectividad de la parte con aristas. 0 impares: circuito; 2: recorrido abierto; otros: no.')],'frame':'EP101_04_C.png'},
{'title':'Hamilton y Euler, no confundir','rows':[('Hamilton','Camino: cada vértice una vez. Ciclo: vuelve al origen sin repetir otros vértices.'),('Condición necesaria de ciclo','G conexo y grado mínimo ≥2 (no basta). Dos triángulos con un vértice común son contraejemplo.'),('Teorema de Dirac','G simple de n≥3; δ(G)≥n/2 implica ciclo hamiltoniano. No es necesario.'),('Distinción','Euler usa todas las aristas. Hamilton visita todos los vértices. Los dos problemas son diferentes.')],'frame':'EP102_02_C.png'}
]}
